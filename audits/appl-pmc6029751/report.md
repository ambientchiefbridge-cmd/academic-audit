# Audit Report: Air-quality-related health impacts from climate change and from adaptation of cooling demand for buildings in the eastern United States: An interdisciplinary modeling study.

- Work ID: `appl-pmc6029751`
- Track: `applied-econ`
- DOI: `10.1371/journal.pmed.1002599`
- PMCID: `PMC6029751`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc6029751` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6029751&retmode=xml` (SHA-256: `119b875f871eb9f281579b95a6fd078f6147eceee54c661054e9f08525b82ac7`)

The target is a modeling study that links WRF meteorology, the RBESS building-demand model, the MyPower dispatch model, CMAQ air quality and BenMAP health impacts. It compares a present-day July (2011) with a mid-century July (2069) under two scenarios: climate change alone (MCCO) and climate change with adaptive air-conditioning demand and its power-sector emissions (MCA). The paper prints three tables: Table 1 (data inputs, no numbers), Table 2 (PM2.5 mortality for 14 concentration-response functions) and Table 3 (O3 mortality for 14 rows). Figure 6 carries the means, minima and maxima of the regional hourly distributions, and Figure 3 carries the means of the regional hourly electricity and emission series. The figure images were not read; every figure value used here is taken from the figure captions in the cached JATS XML. Supplementary Tables S2 to S4, S1 Text and the BEAST and KML supplements were not retrieved. Table 2 and Table 3 values are July exposure; the Results text annualizes them by a factor of three, as the Methods state.

## Audited Claims & Verbatim Quotes

The claims were drawn from the Abstract, the Results text, the Discussion, Table 2, Table 3 and the captions of Figures 2, 3 and 6. Four quotations were used as kernel inputs for the two matched comparisons, and the third sealed check uses the mortality paragraph quoted in the next section:

- Results, regional average concentrations paragraph: "average value for present-day (4.26 μg/m 3 )". The printed value is 4.26 μg/m3.
- Figure 6 caption: "PD mean: 4.19 μg/m 3". The printed value is 4.19 μg/m3.
- Results, electricity and emissions paragraph: "summed average hourly eastern US CO 2 emissions increase from 169,000 to 200,000 metric tonnes (18.3%)". The printed value is 18.3%.
- Results, adaptation paragraph: "responsible for hourly average emissions increases of 13.7% for NO X , 17.2% for SO 2 , and 18.5% for CO 2". The printed value for CO2 is 18.5%.

The remaining claims were compared by hand. Each comparison is listed with its printed values in the Falsification section.

## Deterministic Forensic Verification

Two matched comparisons (`claim_consistency`, mode `matched`) and one percentage check (`contingency`) were run. All three failed and are sealed as findings.

1. Present-day regional PM2.5 mean (`chk-pm25-pd-mean`): 4.26 μg/m3 in the Results text against 4.19 μg/m3 in the Figure 6 caption. Both values have two decimals, so the tolerance is 0.01 and the gap of 0.07 exceeds it. Severity tier 2 (table arithmetic). The headline impact is recorded as unclear, because the abstract's percentages depend on which base is used.
2. Hourly average CO2 emission increase (`chk-co2-hourly-increase`): 18.3% in the Results electricity paragraph against 18.5% in the adaptation paragraph. Both have one decimal, so the tolerance is 0.1 and the gap of 0.2 exceeds it. Severity tier 3 (minor rounding). The figure is not in the abstract, so the headline impact is recorded as not affecting the headline.

3. Adaptation increase over climate-only PM2.5 deaths (`chk-pm25-adaptation-pct`, `contingency`): the Results say adaptation "accounts for a 4.8% increase over the impacts from climate change alone (MCCO–PD), which on average causes 12,906" deaths, and give 654 deaths for adaptation. 654 over 12,906 is 5.07% (derived), which rounds to 5.1%. The printed 4.8% equals 654 over the combined total of 13,547 (4.83%). Severity tier 2. The Abstract repeats the 4.8%, but the size of the effect stays near 5%, so the headline impact is recorded as not affecting the headline.

