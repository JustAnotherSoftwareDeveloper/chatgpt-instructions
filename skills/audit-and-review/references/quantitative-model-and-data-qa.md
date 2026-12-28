# Quantitative Models, Financial Reconciliations, And Structured Data QA

Apply the UK AQuA Book, UK National Audit Office (NAO) *Framework to Review Models*, ICAEW spreadsheet/financial-model audit mechanics, and DAMA-DMBOK data-quality principles to spreadsheets, financial projections, reserve studies, budget reconciliations, and structured datasets.

## Proportionate Analytical QA & 4-Layer Model Audit (AQuA Book / NAO / ICAEW)

Separate mathematical correctness (verification) from modeling suitability (validation), and scale checks to decision stakes:

1. **Inputs & Provenance:** Inspect source data credibility, starting balances, units, time periods, duplicates, missing values, and manual copy-paste transfer boundaries between systems.
2. **Assumptions & Optimism Bias (AQuA Book):** Extract every explicit and implicit assumption into a clear list. Test for optimism bias (understated costs/timelines, overstated savings/growth), cross-document consistency, and classify **data**, **structural**, and **parameter** uncertainty. Ask the AQuA Book materiality test: *"Which decision becomes unsafe if this central assumption is wrong?"*
3. **Calculation Logic & Structural Controls (ICAEW / NAO):**
   - Check separation of inputs, calculations, and outputs—flushing out hardcoded "magic numbers" or manual overrides buried inside formula rows/columns.
   - Verify **vertical footing** (column sums), **horizontal/vertical cross-footing** (row totals matching grand totals, catching clipped `SUM` ranges), and period-to-period **roll-forward equations** (`Opening Balance + Additions/Contributions + Interest - Expenditures/Disposals = Closing Balance`).
   - Verify **real (constant-dollar) vs. nominal (inflation-adjusted)** consistency across cash flows and discount rates, compounding frequency (nominal vs. effective, annual vs. monthly), fiscal-vs.-calendar timing, tax/contingency/escalation double-counting or omissions, denominators, and rounding drift.
   - Run boundary, zero/extreme-input, and directional stress tests to confirm the model behaves sensibly under edge conditions.
4. **Outputs & Sensitivity:** Verify outputs answer the actual question, test sensitivity to load-bearing uncertain inputs, and flag false single-point precision where ranges or scenarios are required.

## Independent Recalculation & 7-Class Model Defect Taxonomy

- **Use deterministic tools:** Independently recalculate consequential totals, rates, NPVs, and reconciliations with active calculation/Python tools whenever inputs are available rather than trusting mental arithmetic. State the basis and ceiling of any approximation plainly—never present rough plausibility checks as full model verification.
- **Classify model defects cleanly:** Separate (1) **Calculation/formula errors**, (2) **Input/data errors**, (3) **Unsupported or biased assumptions**, (4) **Inappropriate modeling choices**, (5) **Missing scope components**, (6) **Presentation/interpretation errors**, and (7) **Unavoidable uncertainty**.

## Multi-Document Budget & Financial Reconciliation

When reconciling figures across spreadsheets, reports, contracts, invoices, and correspondence:

- Map exact scope, period, basis (cash vs. accrual, gross vs. net, pre-tax vs. post-tax), and currency/inflation basis before calling two numbers inconsistent.
- Apply an explicit **authoritative record hierarchy** when sources conflict (typically: executed contract / statutory filing > audited ledger / primary transaction table > summary report > informal email or slide), flagging unresolved variances with exact record locations.

## Structured Dataset & Transformation-Regression QA (DAMA-DMBOK)

Evaluate datasets across DAMA-DMBOK's six dimensions—**Completeness**, **Uniqueness**, **Timeliness**, **Validity** (format/range/schema compliance), **Accuracy** (match to real-world truth—distinct from syntactic validity), and **Consistency** across tables—and hunt specifically for destructive transformation regressions:

- Row-count and primary-key-set deltas before vs. after edits (silent truncation or dropped records).
- Coerced nulls/zeros, clipped strings, encoding corruption, or locale date-format swaps (`MM/DD` vs. `DD/MM`).
- Entity-resolution near-duplicates (case, whitespace, punctuation, or alias splits inflating counts).
- Taxonomy/classification boundary drift and join-fanout multiplication distorting aggregate sums.
