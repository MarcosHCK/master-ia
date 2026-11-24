/** Copyright 2026-2027 MarcosHCK
 * @file lcd.c
 * @brief HD44780-compatible character LCD driver for the project pinout.
 */
#include "config.h"
#include "lcd.h"

#define LCD_RS LATCbits.LATC6
#define LCD_EN LATCbits.LATC7
#define LCD_D4 LATDbits.LATD4
#define LCD_D5 LATDbits.LATD5
#define LCD_D6 LATDbits.LATD6
#define LCD_D7 LATDbits.LATD7

static void lcd_pulse_enable (void)
{
  LCD_EN = 1;
  __delay_us(5);
  LCD_EN = 0;
  __delay_us(5);
}

static void lcd_write_nibble (uint8_t nibble)
{
  LCD_D4 = (nibble >> 0) & 1u;
  LCD_D5 = (nibble >> 1) & 1u;
  LCD_D6 = (nibble >> 2) & 1u;
  LCD_D7 = (nibble >> 3) & 1u;
  __delay_us(2); /* Data setup time before the enable edge. */
  lcd_pulse_enable ();
}

static void lcd_write_byte (uint8_t value, uint8_t is_data)
{
  LCD_RS = (is_data != 0u);
  lcd_write_nibble (value >> 4);
  lcd_write_nibble (value & 0x0Fu);
}

void lcd_command (uint8_t command)
{
  LCD_RS = 0;
  lcd_write_byte (command, 0u);

  /* Conservative execution delay for QAPASS/HD44780-compatible controllers. */
  if (command == 0x01u || command == 0x02u)
    __delay_ms(3);
  else
    __delay_us(100);
}

void lcd_write_char (char character)
{
  lcd_write_byte ((uint8_t)character, 1u);
}

void lcd_write_string (const char *text)
{
  while (*text != '\0')
    lcd_write_char (*text++);
}

void lcd_write_uint (uint16_t value, uint8_t width)
{
  uint16_t divisor = 1u;
  uint8_t digit;

  if (width == 0u)
    return;
  if (width > 5u)
    width = 5u; /* uint16_t values need at most five decimal digits. */

  for (digit = 1u; digit < width; digit++)
    divisor *= 10u;

  while (width > 0u)
    {
      lcd_write_char ((char)('0' + (value / divisor) % 10u));
      width--;
      if (width > 0u)
        divisor /= 10u;
    }
}

void lcd_clear (void)
{
  lcd_command (0x01u);
}

void lcd_set_cursor (uint8_t row, uint8_t column)
{
  uint8_t address;

  if (row > 1u)
    row = 1u;
  if (column > 15u)
    column = 15u;

  address = (row == 0u) ? column : (uint8_t)(0x40u + column);
  lcd_command ((uint8_t)(0x80u | address));
}

void lcd_init (void)
{
  /* RC6/RC7 are shared with the EUSART; release them for LCD GPIO use. */
  TXSTA = 0x00u;
  RCSTA = 0x00u;

  /* TRISE<PSPMODE> is bit 7; clear it to keep PORTD pins as GPIO. */
  TRISE &= 0x7Fu;

  TRISCbits.TRISC6 = 0;
  TRISCbits.TRISC7 = 0;
  TRISDbits.TRISD4 = 0;
  TRISDbits.TRISD5 = 0;
  TRISDbits.TRISD6 = 0;
  TRISDbits.TRISD7 = 0;

  LCD_RS = 0;
  LCD_EN = 0;
  LCD_D4 = 0;
  LCD_D5 = 0;
  LCD_D6 = 0;
  LCD_D7 = 0;

  /* HD44780-compatible 4-bit startup sequence with clone-safe delays. */
  __delay_ms(40);
  lcd_write_nibble (0x03u);
  __delay_ms(5);
  lcd_write_nibble (0x03u);
  __delay_ms(5);
  lcd_write_nibble (0x03u);
  __delay_ms(5);
  lcd_write_nibble (0x02u);
  __delay_ms(5);

  lcd_command (0x28u); /* 4-bit, 2-line, 5x8 font. */
  lcd_command (0x0Cu); /* Display on, cursor off, blink off. */
  lcd_command (0x06u); /* Increment cursor, no display shift. */
  lcd_clear ();
}