Counts for this report, taken from the final seal: kernel comparisons run 3, passed 0, sealed 3. Containment of point estimates in their own confidence intervals was run for 84 incidence intervals (42 in Table 2 and 42 in Table 3), and all 84 contain the point estimate. Containment is not a substantive test, so no check is sealed for it. Hand recomputations listed below: 19. Within rounding: 8. Tied to a sealed check: 2 (R8, R17). Listed as unsealed with the reason: 8. Not testable from the paper: 1.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the PM2.5 comparison, the printed change of 2.50 μg/m3 and the printed 58.6% reproduce from a base of 4.26 μg/m3: 2.50 divided by 4.26 is 58.69%, and across the printed rounding (2.495 to 2.505 over 4.255 to 4.265) the range is 58.50% to 58.87%. The same 2.50 over the caption base of 4.19 gives 59.67%. The Figure 6 caption means, 6.57 for MCCO and 4.19 for present day, differ by 2.38 (56.8% of 4.19), and the same caption MCCO mean minus the text base of 4.26 gives 2.31 (54.2%). The caption's MCCO mean therefore does not reproduce the printed 2.50 from either base. For the value that would close the CO2 gap, the first printed value would need to read 18.5%: the Figure 3 caption means of 168,800 and 200,100 tonnes give 18.54% (range 18.48% to 18.61%). The 18.3% in the electricity paragraph reproduces from the rounded inputs 169,000 and 200,000 (18.34%, range 17.7% to 19.0%).

For the adaptation-only PM2.5 change, 6.67 minus 6.57 and 2.60 minus 2.50 both give 0.10, so those values are consistent. For the O3 rows, the caption means of 43.4, 48.0 and 48.4 ppbv give climate-only and adaptation-only increases of 4.6 and 5.0 ppbv (10.6% and 11.5%), while the text prints 8.06 and 8.64 ppbv with 14.9% and 15.9%. The text percentages imply a base of about 54 ppbv, so the O3 series quoted in the text appears to use a different averaging or metric than the hourly caption means. That is not a deterministic mismatch, because the metric is not named.

## Falsification Checks & Alternative Explanations

Each sealed comparison was rerun under the alternatives the paper does not rule out. For the PM2.5 comparison, the only alternative averaging the text could refer to is a different time window, and the shared present-day minimum (2.91) and maximum (5.98) in the text and the caption make a different window unlikely. Rounding to one decimal would clear the PM2.5 gap (4.3 and 4.2 differ by one tenth), but the paper prints two decimals for both values, so the one-decimal rerun is not a benign alternative. For the CO2 comparison, the rounded-input alternative reproduces 18.3% but does not reproduce the second printed value for the same series, which is the mismatch that is sealed. The Methods state that MCCO holds EGU emissions at present-day values, so the adaptation comparison and the present-day comparison are one emission series.

The remaining values were recomputed by hand. No kernel mode takes a difference or a percentage change of two printed means, so those are not sealed. Statuses are: within rounding, sealed, not sealed, or not testable.

