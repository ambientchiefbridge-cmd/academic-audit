# Audit Report: Comparative evaluation of clinical manifestations and risk of death in patients admitted to hospital with covid-19 and seasonal influenza: cohort study.

- Work ID: `nutr-pmc7735416`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj.m4677`
- PMCID: `PMC7735416`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc7735416` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7735416&retmode=xml` (SHA-256: `fd151e66411f308b46db6b3dc107473d6ebd60f01fc1a8480140845eb0f2a67d`)

The design is a retrospective cohort in the US Department of Veterans Affairs system. The study compares 12,676 patients admitted to hospital with seasonal influenza between 2017 and 2019 with 3,641 patients admitted with covid-19 between 1 February and 17 June 2020, 16,317 in total. The primary outcome is time to death. Secondary outcomes are mechanical ventilation, ICU admission and length of stay. Adjusted estimates come from doubly robust models, and competing-risk outcomes use Fine and Gray models. The audited text is the JATS XML of the article. Supplementary figures S1 to S6 and supplementary tables S1 to S4 were not retrieved, so any statement that rests on them is not tested here. The Methods state that covariate values missing for 0.18% (age), 2.56% (eGFR) and 2.02% (BMI) were mean-imputed. No other missing counts are printed for the vital-sign or laboratory rows, which carry no denominator.

## Audited Claims & Verbatim Quotes

The audit covered every numeric row of Tables 1 to 4, the percentages in the Methods and Results text, the hazard ratios and odds ratios with their confidence intervals in the abstract and tables, and the sample-size sentences. Representative verbatim quotes:

- Table 1, cerebrovascular disease: "Cerebrovascular disease 2373 (14.5) 1817 (14.3) 556 (15.37) 0.16"
- Table 1, smoking: "Former 4420 (27.1) 3315 (26.2) 1105 (30.4)"
- Table 1, body mass index: "Overweight (25 to <30) 4872 (29.9) 3829 (30.2) 1043 (28.7)"
- Methods: "168 (1.33%) patients in the seasonal influenza group and 76 (2.08%) patients in the covid-19 group remained in hospital"
- Table 2, deep venous thrombosis: "Deep venous thrombosis 285 (2.3) 141 (3.9)"
- Table 3, death: "Death No (%) 674 (5.3) 676 (18.6) 4.55 (4.09 to 5.07) 4.97 (4.42 to 5.58)"

## Deterministic Forensic Verification

Every percentage was recomputed from its printed count and the printed column n (12,676 influenza, 3,641 covid-19, 16,317 overall). Rounding was half-up, with a tolerance of half a unit at the printed precision.

- Table 1: 26 rows in each of three columns, 78 cells. 69 reproduce. Nine do not: three covid-19 cells that are sealed (cerebrovascular disease, former smoking, overweight), and temperature >38 °C and oxygen concentration <95%, which fail in all three columns and are not sealed.
- Table 2: 40 percentage cells (20 rows by two columns). 39 reproduce. The influenza cell for deep venous thrombosis (285 of 12,676, printed 2.3%) does not and is not sealed (see below).
- Table 3: 6 percentage cells. All reproduce.
- Text percentages: 168 (1.33%) reproduces. 76 (2.08%) does not and is sealed.
- Unadjusted odds ratios: 20 rows were recomputed from the 2 by 2 counts using the column n values, and 14 reproduce fully. Six do not at the printed precision and are not sealed (see below).
- Sealed checks: 11 in total, 4 failing and 7 passing. Together they cover 48 percentage cells, the race and smoking p-value rows, and two odds-ratio or hazard-ratio confidence-interval midpoints.
- Printed p values: the sex, cerebrovascular, chronic kidney disease, peripheral artery disease, hypertension and NSAID p values recompute to 0.647, 0.158, 0.751, 0.142, 0.725 and 0.633 respectively and match at printed precision. The race and smoking block p values are below 0.001, as printed. The temperature row p of 0.002 does not match the recomputed value of 0.0041 from the printed counts (not sealed).

Sealed findings (all are descriptive percentages or a text percentage, none is an effect estimate):

1. Table 1, covid-19 cerebrovascular disease. 556 of 3,641 is 15.2705%, which rounds to 15.27%. The printed value is 15.37%, so one digit differs. No integer count out of 3,641 prints 15.37%.
2. Table 1, covid-19 former smoking. 1,105 of 3,641 is 30.3488%, which rounds to 30.3%. The printed value is 30.4%, which is 0.0012 points beyond the half-unit tolerance.
3. Table 1, covid-19 overweight. 1,043 of 3,641 is 28.6460%, which rounds to 28.6%. The printed value is 28.7%, 0.004 points beyond the half-unit tolerance.
4. Methods text, covid-19 patients remaining in hospital. 76 of 3,641 is 2.0874%, which rounds to 2.09%. The printed value is 2.08%. The GRIM-type test at n = 3,641 and mean 0.0208 (decimals 4) is impossible.

Sealed passing checks: the race and smoking block p values (contingency, chi-square on the printed counts); the covid-19 column percentages of Table 1 (21 rows), Table 2 (20 rows) and Table 3 (3 rows); and the CI midpoints of the adjusted hazard ratio for death (4.97) and the adjusted odds ratio for acute kidney injury (1.52).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed finding the value that reproduces the printed count and the printed denominator is stated below. The reproducing value is a recomputation, not a claim about the source data.

- Cerebrovascular disease (covid-19): 15.27% reproduces the count of 556 on 3,641. Alternative denominators of 3,617 or 3,618 would reproduce 15.37% with the same count, but those bases fail the other covid-19 comorbidity rows of the same block (for example chronic kidney disease, printed 43.1%, gives 43.38% on 3,617), so they are not the denominator.
- Former smoking (covid-19): 30.3% reproduces on 3,641. Bases 3,635 to 3,640 pass the never and current rows, but the three smoking categories already sum to 3,641 (1,979 + 1,105 + 557), so the block denominator must be 3,641. Counts that print 30.4% on 3,641 (1,106 to 1,108) would break the partition.
- Overweight (covid-19): 28.6% reproduces on 3,641. Bases 3,637 to 3,640 pass the row alone, but the four BMI categories already sum to 3,641 (109 + 760 + 1,043 + 1,729), so the block denominator is 3,641. Counts that print 28.7% on 3,641 (1,044 to 1,046) would break the partition.
- Text percentage: 2.09% reproduces. No base up to 3,641 prints 2.08% (the feasible bases are 3,646 to 3,662), and no integer count on 3,641 prints 2.08%.

The unsealed rows that could not be bound are listed in the next section with their reasons.

## Falsification Checks & Alternative Explanations

For each sealed failing check the following alternatives were tested. First, a smaller denominator: every base from the count up to the printed n was tested, and each base that reproduces the printed value was checked against the other rows of the same block. Second, a partition: the race, smoking and BMI blocks of Table 1 each sum exactly to 3,641 in the covid-19 column, so a smaller block denominator is not available. Third, rounding: the printed value was compared with the exact value at the printed precision, with no allowance beyond half a unit. Fourth, the methods: the paper states that group comparisons used chi-square tests and the covariates were mean-imputed; no statement says that the covid-19 cerebrovascular, smoking or BMI rows were computed on a subset. The text says the covariates with missing values were mean-imputed, which keeps every covariate row at its full n.

Unsealed discrepancies, with the reason each was not sealed:

- Table 1, temperature >38 °C (influenza 12.9%, covid-19 14.9%, overall 13.3%; p 0.002) and oxygen concentration <95% (40.0%, 32.2%, 38.2%). The printed values fit smaller bases, but the paper states no missing count for these vital-sign rows, and the bases that fit the two rows differ in the influenza column. The temperature p of 0.002 does not match the recomputed 0.0041. Not sealed: the denominator is unstated.
- Table 2, deep venous thrombosis, influenza (285, printed 2.3%). 285 of 12,676 is 2.25%, which rounds to 2.2. The kernel would fail this cell, but the influenza denominator 12 676 is printed as a space-separated total and no pair of other printed integers adds or subtracts to it, so it cannot be bound. Counts that 2.3% of 12,676 implies: 286 to 297. Not sealed: printed as a space-separated total, cannot be bound.
- Table 2, unadjusted odds ratios from the printed counts. AKI recomputes to 1.4546 (printed 1.46). Troponin recomputes to 1.7168 with CI 1.49 to 1.98 (printed 1.73, CI 1.51 to 1.99). ALT above 5 times ULN recomputes to 3.69 with CI 3.14 to 4.34 (printed 3.46, CI 2.95 to 4.06). The CPK above 1000 lower limit recomputes to 2.0745 (printed 2.08). Myocarditis upper limit recomputes to 16.93 (printed 16.92), and ALT above 40 upper limit to 2.8451 (printed 2.84). No repository check recomputes an odds ratio from counts, and the analysed sample for these outcomes is not stated, so none is sealed.
- Table 1, median temperature in covid-19 (37.1, IQR 34.4 to 36.7). The median lies above the printed upper quartile. Table 3, median days to death in influenza (18, IQR 6 to 17). The same ordering problem occurs. No repository check tests median against IQR, so these are reported only.
- Seven ratio confidence intervals that the midpoint scan flagged (for example unadjusted stroke 1.96 with limits 1.45 and 2.63) lie within the rounding bounds of their printed limits when the half-unit tolerance is applied, so they are not findings.
- Table 1, age SD (printed 12.91). The exact pooled SD from the printed group values is 12.946. Allowing one-decimal rounding of the group SDs gives 12.896 to 12.996, which contains the printed value, so it is not a finding.
- Adjusted hazard ratios, adjusted odds ratios, excess outcomes per 100 patients and the length-of-stay regression depend on doubly robust and Fine and Gray models that cannot be recomputed from the printed summaries.

## Limitations & Scope of Verdict

The verdict rests on four sealed findings, each a difference of 0.01 to 0.10 percentage points between the printed and recomputed value of a descriptive percentage. None of them feeds the hazard ratios, odds ratios or excess-risk estimates that form the paper's headline results, and the headline finding impact is recorded as does_not_affect_headline. The audit is limited to the printed article text and tables from the cached JATS XML. Supplementary material was not retrieved, so the supplementary tables and figures that the paper cites are untested. The influenza denominator 12,676 is printed with a space and cannot be bound by the repository checker, so every influenza-column percentage that was recomputed by hand is unsealed, and the one influenza-column kernel failure (deep venous thrombosis) is reported as unsealed. Adjusted estimates and model-based quantities were not recomputed, and the unadjusted odds ratios that differ from the counts are reported without a sealed verdict because the analysed sample is not stated. The audit makes no statement about the underlying patient records, which were not available, and no statement about the study's validity beyond the arithmetic checked here.
