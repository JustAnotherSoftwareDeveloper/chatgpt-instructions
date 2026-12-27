# Historical And Quantitative Evidence

Load this reference during **Historical And Longitudinal** investigations or whenever a question turns on trends, change over time, prevalence, benchmarks, performance, cost, frequency, or scale.

## Historical Baselines And Periodization

- **Phenomenon-driven baselines:** Choose comparison baselines anchored to structural milestones of the phenomenon under study rather than the earliest conveniently accessible dataset or an arbitrary round year.
- **Alternative periodizations:** Test whether a claimed trend persists or reverses under alternative start dates, economic cycles, or historical eras.
- **Novelty vs. visibility test:** When evaluating whether a practice or trend is historically unusual or newly emerging, explicitly separate four possibilities:
  1. Genuinely new phenomenon.
  2. Real increase in prevalence or intensity.
  3. Newly visible due to better recording, reporting, or media amplification.
  4. Newly described under updated terminology or classification while older precedents existed under different names.

## Quantitative Comparability Checks

Before comparing figures across time, groups, jurisdictions, or vendors, verify alignment on every material dimension:

- **Absolute counts vs. normalized rates:** Check the denominator (per capita, per transaction, share of GDP, active users, eligible population) so population or volume growth does not masquerade as a rate shift.
- **Real vs. nominal values:** Adjust monetary series for inflation, currency changes, or purchasing power when comparing across years or regions.
- **Distributions vs. averages:** Inspect medians, percentiles, and dispersion whenever outliers or skew could make an arithmetic mean misleading.
- **Cohorts and subgroups:** Check whether aggregate trends hide compositional shifts, regional divergence, or Simpson-type aggregation effects across subgroups.
- **Sampling and benchmarks:** Inspect sample size, sampling method, representativeness, practical workload realism (for technical/vendor claims), and total underlying costs rather than cherry-picked benchmark configurations.

## Measurement Validity And Data Provenance

- **Structural breaks:** Watch for changes in legal definitions, survey wording, reporting mandates, accounting rules, or data-collection methods that manufacture artificial jumps or drops in a time series.
- **Epistemic type of every figure:** Explicitly separate:
  - *Directly measured values* (observed administrative or empirical counts).
  - *Modeled estimates* (imputed, seasonally adjusted, or statistically inferred figures).
  - *Projections and forecasts* (assumption-dependent forward estimates).
  - *Derived calculations* (ratios, growth rates, or unit conversions computed from source inputs).
- **Calculation discipline:** Use available Python or calculation tools whenever computing multi-step rates, inflation adjustments, or unit conversions materially improves numerical accuracy, and show the exact inputs used.
- **Missing or incompatible series:** Report gaps, incompatible definitions, or non-comparable denominators plainly rather than silently interpolating, splicing incompatible series, or inventing bridge values.