- R1 [within rounding]: Adaptation-only PM2.5 change: 6.67 minus 6.57 gives 0.10 and 2.60 minus 2.50 gives 0.10 (both in μg/m3).
- R2 [within rounding]: PM2.5 percentages of 58.6% (2.50) and 61.1% (2.60) reproduce from a present-day base of 4.26 (ranges 58.50 to 58.87% and 60.84 to 61.22%).
- R3 [within rounding]: Temperatures: 32.4 to 38.5 °C gives 18.83% (printed 18.8%); 25.6 to 29.1 °C gives 13.67% (printed 13.7%); the difference of 3.5 °C is consistent.
- R4 [within rounding]: NOx emissions increase of 13.7%; the Figure 3 caption means 140 and 160 tonnes are printed to the nearest 10 tonnes and allow 6.9% to 22.2%, which contains the printed value.
- R5 [within rounding]: Annual PM2.5 means of 654, 12,906 and 13,547 deaths and the ranges 87 to 1,245 and 1,320 to 26,481 equal three times the means of the 14 July rows of Table 2 (654.6, 12,905.6 and 13,546.5, each within the rounding bounds of the integer table values).
- R6 [within rounding]: O3 all-cause annual values: 315 (103 + 146 + 66 July deaths), 3,234 (1,057 + 1,509 + 667, rounding range 3,231.5 to 3,234.5) and 3,514 (1,149 + 1,640 + 725), each the annual equivalent of the three-function July mean.
- R7 [within rounding]: O3 adaptation shares of 8.0% and 8.7% from 3,514 and 3,234 (280 divided by 3,514 is 7.97%; 280 divided by 3,234 is 8.66%). The 280 is the difference of the two totals and is not the 315 adaptation-only value (see R18).
- R8 [sealed]: PM2.5 climate-only change: 58.6% with 2.50 gives 59.67% from the Figure 6 caption base of 4.19 (range 59.5 to 59.9%), not 58.6%. The underlying base mismatch is the sealed comparison chk-pm25-pd-mean.
- R9 [not sealed]: PM2.5 climate-only absolute change: printed 2.50 μg/m3, against 6.57 (MCCO caption mean) minus 4.26 (text present-day) = 2.31, or minus 4.19 (caption present-day) = 2.38. No kernel mode takes two printed means and a difference.
- R10 [not sealed]: O3 climate-only change: printed 8.06 ppbv and 14.9% against the Figure 6 hourly means 43.4 (PD) and 48.0 (MCCO), which give 4.6 ppbv (10.6%). The printed percentages imply a base of about 54.1 ppbv, so the O3 series in the text is not identified as the hourly caption series.
- R11 [not sealed]: O3 adaptation-only change: printed 8.64 minus 8.06 = 0.58 ppbv against 48.4 minus 48.0 = 0.4 ppbv from the Figure 6 caption means.
- R12 [not sealed]: Adaptation share of the PM2.5 increase: 3.8% in the Abstract (0.10 over 2.60 is 3.85%) and '2.5% of the 61.1% increase' in the Results. The Results figure is 2.5 percentage points, a different definition from the Abstract share.
- R13 [not sealed]: Adaptation share of the O3 increase: 6.7% in the Abstract (0.58 over 8.64 is 6.71%) and '1.0% of the 15.9% increase' in the Results (1.0 percentage point, a different definition).
- R14 [not sealed]: Electricity demand increase of 28.6%: the text uses the rounded inputs 213 and 274 (28.64%); the Figure 3 caption means 212.9 and 274.2 give 28.74% to 28.85%, which does not contain 28.6.
- R15 [within rounding]: SO2 emissions increase of 17.2%; the Figure 3 caption means 430 and 500 tonnes are printed to the nearest 10 tonnes and allow 13.8% to 18.8%, which contains the printed value.
- R16 [not sealed]: Table 2 additivity: MCA minus MCCO plus MCCO minus PD minus MCA minus PD gives residuals of 23 (Expert F), 28 (Expert L), 16 (Expert B), 7 (Expert K) and 3 (Expert E) July deaths. The paper describes the totals as roughly the sum, and does not state an exact identity, so the residuals are not sealed.
- R17 [sealed]: Adaptation increase of 4.8% over climate-only mortality: 654 over 12,906 is 5.07%. The difference of the printed totals (641 over 12,906) gives 4.97%, and the mean and median of the 14 per-function ratios give 5.22% and 4.94%, so none of these rounds to 4.8. The printed value equals 654 over 13,547 (4.83%). This is the sealed check chk-pm25-adaptation-pct.
- R18 [not testable]: High-hour counts: 4.5% more hours above 60 ppbv and 22% more hours above 8 μg/m3. The hour counts are not printed; July contains 744 hours, which the text states.
- R19 [not sealed]: O3 attribution: the text gives the adaptation-only O3 effect as 315 deaths and the adaptation share of the total as 8.0% (280 over 3,514), so the two attribution figures differ by 35 annual deaths, and the three all-cause O3 rows have July residuals of 11, 15 and 8 deaths (annual 33, 45 and 24) against the sum of their MCCO and adaptation parts.

The adaptation-only mortality values in Table 2 and Table 3 are July values. The text annualizes them by a factor of three, and the sealed checks do not depend on that convention.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on two matched comparisons between printed values and one printed percentage against its stated base. All three fail at the printed precision. The verdict covers only those printed values. It does not assess the model chain, the emission inventory, the concentration-response functions, the validation in S1 Text, or the mortality valuation. The analysis covers one July in one mid-century climate year from one model, as the authors state, and the authors describe the results as exploratory. The figure images were not read, so the caption means were used as printed. The supplementary tables and text were not retrieved, so any value that appears only there was not tested. Items marked not sealed above are listed with their printed values and the reason they were not sealed. No other claim of the paper was tested by a kernel mode.
