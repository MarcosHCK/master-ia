/** Copyright 2026-2027 MarcosHCK
 * @file main.c
 */
#include "config.h"
#include "fuzzy.h"
#include "lcd.h"
#include <stdint.h>

#pragma config PLLDIV = 5
#pragma config CPUDIV = OSC1_PLL2
#pragma config USBDIV = 1
#pragma config FOSC = HS
#pragma config FCMEN = OFF
#pragma config IESO = OFF
#pragma config PWRT = ON
#pragma config BOR = OFF
#pragma config VREGEN = OFF
#pragma config WDT = OFF
#pragma config MCLRE = ON
#pragma config LVP = OFF
#pragma config PBADEN = OFF
#pragma config XINST = OFF

#define SERVO_MAX_ANGLE       90u     /* 1-2 ms is calibrated as 0-90 degrees. */
#define SERVO_MIN_COUNTS      5000u   /* 1 ms at Fosc/4 = 5 MHz */
#define SERVO_MAX_COUNTS      10000u  /* 2 ms at Fosc/4 = 5 MHz */
#define TIMER0_FRAME_RELOAD   53036u  /* 20 ms with a 1:8 prescaler */
#define MOTOR_PWM_STEPS       20u
#define MOTOR_MAX_PERCENT     100u

/* Timer1 runs from Fosc/4 without a prescaler: one count is 0.2 us. */
static volatile uint16_t servo_pulse_counts = SERVO_MIN_COUNTS;
static volatile uint8_t motor1_duty_steps = 0;
static volatile uint8_t motor2_duty_steps = 0;
static volatile uint8_t motor_pwm_phase = 0;
static volatile uint8_t lcd_frame_divider = 0;
static volatile uint8_t lcd_page_due = 0;

static uint16_t potentiometer_read (uint8_t channel)
{
  ADCON0bits.CHS = channel;
  ADCON0bits.GO = 1;
  while (ADCON0bits.GO)
    {
    }

  return ((uint16_t)ADRESH << 8) | ADRESL;
}

static void servo_set_angle (uint8_t angle)
{
  uint8_t interrupts_were_enabled = INTCONbits.GIE;
  uint32_t pulse_counts;

  if (angle > SERVO_MAX_ANGLE)
    angle = SERVO_MAX_ANGLE;

  pulse_counts = SERVO_MIN_COUNTS +
                 ((uint32_t)angle * (SERVO_MAX_COUNTS - SERVO_MIN_COUNTS)) /
                   SERVO_MAX_ANGLE;

  /* The 16-bit value must not be read halfway through an update by the ISR. */
  INTCONbits.GIE = 0;
  servo_pulse_counts = (uint16_t)pulse_counts;
  INTCONbits.GIE = interrupts_were_enabled;
}

static void led_set_state (uint8_t is_on)
{
  LATBbits.LATB0 = (is_on != 0u);
}

static void motor1_set_speed (uint8_t speed_percent)
{
  if (speed_percent > MOTOR_MAX_PERCENT)
    speed_percent = MOTOR_MAX_PERCENT;

  motor1_duty_steps = (uint8_t)(((uint16_t)speed_percent * MOTOR_PWM_STEPS) /
                                MOTOR_MAX_PERCENT);
}

static void motor2_set_speed (uint8_t speed_percent)
{
  if (speed_percent > MOTOR_MAX_PERCENT)
    speed_percent = MOTOR_MAX_PERCENT;

  motor2_duty_steps = (uint8_t)(((uint16_t)speed_percent * MOTOR_PWM_STEPS) /
                                MOTOR_MAX_PERCENT);
}

static int16_t adc_map_to_tenths (uint16_t adc,
                                  int16_t minimum,
                                  uint16_t range)
{
  uint32_t scaled;

  if (adc > 1023u)
    adc = 1023u;

  /* Match the fixed-point truncation used when the FIS maps the ADC input. */
  scaled = (uint32_t)adc * range;
  return (int16_t)((int32_t)minimum + (int32_t)(scaled / 1023u));
}

