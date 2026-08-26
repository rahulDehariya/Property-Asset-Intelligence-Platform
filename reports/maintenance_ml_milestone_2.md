# Maintenance ML — Milestone 2

## Goal
Validate the rebuilt point-in-time dataset and establish a leakage-safe baseline before tuning or deployment.

## Dataset QA
- 13,500 building-month snapshots
- 500 buildings
- 27 monthly snapshots
- Binary target: `maintenance_required_next_90d`
- Positive rate: 44.64%
- No duplicate building/snapshot pairs
- One missing-value pattern: `avg_completion_days_180d`, caused by buildings with no completed maintenance history in the window

## Important semantic cleanup
Zero is not always a real measurement. For buildings with no inspections, condition/issue scores are treated as missing and an `inspection_history_missing` flag is added. Similarly, `9999` days since maintenance is converted to missing with a maintenance-history indicator, and unknown renovation age is treated as missing while retaining the known flag.

## Temporal split
- Train: 2024-02-01 through 2025-08-01
- Validation: 2025-09-01 through 2025-12-01
- Test: 2026-01-01 through 2026-04-01

No random train/test split is used because this is a future-event prediction problem.

## Baseline experiment
Models compared without hyperparameter tuning:
- Logistic Regression
- Random Forest
- XGBoost

The current synthetic data produces modest predictive signal. The baseline run is intentionally used as a diagnostic, not as a score-chasing exercise. The next decision is model/data quality, not blind hyperparameter tuning.

## Interview points to know
- Why temporal splitting is required
- Why ROC-AUC uses predicted probabilities, not hard labels
- Why missing history differs from a measured zero
- Why a baseline is needed before tuning
- Why test data must remain untouched during model selection

## Baseline results
On the untouched 2026 test period:

| Model | ROC-AUC | PR-AUC | F1 |
|---|---:|---:|---:|
| Logistic Regression | 0.623 | 0.541 | 0.564 |
| Random Forest | 0.566 | 0.490 | 0.538 |
| XGBoost | 0.570 | 0.486 | 0.509 |

The baseline is only moderately predictive. This is useful diagnostic information: **do not tune blindly**. The next modeling step should first verify whether the synthetic data generation creates realistic relationships between maintenance events and leading indicators. If not, we improve the data-generating process before adding complexity.
