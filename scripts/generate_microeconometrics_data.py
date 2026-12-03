#!/usr/bin/env python3
"""Generate a reproducible synthetic job-training evaluation dataset.

This creates teaching data, not observations about real people or a real program.
Run from the repository root:
  python scripts/generate_microeconometrics_data.py
"""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--n', type=int, default=2000, help='Number of synthetic participants')
    parser.add_argument('--seed', type=int, default=2026)
    parser.add_argument('--output', type=Path, default=Path('data/synthetic_training_trial.csv'))
    args = parser.parse_args()
    if args.n < 100:
        parser.error('--n must be at least 100 for this teaching example')

    rng = np.random.default_rng(args.seed)
    age = np.clip(np.rint(rng.normal( thirty := 35, 8, args.n)), 18, 60).astype(int)
    education_years = np.clip(np.rint(rng.normal(12, 2.5, args.n)), 6, 20).astype(int)
    urban = rng.binomial(1, 0.58, args.n)
    latent_motivation = rng.normal(0, 1, args.n)  # Deliberately unobserved by the analysis.
    baseline_earnings = np.maximum(0, 250 + 36 * education_years + 2.5 * (age - 30) + 70 * urban + rng.normal(0, 180, args.n))

    # Randomized offer; assigned independently of baseline characteristics.
    offer = rng.binomial(1, 0.5, args.n)
    takeup_probability = 1 / (1 + np.exp(-(-0.15 + 0.35 * latent_motivation + 0.06 * (education_years - 12))))
    takeup = offer * rng.binomial(1, takeup_probability)
    effect = 120 + 15 * urban
    followup_earnings = np.maximum(0, 180 + 0.78 * baseline_earnings + 28 * education_years + 45 * urban + 25 * latent_motivation + effect * takeup + rng.normal(0, 220, args.n))

    data = pd.DataFrame({
        'participant_id': np.arange(1, args.n + 1),
        'age': age,
        'education_years': education_years,
        'urban': urban,
        'baseline_earnings': baseline_earnings.round(2),
        'training_offer': offer,
        'training_received': takeup,
        'followup_earnings': followup_earnings.round(2),
        # Included only to make the simulation's selection mechanism auditable.
        'latent_motivation_simulation_only': latent_motivation.round(4),
    })
    args.output.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(args.output, index=False)
    print(f'Wrote {len(data)} synthetic records to {args.output}')
    print('Reminder: simulated data only; no real-world empirical claims can be inferred.')

if __name__ == '__main__':
    main()
