/** Copyright 2026-2027 MarcosHCK
 * @file lcd.h
 * @brief HD44780-compatible character LCD interface (4-bit, 16x2).
 */
#ifndef IA2_LCD_H
#define IA2_LCD_H

#include <stdint.h>

void lcd_init (void);
void lcd_clear (void);
void lcd_set_cursor (uint8_t row, uint8_t column);
void lcd_command (uint8_t command);
void lcd_write_char (char character);
void lcd_write_string (const char *text);
void lcd_write_uint (uint16_t value, uint8_t width);

#endif /* IA2_LCD_H */