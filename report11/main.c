#include <xc.h>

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

#define _XTAL_FREQ 20000000UL

/* ---------------- LCD driver (unchanged) ---------------- */
#define LCD_RS LATCbits.LATC6
#define LCD_EN LATCbits.LATC7
#define LCD_D4 LATDbits.LATD4
#define LCD_D5 LATDbits.LATD5
#define LCD_D6 LATDbits.LATD6
#define LCD_D7 LATDbits.LATD7

void lcd_pulso(void)
{
    LCD_EN = 1;
    __delay_us(2);
    LCD_EN = 0;
    __delay_us(50);
}

void lcd_nibble(unsigned char dato)
{
    LCD_D4 = (dato >> 0) & 1;
    LCD_D5 = (dato >> 1) & 1;
    LCD_D6 = (dato >> 2) & 1;
    LCD_D7 = (dato >> 3) & 1;
    lcd_pulso();
}

void lcd_enviar(unsigned char dato, unsigned char rs)
{
    LCD_RS = rs;
    lcd_nibble(dato >> 4);
    lcd_nibble(dato & 0x0F);
    __delay_us(50);
}

void lcd_comando(unsigned char comando)
{
    lcd_enviar(comando, 0);
    if (comando == 0x01 || comando == 0x02)
        __delay_ms(2);
}

void lcd_caracter(char caracter)
{
    lcd_enviar((unsigned char)caracter, 1);
}

void lcd_texto(const char *texto)
{
    while (*texto)
        lcd_caracter(*texto++);
}

void lcd_entero(unsigned int numero)
{
    if (numero >= 100)
        lcd_caracter('0' + (numero / 100) % 10);
    if (numero >= 10)
        lcd_caracter('0' + (numero / 10) % 10);
    lcd_caracter('0' + numero % 10);
}

void lcd_temperatura(float temperatura)
{
    unsigned int valor;
    valor = (unsigned int)(temperatura * 10.0f + 0.5f);
    lcd_entero(valor / 10);
    lcd_caracter('.');
    lcd_caracter('0' + valor % 10);
}

void lcd_voltaje(float voltaje)
{
    unsigned int valor;
    valor = (unsigned int)(voltaje * 1000.0f + 0.5f);
    lcd_entero(valor / 1000);
    lcd_caracter('.');
    lcd_caracter('0' + (valor / 100) % 10);
    lcd_caracter('0' + (valor / 10) % 10);
    lcd_caracter('0' + valor % 10);
}

void lcd_inicio(void)
{
    TRISCbits.TRISC6 = 0;
    TRISCbits.TRISC7 = 0;
    TRISDbits.TRISD4 = 0;
    TRISDbits.TRISD5 = 0;
    TRISDbits.TRISD6 = 0;
    TRISDbits.TRISD7 = 0;

    LATCbits.LATC6 = 0;
    LATCbits.LATC7 = 0;
    LATDbits.LATD4 = 0;
    LATDbits.LATD5 = 0;
    LATDbits.LATD6 = 0;
    LATDbits.LATD7 = 0;

    __delay_ms(40);
    LCD_RS = 0;

    lcd_nibble(0x03);
    __delay_ms(5);
    lcd_nibble(0x03);
    __delay_us(150);
    lcd_nibble(0x03);
    __delay_us(150);
    lcd_nibble(0x02);

    lcd_comando(0x28);
    lcd_comando(0x0C);
    lcd_comando(0x06);
    lcd_comando(0x01);
}

/* ================================================================
 * Mamdani FIS implementing fuzzy.txt
 * ================================================================
 * Input : Voltage (V),  Range [0.433333, 4.673981], 7 MFs
 *   V1 trapmf [-0.279581, 0.433333, 0.789790, 1.146247]
 *   V2 trimf  [ 0.433333, 1.146247, 2.218739]
 *   V3 trimf  [ 1.146247, 2.218739, 3.267661]
 *   V4 trimf  [ 2.218739, 3.267661, 4.004432]
 *   V5 trimf  [ 3.267661, 4.004432, 4.436431]
 *   V6 trimf  [ 4.004432, 4.436431, 4.673981]
 *   V7 trapmf [ 4.436431, 4.555206, 4.673981, 4.911530]
 *
 * Output: Temperature (C), Range [-20, 100], 7 MFs
 *   T1 trapmf [-40, -20, -10,  0]
 *   T2 trimf  [-20,  0,  20]
 *   T3 trimf  [  0, 20,  40]
 *   T4 trimf  [ 20, 40,  60]
 *   T5 trimf  [ 40, 60,  80]
 *   T6 trimf  [ 60, 80, 100]
 *   T7 trapmf [ 80, 90, 100, 120]
 *
 * Rules:  i , i (1) : 1   for i = 1..7
 * AndMethod = min, AggMethod = max, DefuzzMethod = centroid
 * ================================================================ */

/* ---- Membership functions ---- */
static float trimf(float x, float a, float b, float c)
{
    if (x <= a || x >= c) return 0.0f;
    if (x == b)           return 1.0f;
    if (x < b)            return (x - a) / (b - a);
    return (c - x) / (c - b);
}

