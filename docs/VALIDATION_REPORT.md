# Release verification

Version 4.0.0 · 29 December 2026

## Workbook identity

The packaged [management dashboard](../dashboard/Amazon_India_Management_Dashboard.xlsx) matches the supplied updated workbook byte for byte. Its SHA-256 digest is `f713595d8edeaff60207d03c14904fd6e9b09e8a88ac9e43803027fa1e08317c`. The [source digest](../data/README.md) tracks the original dataset separately.

## Recalculation results

| Selection | Sales (₹) | Profit (₹) | Orders | Units |
|---|---:|---:|---:|---:|
| All orders | 155,789,893.89 | 33,167,008.49 | 10,000 | 24,926 |
| Year 2025 | 57,426,873.03 | 12,202,423.41 | 3,744 | 9,372 |
| Show all orders with 2025 retained | 155,789,893.89 | 33,167,008.49 | 10,000 | 24,926 |
| Apply filters again | 57,426,873.03 | 12,202,423.41 | 3,744 | 9,372 |
| Clear year to All | 155,789,893.89 | 33,167,008.49 | 10,000 | 24,926 |

A spreadsheet calculation engine exercised the baseline, year change, pause, resume and reset. All 19 workbook checks agreed in each state. A fresh render of the supplied file reproduced the 2025 totals. The [one-page PDF](../screenshots/dashboard.pdf) contains the full dashboard render. The [2025 image](../screenshots/dashboard-2025.png) focuses on the filters, KPI cards and trend.

## Independent source checks

Run `python3 scripts/validate_repository.py` from the repository root. It uses the Python standard library. The same command runs in the [GitHub workflow](../.github/workflows/validate.yml).

- Verify the original file checksum and compare all 13 source fields, including order dates, across the original, the cleaned copy and both embedded datasets.
- Check workbook relationships, ten sheets, eight linked filters, the comparison switch, the category-dependent product lists and the ranking selector.
- Check 10,000 inclusion formulas, 15 cached measures, 19 reconciliations, 16 charts, 15 interpretations and 14 histogram frequencies.
- Recompute eleven scenarios directly from order records, covering each filter, all orders, a combined selection and an empty intersection. For 2025 + UPI + Delivered the expected figures are ₹23,606,405.86 sales, ₹5,604,241.00 profit, 1,540 orders and 3,844 units.

## Matched dates in the README

| Inclusive period | Orders | Sales (₹) | Profit (₹) |
|---|---:|---:|---:|
| 1 Jan – 30 Aug 2025 | 2,473 | 38,251,700.72 | 8,014,077.28 |
| 1 Jan – 30 Aug 2026 | 2,551 | 41,350,200.73 | 8,833,475.92 |

Growth equals the newer amount divided by the earlier amount minus one. Exclude 31 August 2025 to match the final observed day in 2026.

## Scope

The Python checks inspect stored formulas and results and calculate reference totals from source rows. They do not emulate Excel's user interface. Microsoft Excel desktop interaction and the hosted GitHub Actions run must be checked separately after download and upload. See the [acceptance steps](DYNAMIC_FILTER_GUIDE.md).
