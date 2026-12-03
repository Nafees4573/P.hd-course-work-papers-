#!/usr/bin/env python3
"""Analyze synthetic randomized training-offer data with OLS and HC2 SEs.
Run generator first: python scripts/generate_microeconometrics_data.py
Then: python scripts/analyze_microeconometrics.py
"""
from pathlib import Path
import argparse
import pandas as pd
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=ROOT / 'data/synthetic_training_trial.csv')
    parser.add_argument('--output', type=Path, default=ROOT / 'outputs/microeconometrics_results.csv')
    args = parser.parse_args()
    if not args.input.exists():
        raise SystemExit(f'Missing {args.input}; run scripts/generate_microeconometrics_data.py first.')
    df = pd.read_csv(args.input)
    required = {'training_offer', 'training_received', 'baseline_earnings', 'followup_earnings', 'age', 'education_years', 'urban'}
    if required - set(df.columns):
        raise SystemExit(f"Dataset missing columns: {', '.join(sorted(required - set(df.columns)))}")
    if not set(df['training_offer'].dropna().unique()).issubset({0, 1}):
        raise SystemExit('training_offer must be coded 0/1')

    # Unadjusted randomized-offer contrast (intention-to-treat).
    unadjusted = smf.ols('followup_earnings ~ training_offer', data=df).fit(cov_type='HC2')
    # ANCOVA precision adjustment using pre-treatment covariates only.
    ancova = smf.ols('followup_earnings ~ training_offer + baseline_earnings + age + education_years + urban', data=df).fit(cov_type='HC2')
    # Deliberately descriptive: receipt is selected, so this is not a causal effect.
    receipt_assoc = smf.ols('followup_earnings ~ training_received + baseline_earnings + age + education_years + urban', data=df).fit(cov_type='HC2')

    rows = []
    for name, model, variable, interpretation in [
        ('unadjusted_itt', unadjusted, 'training_offer', 'Randomized offer effect; synthetic data'),
        ('ancova_itt', ancova, 'training_offer', 'Randomized offer effect adjusted for pre-treatment covariates; synthetic data'),
        ('receipt_association_not_causal', receipt_assoc, 'training_received', 'Selected treatment-receipt association only; not causal'),
    ]:
        ci = model.conf_int().loc[variable]
        rows.append({'model': name, 'term': variable, 'estimate': model.params[variable], 'hc2_standard_error': model.bse[variable], 'p_value': model.pvalues[variable], 'ci_95_lower': ci.iloc[0], 'ci_95_upper': ci.iloc[1], 'n': int(model.nobs), 'r_squared': model.rsquared, 'interpretation': interpretation})
    result = pd.DataFrame(rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(args.output, index=False)
    print(result.to_string(index=False, float_format=lambda x: f'{x:.3f}'))
    print('\nInterpretation: offers are randomized in this simulation. Receipt is not randomized; its coefficient is not a causal treatment effect.')
    print('All observations and estimates are synthetic teaching examples, not evidence about real training programs or populations.')

if __name__ == '__main__':
    main()