static float trapmf(float x, float a, float b, float c, float d)
{
    if (x <= a || x >= d) return 0.0f;
    if (x < b)            return (x - a) / (b - a);
    if (x <= c)           return 1.0f;
    return (d - x) / (d - c);
}

/* ---- Input membership (voltage) ---- */
static void fuzzify_voltage(float v, float mu[7])
{
    mu[0] = trapmf(v, -0.279581f, 0.433333f, 0.789790f, 1.146247f); /* V1 */
    mu[1] = trimf (v,  0.433333f, 1.146247f, 2.218739f);             /* V2 */
    mu[2] = trimf (v,  1.146247f, 2.218739f, 3.267661f);             /* V3 */
    mu[3] = trimf (v,  2.218739f, 3.267661f, 4.004432f);             /* V4 */
    mu[4] = trimf (v,  3.267661f, 4.004432f, 4.436431f);             /* V5 */
    mu[5] = trimf (v,  4.004432f, 4.436431f, 4.673981f);             /* V6 */
    mu[6] = trapmf(v,  4.436431f, 4.555206f, 4.673981f, 4.911530f);  /* V7 */
}

/* ---- Output membership: evaluate MF k at temperature t ---- */
static float output_mf(unsigned char k, float t)
{
    switch (k) {
        case 0: return trapmf(t, -40.0f, -20.0f, -10.0f,   0.0f); /* T1 */
        case 1: return trimf (t, -20.0f,   0.0f,  20.0f);         /* T2 */
        case 2: return trimf (t,   0.0f,  20.0f,  40.0f);         /* T3 */
        case 3: return trimf (t,  20.0f,  40.0f,  60.0f);         /* T4 */
        case 4: return trimf (t,  40.0f,  60.0f,  80.0f);         /* T5 */
        case 5: return trimf (t,  60.0f,  80.0f, 100.0f);         /* T6 */
        case 6: return trapmf(t,  80.0f,  90.0f, 100.0f, 120.0f); /* T7 */
        default: return 0.0f;
    }
}

/* ---- Mamdani inference + centroid defuzzification ---- */
#define DEFUZZ_STEP 0.05f   /* resolution of the centroid sweep */
#define DEFUZZ_MIN  (-20.0f)
#define DEFUZZ_MAX  (100.0f)

float fuzzy_temperature(float voltage)
{
    float mu_in[7];
    float mu_rule[7];
    unsigned char k;
    float t, num = 0.0f, den = 0.0f;

    /* Step 1: fuzzify input */
    fuzzify_voltage(voltage, mu_in);

    /* Step 2: apply rules  i,i (1) : 1  ?  mu_rule[k] = mu_in[k]
       (single antecedent, weight = 1, so min() is a no-op) */
    for (k = 0; k < 7; k++)
        mu_rule[k] = mu_in[k];

    /* Step 3: aggregate (max over min(clipped output MF, rule strength))
       and compute centroid on the discrete universe [-20, 100]. */
    for (t = DEFUZZ_MIN; t <= DEFUZZ_MAX; t += DEFUZZ_STEP) {
        float agg = 0.0f;
        for (k = 0; k < 7; k++) {
            float clipped = mu_rule[k] < output_mf(k, t) ? mu_rule[k] : output_mf(k, t);
            if (clipped > agg) agg = clipped;           /* AggMethod = max */
        }
        num += t * agg;
        den += agg;
    }

    if (den > 0.0f)
        return num / den;
    return 0.0f;
}

void main(void)
{
    unsigned int adc;
    float voltaje, voltaje_original, temperatura;

    /* Configure AN0 as analog input (LM35 pin removed; now MF58 divider) */
    TRISAbits.TRISA0 = 1;
    ADCON1 = 0x0E;          /* Vref = VDD, AN0 analog */
    ADCON2 = 0xAE;          /* Right justify, Fosc/64, 2TAD acquisition */
    ADCON0 = 0x01;          /* Channel 0, ADC on */

    lcd_inicio();

    while (1)
    {
        __delay_us(20);

        ADCON0bits.GO = 1;
        while (ADCON0bits.GO == 1);

        adc = ((unsigned int)ADRESH << 8) | ADRESL;

        /* Voltage at the divider midpoint */
        voltaje = voltaje_original = (adc * 5.0f) / 1023.0f;

        /* Clamp to FIS input range */
        if (voltaje < 0.433333f) voltaje = 0.433333f;
        if (voltaje > 4.673981f) voltaje = 4.673981f;

        /* Mamdani FIS from fuzzy.txt */
        temperatura = fuzzy_temperature(voltaje);

        /* Row 1: temperature (FIS output) */
        lcd_comando(0x80);
        lcd_texto("Temp: ");
        lcd_temperatura(temperatura);
        lcd_texto(" C   ");

        /* Row 2: voltage (FIS input) */
        lcd_comando(0xC0);
        lcd_texto("Volt: ");
        lcd_voltaje(voltaje_original);
        lcd_texto(" V  ");
    }
}