static void lcd_write_fixed1 (uint16_t value_tenths)
{
  uint16_t whole = value_tenths / 10u;

  lcd_write_uint (whole, 2u);
  lcd_write_char ('.');
  lcd_write_uint (value_tenths % 10u, 1u);
}

static void lcd_write_signed_fixed1 (int16_t value_tenths)
{
  if (value_tenths < 0)
    {
      lcd_write_char ('-');
      value_tenths = (int16_t)-value_tenths;
    }
  else
    {
      lcd_write_char ('+');
    }

  lcd_write_fixed1 ((uint16_t)value_tenths);
}

static void lcd_write_fraction (uint8_t value_percent)
{
  if (value_percent >= 100u)
    {
      lcd_write_string ("1.00");
      return;
    }

  lcd_write_string ("0.");
  lcd_write_uint (value_percent, 2u);
}

static void lcd_display_inputs (const FuzzyInputs *inputs)
{
  int16_t ut = adc_map_to_tenths (inputs->ut_adc, 160, 140);
  int16_t tdiff = adc_map_to_tenths (inputs->tdiff_adc, -50, 100);
  int16_t td = adc_map_to_tenths (inputs->td_adc, 50, 150);
  int16_t ev = adc_map_to_tenths (inputs->ev_adc, 0, 100);

  lcd_set_cursor (0u, 0u);
  lcd_write_string ("UT:");
  lcd_write_fixed1 ((uint16_t)ut);
  lcd_write_string (" Td:");
  lcd_write_signed_fixed1 (tdiff);

  lcd_set_cursor (1u, 0u);
  lcd_write_string ("TD:");
  lcd_write_fixed1 ((uint16_t)td);
  lcd_write_string (" EV:");
  lcd_write_fixed1 ((uint16_t)ev);
  lcd_write_char (' ');
}

static void lcd_display_outputs (const FuzzyOutputs *outputs)
{
  lcd_set_cursor (0u, 0u);
  lcd_write_string ("CS:");
  lcd_write_uint (outputs->cs, 3u);
  lcd_write_string (" Fs:");
  lcd_write_uint (outputs->fs, 3u);
  lcd_write_string ("   ");

  lcd_set_cursor (1u, 0u);
  lcd_write_string ("Mo:");
  lcd_write_fraction (outputs->mo);
  lcd_write_string (" Fn:");
  lcd_write_fraction (outputs->fn);
  lcd_write_char (' ');
}

void __interrupt() timer_isr(void)
{
  if (INTCONbits.TMR0IF && INTCONbits.TMR0IE)
    {
      uint16_t timer1_reload;

      /* Start each approximately 20 ms frame with a rising edge on RB3. */
      TMR0H = (uint8_t)(TIMER0_FRAME_RELOAD >> 8);
      TMR0L = (uint8_t)TIMER0_FRAME_RELOAD;
      INTCONbits.TMR0IF = 0;

      if (++lcd_frame_divider >= 50u)
        {
          lcd_frame_divider = 0u;
          lcd_page_due = 1u;
        }

      LATBbits.LATB3 = 1;
      T1CONbits.TMR1ON = 0;
      PIR1bits.TMR1IF = 0;

      timer1_reload = (uint16_t)(65536UL - servo_pulse_counts);
      TMR1H = (uint8_t)(timer1_reload >> 8);
      TMR1L = (uint8_t)timer1_reload;
      T1CONbits.TMR1ON = 1;
    }

  if (PIR1bits.TMR1IF && PIE1bits.TMR1IE)
    {
      T1CONbits.TMR1ON = 0;
      PIR1bits.TMR1IF = 0;
      LATBbits.LATB3 = 0;
    }

  if (PIR1bits.TMR2IF && PIE1bits.TMR2IE)
    {
      if (motor_pwm_phase >= MOTOR_PWM_STEPS)
        motor_pwm_phase = 0;

      LATBbits.LATB1 = (motor_pwm_phase < motor1_duty_steps);
      LATBbits.LATB2 = (motor_pwm_phase < motor2_duty_steps);
      motor_pwm_phase++;
      PIR1bits.TMR2IF = 0;
    }
}

