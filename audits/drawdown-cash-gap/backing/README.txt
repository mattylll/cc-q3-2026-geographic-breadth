Development Finance: Budget for the Cash Gap Before Each Drawdown
Matt Lenzie / Construction Capital, 2 December 2026
CC-DF-2026Q3-A14 | Supporting hypothetical illustration, not an independent study

All model inputs, scenarios and outputs are invented. No lender, borrower or project observations are included. The assumed 80% reimbursement of construction-only costs is not an offered LTC ratio. Zero, one and two-month receipt lags are illustrative choices, not measured or promised processing times.

Run: python3 reproduce.py
No external packages, network or credentials are required. The script writes monthly-schedule.csv, event-ledger.csv, scenario-summary.csv and results.json beside itself. It uses exact whole-GBP arithmetic and validates the event recurrence against independent closed forms.

Costs are paid before any scheduled receipt in each month. Three scenarios use a twelve-month horizon, ten cost payments of GBP150000 and ten assumed debt receipts of GBP120000. No starting cash, sales, principal repayment, land, interest, fees, tax/VAT, retentions, overruns or actual facility conditions are modelled. Drawn debt remains outstanding at the end. This is not a complete development appraisal.

The gap is cumulative modelled construction expenditure less cumulative modelled receipts. It is not automatically an equity requirement, liquidity recommendation, profit, loan offer or contractual entitlement. A real cash forecast needs actual dates, eligible cost definitions, conditions, commitments and the wider project budget. Different event order can produce different peaks. The labels are model months, not dates in Q3 2026.

Existing Q3 sources cited for separate market/planning context remain the 5 October 2026 edition. The sold-data latest transaction is 28 August 2026 with no September records. No original Q3 dataset is reissued or included in this package. Preparing this model in December is not a data refresh.

Component rights are listed in LICENSE.txt. Professional guidance is cited, not reproduced. Shared authorship and commercial affiliation are explicit. No third-party review or endorsement is claimed.
