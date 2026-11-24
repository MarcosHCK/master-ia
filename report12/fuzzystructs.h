/** Copyright 2026-2027 MarcosHCK
 * @file fuzzystructs.h
 * @brief Fixed-capacity types shared by the fuzzy evaluator and generated tables.
 */
#ifndef IA2_FUZZYSTRUCTS_H
#define IA2_FUZZYSTRUCTS_H

#include <stdint.h>

#define FUZZY_MAX_INPUTS       4u
#define FUZZY_MAX_OUTPUTS      4u
#define FUZZY_MAX_INPUT_MFS   4u
#define FUZZY_MAX_OUTPUT_MFS  3u

typedef enum
{
  FUZZY_TRIANGLE,
  FUZZY_TRAPEZOID
} FuzzyMFType;

typedef struct
{
  int16_t a;
  int16_t b;
  int16_t c;
  int16_t d;
  uint8_t type;
} FuzzyMF;

typedef struct
{
  uint8_t antecedent[FUZZY_MAX_INPUTS];
  uint8_t consequent[FUZZY_MAX_OUTPUTS];
} FuzzyRule;

typedef struct
{
  /* Raw 10-bit ADC readings for AN0, AN1, AN2, and AN3, respectively. */
  uint16_t ut_adc;
  uint16_t tdiff_adc;
  uint16_t td_adc;
  uint16_t ev_adc;
} FuzzyInputs;

typedef struct
{
  /* Defuzzified outputs as integer percentages in the range 0-100. */
  uint8_t cs;
  uint8_t fs;
  uint8_t mo;
  uint8_t fn;
} FuzzyOutputs;

#endif /* IA2_FUZZYSTRUCTS_H */