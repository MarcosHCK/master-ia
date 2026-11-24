/** Copyright 2026-2027 MarcosHCK
 * @file fuzzy.h
 * @brief Fixed-point evaluator for the Mamdani FIS in system.fis.
 */
#ifndef IA2_FUZZY_H
#define IA2_FUZZY_H

#include "fuzzystructs.h"

/* Returns 1 if any rule fires; otherwise returns 0 and clears all outputs. */
uint8_t fuzzy_evaluate (const FuzzyInputs *inputs, FuzzyOutputs *outputs);

#endif /* IA2_FUZZY_H */