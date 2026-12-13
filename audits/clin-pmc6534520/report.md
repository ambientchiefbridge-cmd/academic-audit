# Audit Report: Pharmacokinetics and Tolerability of Multiple Doses of Pharmaceutical-Grade Synthetic Cannabidiol in Pediatric Patients with Treatment-Resistant Epilepsy.

- Work ID: `clin-pmc6534520`
- Track: `clinical-trials`
- DOI: `10.1007/s40263-019-00624-4`
- PMCID: `PMC6534520`
- Journal: CNS drugs

## Target Work & Canonical Source Anchors

The target is an open-label, multiple-ascending-dose phase I/II study of cannabidiol oral solution in pediatric patients with treatment-resistant epilepsy, published in CNS Drugs with a published date of 2 May 2019. Sixty-one patients were assigned to three total daily doses of 10, 20 and 40 mg/kg/day, with cohort sizes of 20, 20 and 21. Each patient received a single dose on day 1, no dose on days 2 and 3, and twice-daily dosing on days 4 through 10. The Results section reports a mean age of 7.6 years for the full cohort.

Canonical source anchors:

- `pmc_pmc6534520` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6534520&retmode=xml` (SHA-256: `cc1eaba7fe26d6dfc04dba18a4f699cf62eeea34b2e702ffcb56021642260684`)
- `ctgov_nct02324673` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02324673` (SHA-256: `3cf586a92da0e583ffb3c4ffc8535091d0dbc066682895d8f2a9180fa215f1dd`)

The cached registry record lists first submission on 2014-12-12, a start date of 2015-04-13 and a primary completion date of 2016-05-09. The registry results block contains values that coincide with several printed Table 3 means. The endpoint mapping inside the registry was not audited separately, so those values are noted and not counted.

The study design text describes the targeted composition of each cohort as five infants, nine children and six adolescents. The analysed children subsets in Table 5 have n = 8, 7 and 10, and the cohort 3 total is 21. This is a design-target versus analysed-population difference and is not counted.

## Audited Claims & Verbatim Quotes

The audited claims are the printed values in four table blocks, plus four text statements that depend on printed table cells.

Table blocks: the Table 2 age row for all cohorts; the day-10 Cmax and AUC(0-tau) means for the 40 mg/kg/day cohort in Table 3; the day-10 AUC(0-tau) mean for the 10 mg/kg/day cohort in Table 3; and one Table 5 ratio for cohort 3, Cmax, children versus adolescents. Each was checked against the clobazam-stratified cells in Table 6 or the cohort rows in Table 2.

Verbatim anchors, shortened to the cells used:

- Table 2 age row: "Age, mean (SD), years 7.5 (5.3) 7.7 (5.2) 7.8 (5.4) 7.6 (5.2)".
- Table 3 day-10 40 mg/kg/day row: "2108, 2708 (66.1) 314.5, 426.8 (76.8)".
- Table 3 day-10 10 mg/kg/day row: "507.0, 581.6 (48.7)".
- Table 6 day-10 40 mg/kg/day cells: "453.7, 563.1 (61.4)" and "3130, 3533 (49.1)".
- Table 5 cohort 3 Cmax row: "Children vs. adolescents 119.49 (59.96-238.12)".
- Methods data-analysis sentence: "All observed data were analyzed; missing values were not imputed."

Text statements tested against printed cells: the Results state that clobazam "resulted in a 2.5-fold increase" in cannabidiol exposure at 40 mg/kg/day; the Cmax increase is described as "approximately 2.4-fold"; "approximately half of the patients (52.5%)" received concomitant clobazam; and "seven (53.8%)" of the patients reporting somnolence were on 40 mg/kg/day with clobazam.

## Deterministic Forensic Verification

Printed values are the cell values in the JATS tables. Derived values are computed here from printed cells using the formula stated. No values were read from figure images; the three figures were not used.

Check chk-1 (subgroup_weighted_mean_conservation, Table 2 age). The subgroups are 20 at 7.5 (SD 5.3), 20 at 7.7 (SD 5.2) and 21 at 7.8 (SD 5.4), with a printed total of 61 at 7.6 (SD 5.2). The recomputed n-weighted mean is 7.669. Under rounding of each subgroup mean to one decimal, the exact pooled mean can lie between 7.619 and 7.719, which overlaps the printed window for 7.6. The pooled SD range permitted by the subgroup SDs is 5.164 to 5.265, which contains the printed 5.2. Result: reproduced.

Check chk-2 (subgroup_weighted_mean_conservation, Table 6 to Table 3, day-10 Cmax, 40 mg/kg/day). The subgroups are 12 patients with clobazam at a mean of 563.1 ng/mL and 9 without at 245.1 ng/mL. The n values come from the Table 6 footnotes and sum to the cohort total of 21. The pooled mean is 426.81 (rounding-propagated range 426.77 to 426.87) against the printed 426.8 in Table 3. Result: reproduced.

Check chk-3 (same mode, day-10 AUC(0-tau), 40 mg/kg/day). The subgroups are 12 at 3533 and 9 at 1608 ng-h/mL, summing to 21. The pooled mean is 2708.0 (range 2707.5 to 2708.5) against the printed 2708 in Table 3. Result: reproduced.

Check chk-4 (same mode, day-10 AUC(0-tau), 10 mg/kg/day). The subgroups are 9 at 575.2 and 10 at 587.3, which sum to 19. The printed cohort total is 20. The Methods state that missing values were not imputed, so the check was run with missing_data_disclosed set to true. The pooled mean over 19 patients is 581.57 (range 581.52 to 581.62) against the printed 581.6. Result: reproduced under that disclosed denominator.

