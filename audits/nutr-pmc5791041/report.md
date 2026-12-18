# Audit Report: Migraine and risk of cardiovascular diseases: Danish population based matched cohort study.

- Work ID: `nutr-pmc5791041`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj.k96`
- PMCID: `PMC5791041`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc5791041` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5791041&retmode=xml` (SHA-256: `520ad5ebd63e436c46f33e2cc8de3051c6e4faf3d1b3e10446d28f675e8caefa`)

The target is a 2018 BMJ report of a population-based matched cohort study. The abstract describes comorbidity-adjusted hazard ratios of cardiovascular outcomes from Cox regression, with comparison individuals matched on age, sex and calendar year. Table 1 lists a migraine cohort of 51,032 people, a migraine-without-aura subgroup of 16,993, a migraine-with-aura subgroup of 13,076, and a general-population comparison cohort of 510,320. Median age is 35 years in the migraine cohort. Table 2 gives cumulative incidence per 1000 and adjusted hazard ratios for seven cardiovascular outcomes by time since diagnosis, split by aura status. Table 3 gives the same outcomes split by sex. The JATS source was retrieved from the PMC efetch anchor above and is the only text source used.

## Audited Claims & Verbatim Quotes

Four hazard-ratio cells were sealed as checks. Each quote below was extracted with the desk quote tool and matches the JATS source:

- Table 2, myocardial infarction, 0-19 years, without aura: "1.22 (1.01 to 1.48)".
- Table 2, ischaemic stroke, 0-19 years, with aura: "2.49 (2.16 to 2.86)".
- Table 2, atrial fibrillation or atrial flutter, 0-19 years, with aura: "1.31 (1.11 to 1.55)".
- Table 3, men, atrial fibrillation or atrial flutter, 0-19 years: "1.11 (0.97 to 1.27)".

The methods statement used for every check is the abstract phrase "Comorbidity adjusted hazard ratios of cardiovascular outcomes based on Cox regression analysis." The table footnotes state that the models are adjusted for diabetes, obesity, hyperlipidaemia, hypercholesterolaemia, hypertension, valvular heart disease, chronic obstructive pulmonary disease, renal failure, liver disease, cancer, alcoholism related diseases and diseases of thyroid.

## Deterministic Forensic Verification

Scope of the scan. Every hazard-ratio cell in the hazard-ratio columns of Tables 2 and 3 was recomputed: 112 cells in total, seven outcomes by four time windows by two aura or sex groups. For each cell the midpoint of the 95% interval on the log scale was computed as the exponential of the mean of the log bounds, and it was compared with the printed estimate. All 112 cells fall within the kernel tolerance of two half-units at two decimals (0.010) of their printed estimates. The closest cell is the 1.28 row described below.

Sealed checks. Four cells have log-scale interval widths above 0.05 and were therefore treated as substantive rather than containment-only. Their derived midpoints are: 1.2226 for 1.22 (1.01 to 1.48); 2.4855 for 2.49 (2.16 to 2.86); 1.3117 for 1.31 (1.11 to 1.55); and 1.1099 for 1.11 (0.97 to 1.27). Each derived midpoint rounds to its printed estimate, with differences of 0.0026, 0.0045, 0.0017 and 0.0001 respectively. The four checks were run with the table_ratio_and_subgroup kernel in log_ratio_ci_midpoint mode.

Near-threshold row. Table 2, myocardial infarction, more than 5 to 19 years, without aura, prints 1.28 (0.99 to 1.63). Its derived midpoint is 1.2703, a difference of 0.0097 from the printed estimate, which is inside the 0.010 tolerance but close to it. It was not sealed as one of the four checks; its result is reported here from the scan.

Table 1 percentages. All 52 printed percentages in Table 1 were recomputed as count divided by the column denominator and rounded to one decimal. All 52 reproduce. These were not sealed as kernel checks because the available contingency mode needs a complete two-way table, and Table 1 only gives one count per cell.

Cumulative incidence columns. The cumulative incidence columns of Table 2 and Table 3 are not ratios and were not tested for midpoint symmetry.

Figures. The article has two figures. Their image data were not read, and no value in this report comes from a figure.

Counts. Rows run: 112 hazard-ratio cells scanned, 4 substantive checks sealed. Checks that missed: none.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is simple. For a Cox hazard ratio with a symmetric Wald interval on the log scale, the printed estimate should equal the exponential of the midpoint of the log bounds. The check therefore asks whether the printed estimate and printed bounds are arithmetically compatible, not whether the estimate is correct. The tolerance applied is two half-units at the printed decimal places, which is 0.010 at two decimals. A row would be flagged only if the derived midpoint differs from the printed estimate by more than 0.010. No printed value was altered to fit this rule.

Printed values used: the four hazard ratios and their bounds listed above. Derived values: the four log-scale midpoints and the 112-cell scan differences. No value was read from a figure image. The check does not depend on any counterfactual value, because no printed estimate was found to fail. For completeness, the only row near the threshold is the 1.28 cell, and its derived value of 1.2703 would round to 1.27 at two decimals. That row is reported as a near-threshold observation, not as a discrepancy.

## Falsification Checks & Alternative Explanations

The main benign alternative is that some intervals are not symmetric on the log scale, for example profile-likelihood or exact intervals. If that were true, a midpoint mismatch would not indicate an arithmetic problem. None of the four sealed rows shows a mismatch, so this alternative does not change any sealed result. The methods statement in the abstract names Cox regression but does not state the interval method, so symmetry is assumed rather than verified from the text.

A second alternative is that some printed hazard ratios were rounded from different unrounded bounds. The two-half-unit tolerance already absorbs this. The near-threshold 1.28 cell is the only row where the difference is close to the tolerance limit, and it is inside the limit.

Table 1 subgroup counts do not sum to the migraine cohort total: 16,993 plus 13,076 is 30,069, against 51,032. The footnote says the subgroups are patients with available aura information. The subgroup and total counts are therefore not a partition, and no conservation check was run on them. The migraine cohort total of 51,032 and the comparison cohort total of 510,320 were used only as denominators for the Table 1 percentage recomputation.

The supplement listed in the precheck cache was not retrieved, so no check depends on it.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the four sealed arithmetic checks on hazard-ratio intervals. It does not verify the cohort construction, the matching, the follow-up, the event ascertainment, the model covariates, or the numerical estimates against any source data, because none of those were provided. The 52 Table 1 percentage checks were recomputed and reproduce, but they are reported here and not counted toward the verdict. The two figures were not read. The supplement was not retrieved. The verdict is a statement about internal arithmetic in the printed tables and nothing beyond that.
