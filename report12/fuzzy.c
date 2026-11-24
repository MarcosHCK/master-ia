/** Copyright 2026-2027 MarcosHCK
 * @file fuzzy.c
 * @brief Fixed-point Mamdani inference translated from system.fis.
 */
#include "fuzzy.h"
#include "fuzzytables.h"

#define FUZZY_MEMBERSHIP_MAX  1000u
#define FUZZY_OUTPUT_MAX      100u

static uint16_t fuzzy_membership (const FuzzyMF *mf, int16_t x)
{
  int32_t numerator;
  int16_t denominator;

  if (mf->type == FUZZY_TRAPEZOID)
    {
      if (x < mf->a || x > mf->d)
        return 0u;

      if (x >= mf->b && x <= mf->c)
        return FUZZY_MEMBERSHIP_MAX;

      if (x < mf->b)
        {
          denominator = (int16_t)(mf->b - mf->a);
          if (denominator <= 0)
            return FUZZY_MEMBERSHIP_MAX;

          numerator = (int32_t)(x - mf->a) * FUZZY_MEMBERSHIP_MAX;
          return (uint16_t)(numerator / denominator);
        }

      denominator = (int16_t)(mf->d - mf->c);
      if (denominator <= 0)
        return FUZZY_MEMBERSHIP_MAX;

      numerator = (int32_t)(mf->d - x) * FUZZY_MEMBERSHIP_MAX;
      return (uint16_t)(numerator / denominator);
    }

  if (x < mf->a || x > mf->c)
    return 0u;
  if (x == mf->b)
    return FUZZY_MEMBERSHIP_MAX;

  if (x < mf->b)
    {
      denominator = (int16_t)(mf->b - mf->a);
      if (denominator <= 0)
        return FUZZY_MEMBERSHIP_MAX;

      numerator = (int32_t)(x - mf->a) * FUZZY_MEMBERSHIP_MAX;
      return (uint16_t)(numerator / denominator);
    }

  denominator = (int16_t)(mf->c - mf->b);
  if (denominator <= 0)
    return FUZZY_MEMBERSHIP_MAX;

  numerator = (int32_t)(mf->c - x) * FUZZY_MEMBERSHIP_MAX;
  return (uint16_t)(numerator / denominator);
}

static int16_t fuzzy_adc_to_input (uint16_t adc, uint8_t input_index)
{
  int32_t scaled_value;

  if (adc > 1023u)
    adc = 1023u;

  scaled_value = (int32_t)adc * input_span[input_index];
  return (int16_t)(input_min[input_index] + scaled_value / 1023L);
}

static uint8_t fuzzy_defuzzify (const uint16_t mf_strengths[3],
                                uint8_t output_index)
{
  uint32_t weighted_sum = 0UL;
  uint32_t membership_sum = 0UL;
  uint8_t output_value;
  uint8_t mf_index;

  for (output_value = 0u; output_value <= FUZZY_OUTPUT_MAX; output_value++)
    {
      uint16_t aggregated_membership = 0u;

      for (mf_index = 0u; mf_index < output_mf_count[output_index]; mf_index++)
        {
          uint16_t output_membership;
          uint16_t clipped_membership;

          if (mf_strengths[mf_index] == 0u)
            continue;

          output_membership = fuzzy_membership (
            &output_mfs[output_index][mf_index], output_value);
          clipped_membership = (output_membership < mf_strengths[mf_index])
                                 ? output_membership
                                 : mf_strengths[mf_index];

          if (clipped_membership > aggregated_membership)
            aggregated_membership = clipped_membership;
        }

      weighted_sum += (uint32_t)output_value * aggregated_membership;
      membership_sum += aggregated_membership;
    }

  if (membership_sum == 0UL)
    return 0u;

  /* Discrete centroid, sampled at 1% intervals across the FIS output range. */
  return (uint8_t)((weighted_sum + membership_sum / 2UL) / membership_sum);
}

uint8_t fuzzy_evaluate (const FuzzyInputs *inputs, FuzzyOutputs *outputs)
{
  int16_t input_values[FUZZY_INPUT_COUNT];
  uint16_t input_strengths[FUZZY_INPUT_COUNT][FUZZY_MAX_INPUT_MFS];
  uint16_t output_strengths[FUZZY_OUTPUT_COUNT][FUZZY_MAX_OUTPUT_MFS] =
    { { 0u } };
  uint8_t rule_index;
  uint8_t input_index;
  uint8_t any_rule_fired = 0u;

  if (outputs == 0)
    return 0u;

  outputs->cs = 0u;
  outputs->fs = 0u;
  outputs->mo = 0u;
  outputs->fn = 0u;

  if (inputs == 0)
    return 0u;

  input_values[0] = fuzzy_adc_to_input (inputs->ut_adc, 0u);
  input_values[1] = fuzzy_adc_to_input (inputs->tdiff_adc, 1u);
  input_values[2] = fuzzy_adc_to_input (inputs->td_adc, 2u);
  input_values[3] = fuzzy_adc_to_input (inputs->ev_adc, 3u);

  for (input_index = 0u; input_index < FUZZY_INPUT_COUNT; input_index++)
    {
      uint8_t mf_index;

      for (mf_index = 0u; mf_index < input_mf_count[input_index]; mf_index++)
        input_strengths[input_index][mf_index] = fuzzy_membership (
          &input_mfs[input_index][mf_index], input_values[input_index]);

      while (mf_index < FUZZY_MAX_INPUT_MFS)
        input_strengths[input_index][mf_index++] = 0u;
    }

  for (rule_index = 0u; rule_index < FUZZY_RULE_COUNT; rule_index++)
    {
      uint16_t strength = FUZZY_MEMBERSHIP_MAX;

      for (input_index = 0u; input_index < FUZZY_INPUT_COUNT; input_index++)
        {
          uint8_t mf_index = fuzzy_rules[rule_index].antecedent[input_index];
          uint16_t membership;

          /* A zero antecedent in a FIS rule means don't-care. */
          if (mf_index == 0u)
            continue;

          if (mf_index > input_mf_count[input_index])
            {
              strength = 0u;
              break;
            }

          membership = input_strengths[input_index][mf_index - 1u];
          if (membership < strength)
            strength = membership;
        }

      if (strength > 0u)
        {
          uint8_t output_index;

          any_rule_fired = 1u;
          for (output_index = 0u; output_index < FUZZY_OUTPUT_COUNT; output_index++)
            {
              uint8_t mf_index = fuzzy_rules[rule_index].consequent[output_index];

              if (mf_index > 0u &&
                  strength > output_strengths[output_index][mf_index - 1u])
                output_strengths[output_index][mf_index - 1u] = strength;
            }
        }
    }

  /* Return safe zero outputs if an input combination has no active rule. */
  if (any_rule_fired == 0u)
    return 0u;

  outputs->cs = fuzzy_defuzzify (output_strengths[0], 0u);
  outputs->fs = fuzzy_defuzzify (output_strengths[1], 1u);
  outputs->mo = fuzzy_defuzzify (output_strengths[2], 2u);
  outputs->fn = fuzzy_defuzzify (output_strengths[3], 3u);
  return 1u;
}