Check chk-5 (log_ratio_ci_midpoint, Table 5 cohort 3 Cmax, children versus adolescents). The printed ratio is 119.49 with a 90% interval of 59.96 to 238.12. The geometric midpoint of the interval is 119.49, a difference of 0.00, which is consistent with a log-symmetric interval. The Methods do not describe how the Table 5 intervals were estimated, so this check tests only log-scale symmetry, and the asymmetric-method flag is set to false. Result: reproduced.

Derived reconciliations, not counted as checks:

- All 18 Table 5 ratios recompute from the printed geometric LS means within their rounding-propagated intervals. Example: 335.7 / 636.8 = 52.72, with bounds 52.70 to 52.73 and the printed 52.73.
- All 18 Table 6 ratios of geometric means reproduce within rounding. Example: 3130 / 1245 = 2.514, with bounds 2.513 to 2.516 and the printed 2.51.
- Day-10 geometric means in Table 3 are reproduced by exponentially weighting the Table 6 geometric means: 314.47 (printed 314.5), 2108.41 (printed 2108), 506.97 (printed 507.0), 836.0, 91.0 and 126.06 (printed 126.0).
- Table 7: for all 21 rows, the dose-level counts sum to the all-dose count, and each all-dose percentage equals n / 61 at one decimal place. Example: 39 / 61 = 63.9 percent.
- Text statements: 3130 / 1245 = 2.51, matching "2.5-fold". The day-10 40 mg Cmax ratio is 453.7 / 192.9 = 2.35, matching "approximately 2.4-fold". The clobazam cells in day 1 hold 10 + 10 + 12 = 32 patients, and 32 / 61 = 52.5 percent. Seven of 13 is 53.8 percent. 61 / 84 = 72.6 percent, matching the screening statement.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reconciliation used in checks chk-2 to chk-4. The clobazam-stratified day-10 means in Table 6 combine, weighted by subgroup size, into the all-patient day-10 means in Table 3. No counterfactual value was needed because no check failed.

For sensitivity, the printed total of 426.8 covers the window 426.75 to 426.85. The recomputed pooled value of 426.81 lies 0.064 above the lower edge. A change of about minus 0.11 in the 563.1 cell, or about plus 0.06, would move the pooled value outside that window. For chk-3 the pooled value of 2708.0 sits at the centre of the window 2707.5 to 2708.5, so a shift of about 0.9 in the 3533 cell would be needed to leave it.

For chk-4 the reconstruction uses the 19 patients with AUC data. The printed mean of 581.6 is reproduced only with those weights. Dividing the same weighted sum by the printed cohort total of 20 gives 552.5, which does not match the printed 581.6, so the 19-patient denominator is the one the printed value is consistent with.

For chk-5 the geometric midpoint agrees with the printed ratio to two decimals, so the interval is symmetric on the log scale within the printed precision.

## Falsification Checks & Alternative Explanations

Alternative one: the Table 3 means could be drawn from a population other than the Table 6 subgroups, for example one that includes patients without samples. For the 40 mg/kg/day cohort the counts match (12 + 9 = 21), and the reconstruction holds. For the 10 mg/kg/day cohort the subgroup counts sum to 19, and the printed mean is reproduced only over those 19 patients. This is consistent with the Methods statement that missing values were not imputed, so no further exclusion is inferred.

Alternative two: the printed means could be confused with geometric means or CV percentages. Only the arithmetic-mean column of each cell was used. The geometric-mean columns were used separately in the derived reconciliation above.

Alternative three: rounding of the subgroup means could account for the agreement. Each check was run with the rounding window of the printed precision, and each recomputed pooled value lies inside the window of the printed total.

Each check records the Methods sentence on missing data as its methods quote. The methods do not describe the Table 5 interval estimation, which is noted in the limitations.

Discrepancies seen but not counted:

- The Results give a range of "38.7 to 46.8%" for infants versus children or adolescents, for Cmax and AUC. Table 5 values for the same comparisons span 38.67 to 127.54 percent across all three cohorts. The stated range matches the cohort 3 values only (38.67 and 46.80). This is a scope-of-range wording issue and was not counted.
- The metabolite-to-parent ratio (MRAUC) in Table 4 does not match the ratio of the printed geometric-mean AUC values in Tables 3 and 4 (0.80, 0.75 and 0.76 printed, against 0.845, 0.788 and 0.801 from the mass-based ratio). The text describes these as molar ratios, and the audit did not parameterise a mass-to-molar conversion, so this was not counted. The mean-based MRAUC column was not reproduced by a simple ratio of printed means and was not counted either.
- The text ranges for the 7-OH cannabidiol to cannabidiol ratios (for example 0.38 to 1.07) were not recomputed, because the age-stratified 7-OH values are not printed in the tables, and were not counted.
- The registry results values, 220.0 and 426.8 for day-10 Cmax and 1098 and 2708 for AUC, coincide with printed Table 3 means. The registry endpoint mapping was not audited.
- The cached registry record shows the last update posted 410 days after primary completion. This is noted and not treated as a defect within this audit's scope.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict rests on five table-arithmetic checks, four subgroup mean reconciliations and one log-scale interval symmetry check, together with the derived reconciliations listed above. The audit used the JATS full text, the printed table cells and the cached registry record. It did not use individual-level records, which were not available, and it did not read the figure images.

Not assessed: the statistical model behind the Table 5 ratios, which the Methods do not describe; clobazam and norclobazam concentrations stated in the text (fold changes of 1.3 to 2.8), which are not tabulated; the percentages of mild (26.2%) and moderate (13.1%) adverse events, for which no counts are printed; the supplementary material cited as ESM, which was not in the cached material; and the open-label extension study. The verdict covers only the arithmetic consistency of printed values. It is not a judgement of trial conduct, design, or interpretation.