int main (void)
{
  FuzzyInputs fuzzy_inputs;
  FuzzyOutputs fuzzy_outputs;
  uint8_t servo_angle;
  uint8_t led_is_on;
  uint8_t motor1_speed;
  uint8_t motor2_speed;
  uint8_t lcd_page = 0u;
  uint8_t lcd_page_needs_update = 1u;
  uint8_t interrupts_were_enabled;

  /* AN0-AN3 are analog inputs; all other analog-capable pins are digital. */
  ADCON1 = 0x0B;
  TRISAbits.TRISA0 = 1;
  TRISAbits.TRISA1 = 1;
  TRISAbits.TRISA2 = 1;
  TRISAbits.TRISA3 = 1;

  /* Right-justified ADC, 12 TAD acquisition, Fosc/32 conversion clock. */
  ADCON2 = 0xAA;
  ADCON0 = 0x01;  /* Select AN0 and enable the ADC. */

  LATBbits.LATB0 = 0;
  LATBbits.LATB1 = 0;
  LATBbits.LATB2 = 0;
  LATBbits.LATB3 = 0;
  TRISBbits.TRISB0 = 0;
  TRISBbits.TRISB1 = 0;
  TRISBbits.TRISB2 = 0;
  TRISBbits.TRISB3 = 0;

  lcd_init ();

  /* Timer1: 16-bit, Fosc/4, 1:1 prescaler (0.2 us per count). */
  T1CON = 0x80;
  PIR1bits.TMR1IF = 0;
  PIE1bits.TMR1IE = 1;

  /* Timer2: 20 kHz interrupt, divided into 20 steps for 1 kHz motor PWM. */
  PR2 = 249u;
  TMR2 = 0;
  PIR1bits.TMR2IF = 0;
  PIE1bits.TMR2IE = 1;
  T2CON = 0x04;  /* Timer2 on, 1:1 prescaler, no postscaler. */

  servo_set_angle (90);

  /* Timer0: 16-bit, internal clock, 1:8 prescaler, 20 ms frame. */
  T0CON = 0x02;
  TMR0H = (uint8_t)(TIMER0_FRAME_RELOAD >> 8);
  TMR0L = (uint8_t)TIMER0_FRAME_RELOAD;
  INTCONbits.TMR0IF = 0;
  INTCONbits.TMR0IE = 1;
  INTCONbits.PEIE = 1;
  T0CONbits.TMR0ON = 1;
  INTCONbits.GIE = 1;

  while(1)
    {

      /* AN0-AN3 are UT, Tdiff, TD, and EV inputs to system.fis. */
      fuzzy_inputs.ut_adc = potentiometer_read (0u);
      fuzzy_inputs.tdiff_adc = potentiometer_read (1u);
      fuzzy_inputs.td_adc = potentiometer_read (2u);
      fuzzy_inputs.ev_adc = potentiometer_read (3u);

      /* An uncovered input combination returns all-zero safe outputs. */
      (void)fuzzy_evaluate (&fuzzy_inputs, &fuzzy_outputs);

      motor1_speed = fuzzy_outputs.cs;
      motor2_speed = fuzzy_outputs.fs;
      led_is_on = (fuzzy_outputs.mo >= 50u);
      servo_angle = (fuzzy_outputs.fn >= 50u) ? 90u : 0u;

      servo_set_angle (servo_angle);
      led_set_state (led_is_on);
      motor1_set_speed (motor1_speed);
      motor2_set_speed (motor2_speed);

      if (lcd_page_due != 0u)
        {
          interrupts_were_enabled = INTCONbits.GIE;
          INTCONbits.GIE = 0;
          lcd_page_due = 0u;
          INTCONbits.GIE = interrupts_were_enabled;

          lcd_page ^= 1u;
          lcd_page_needs_update = 1u;
        }

      if (lcd_page_needs_update != 0u)
        {
          if (lcd_page == 0u)
            lcd_display_inputs (&fuzzy_inputs);
          else
            lcd_display_outputs (&fuzzy_outputs);

          lcd_page_needs_update = 0u;
        }

      __delay_ms (20);
    }
  return 0;
}
