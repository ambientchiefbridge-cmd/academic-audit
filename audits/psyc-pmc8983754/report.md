# Audit Report: Course of post COVID-19 disease symptoms over time in the ComPaRe long COVID prospective e-cohort.

- Work ID: `psyc-pmc8983754`
- Track: `psych-behavior`
- DOI: `10.1038/s41467-022-29513-z`
- PMCID: `PMC8983754`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc8983754` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8983754&retmode=xml` (SHA-256: `b8c6fb3ceabcfbd299ac93da04fe89ca4d81b9f9c37d5d89a424b94814b11ef5`)

The paper is a 2022 prospective e-cohort report on post COVID-19 symptoms in 968 adults with laboratory-confirmed infection, enrolled in the ComPaRe long COVID cohort in France, with 5350 person-months of follow-up. Its main results are a 12-month symptom persistence estimate, day-by-day symptom prevalence curves from multistate models, and a patient-impact trend. The canonical source is the PMC JATS XML cached for this bundle. The precheck found one table (Table 1, patient characteristics, raw and weighted columns), three figures, and five supplement files. No retraction, expression of concern, or public scrutiny notice was flagged, so no `prior_scrutiny` entry is required. Crossref lists two Research Square preprint DOIs as linked versions; the preprint text was not compared.

## Audited Claims & Verbatim Quotes

The quotes below were extracted with `desk.py quote` from the cached JATS XML.

- Table 1 header: "Table 1 Patients’ characteristics ( n = 968)."
- Age rows, Table 1: "Age categories—number (%) <24 25 (2.6) 147 (15.2) 24-34 136 (14) 138 (14.3) 35-49 448 (46.3) 259 (26.8) 50-69 337 (34.8) 335 (34.6) >70 22 (2.3) 89 (9.2)"
- Results, weighting: "In the weighted data, patients’ median age was 48 years (interquartile range 32–56) with 57.7% (559/968) men."
- Results, comorbidity text: "In all, 35.1% (340/968) reported comorbidities, 6.3% (61/968) had chronic lung diseases, and 4.2% (41/968) high blood pressure."
- Results, remission: "At 12 months, the probability of symptom persistence (including patients in remission who relapsed) was 84.9% (95% CI 79.8–90.4%)."
- Results, relapse: "Among those who reported full symptom remission, 50/150 (33.3%) subsequently described a relapse for at least one symptom."
- Discussion: "Among patients with post COVID-19 disease, 85% still reported symptoms 1 year after symptom onset."
- Methods, missing data: "Because we used data from an e-cohort, we had no missing data within validated online questionnaires."

## Deterministic Forensic Verification

Two checks were sealed, both `supplement_conservation` in `denominator_conservation` mode. Each tests whether the printed age-category counts of one Table 1 column sum to the stated n = 968, with declared missing or excluded set to 0 from the Methods quote above. Check chk-1 (raw data column: 25, 136, 448, 337, 22) returned a raw gap of 0 and a minimum unexplained gap of 0. Check chk-2 (weighted data column: 147, 138, 259, 335, 89) returned the same. Both verdicts are REPRODUCED_CLEAN.

Rows run: four count-sum reconciliations were computed, covering the age and educational-level categories in both columns. All four sum to 968, so there are no sibling failures to list. The two education reconciliations were not sealed because the paper does not state those categories as mutually exclusive. Sealed: 2 of 4 count-sum rows. Printed percentage cells: 44 were recomputed (22 raw, 22 weighted) as count divided by 968, rounded half-up to one decimal. Of these, 41 reproduce exactly. Three weighted-column cells miss their rounding bound:

- Educational level, 3 or more years, weighted: 559 printed as 57.8%; derived 57.7479%. Miss of 0.0021 percentage points.
- Educational level, other, weighted: 14 printed as 1.5%; derived 1.4463%. Miss of 0.0037 percentage points.
- Comorbidity, thyroid disorder, weighted: 17 printed as 1.7%; derived 1.7562%, which rounds to 1.8. Miss of 0.0062 percentage points.

All three miss by less than 0.2 point, so they are recorded here as discrepancies and left out of the sealed check list. The same weighted count of 559 is printed as 57.7% in the sex row and as 57.8% in the education row. Derived values are computed from the printed counts. No values were read from figure images. Printed values are the Table 1 entries and text quotes above.

Not run: Table 1 reports medians and interquartile ranges only, so no GRIM or GRIMMER test applies. The multi-select comorbidity rows are not a partition and were not summed. The 84.9% persistence estimate and its confidence interval depend on the multistate and Kaplan-Meier estimator and cannot be recomputed from the cached text. The 50/150 = 33.3% ratio was recomputed and matches, but it re-expresses no test statistic and was not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No check failed, so there is no counterfactual count to report. For the denominator checks, a row flags whenever the printed subgroup counts differ from the stated n by any nonzero amount; the kernel gap of 0 is the only passing value. For the percentage cells, the brief's kernel tolerance flags a row only when the derived and printed values differ by more than 2 times the half unit. At one decimal the half unit is 0.05, so the flagging threshold is 0.1 percentage point. The three weighted misses differ by 0.052, 0.054 and 0.056 points respectively, so none of them would flag under that tolerance. The printed 57.8% for the count 559 is reproduced only by a denominator between about 966.2 and 967.97, which contains the whole number 967. The printed 57.7% for the same count, in the sex row, is reproduced only by a denominator between about 967.97 and 969.7, which contains 968. The two printed percentages therefore cannot both come from one denominator.

## Falsification Checks & Alternative Explanations

The methods quote declares no missing data within the validated online questionnaires, so the declared-missing value of 0 is taken from the paper rather than inferred from the sum. Setting declared missing to any positive count would change the gap for both checks, and no such count is stated. Of the alternative denominators considered, 967 reproduces the 57.8% cell but not the 57.7% cell for the same count, and the printed age percentages reproduce on 968 for all ten age cells, so 968 is the denominator the table itself supports.

Whole-row duplication was checked by inspection. The raw and weighted columns have distinct values in every row, and no row is copied from another, so no cloned-tuple finding is raised. Table 1 contains no weighted means, so the weighted-mean conservation rule was not applied.

The Discussion states that the sample "included a majority of women." The raw column gives 201 men (20.8%), and the weighted column gives 559 men (57.7%). The statement matches the raw column. It is recorded as an observation and is not counted as a check.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the two sealed age count checks on Table 1 and the arithmetic reading of the table's percentages. It does not assess the 12-month persistence estimate, the day-by-day symptom prevalence curves, the symptom trend classifications (27, 18 and 8 of 53 symptoms), the impact trends, or the multistate model assumptions. The figures were not digitised, and no values were read from them. The five supplement files were not present in the cache and were not audited. The paper states that statistical code is available on request; no code was available to the audit, so no re-execution was attempted. The verdict is about the printed numbers and their internal consistency only, not about the study design, the validity of the self-reported questionnaire, or the representativeness of the weighting.
