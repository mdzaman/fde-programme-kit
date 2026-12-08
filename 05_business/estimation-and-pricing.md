# Estimation and pricing

## Estimate in three numbers
- Days to first value: discovery 2, build 5, evaluate 1, deploy 2 for a tier-1 or tier-2 use case with read-only data.
- Risk multipliers: no data access by day 2 (×1.5), legacy SOAP or batch only (×1.3), tier 3 (×2 plus governance time).
- Run cost per month: model tokens or GPU hours, plus hosting, plus 10–20% of a person for operations.

## Price by outcome, not hours
- Pilot: fixed fee for the 10-day SOW.
- Success fee: a share of the measured saving or a fixed bonus when the KPI target is met.
- Expansion: per additional use case on the same platform (lower, because components are reused).
- Run: monthly fee for monitoring, eval refresh and rollback readiness.

## Value case formula
annual value = cases per year × minutes saved per case ÷ 60 × loaded cost per hour
             + revenue effects (faster turnaround, fewer rejections) − run cost

Show the formula with the client's own numbers; never promise a number you have not measured.
