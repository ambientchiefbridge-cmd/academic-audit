# Audit Report: Hypertension screening, awareness, treatment, and control in India: A nationally representative cross-sectional study among individuals aged 15 to 49 years.

- Work ID: `psyc-pmc6499417`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pmed.1002801`
- PMCID: `PMC6499417`
- Journal: PLoS Medicine (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6499417` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6499417&retmode=xml` (cached as `PMC6499417_fullText.xml`; the sealed `source_snapshot.json` records its digest)

The paper reports a cross-sectional analysis of the India National Family Health Survey 4 (2015 to 2016) among 731,864 adults aged 15 to 49 years after exclusions. It describes a hypertension care cascade (screened, aware, treated, controlled) with sampling-weighted national and state estimates, and covariate-adjusted Poisson regressions in Table 2. The main text prints one sample-characteristics table (Table 1) with unweighted counts and percentages by sex, and one regression table (Table 2). The supplement (Tables A to AF, Figures A to C) and the figures are not in the cache. The media manifest lists them, but they were not retrieved for this audit.

Table 1 was the substantive source. Its body is in the JATS XML as text, so I parsed each row and checked it with the `contingency` kernel. Table 2 gives relative risks with confidence intervals and P values. All 88 intervals were run through the log-scale midpoint check, and the P values were checked by hand, as described below.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 counts and percentages, the "17.8% (unweighted)" total prevalence stated in the Results, the 2.3% missing-outcome share, the 49.4% under-30 share, the cascade proportions in the Abstract, and the Table 2 relative risks and P values. The Results state "Sample characteristics are not weighted using sampling weights" and "None of the 731,864 included participants had missing values for any of the characteristics shown in Table 1, except for BMI (1,037 [0.1%] missing values)." These two sentences are the falsification anchors for the contingency checks, verified with `desk quote`. The Table 1 row quoted for the failing check reads "Hypertension, n (%) 131,391 (17.8) 109,051 (17.2) 19,210 (19.6)" (verified verbatim).

## Deterministic Forensic Verification

I sealed 11 checks: 10 `contingency` checks, of which nine pass and one fails, and one failing `table_ratio_and_subgroup` check on Table 2. The contingency checks cover the four partitions in Table 1 (age group, education, household wealth quintile, BMI with its missing row), five single rows (hypertension, currently married, urban residence, current smoker, and uses smokeless tobacco), and the missing-outcome share in the Results. Each partition check reconciles the female and male counts to the printed column totals (633,608 and 98,256), reconciles each row's female plus male counts to its printed total, and reproduces each printed percentage to one decimal. The partitions sum exactly to 731,864 in total, to 633,608 among women, and to 98,256 among men, and every printed percentage in those four blocks reproduces. The married, urban, smoker and smokeless-tobacco rows reproduce their printed percentages. The tobacco rows are not a partition, so only their percentages were tested. The missing-outcome share reproduces: 17,255 divided by 749,119 is 2.30%.

The failing contingency check is the hypertension row. The printed total of 131,391 (17.8%) does not reconcile with the printed sex columns. Female and male counts are 109,051 and 19,210, which sum to 128,261, a difference of 3,130. The female percentage (17.2%) and the male percentage (19.6%) both reproduce. The total percentage does not: 131,391 divided by 731,864 is 17.95%, which rounds to 18.0 at one decimal, not 17.8. The printed total is not reproduced by any printed denominator. A total of 17.8% with rounding to one decimal requires a denominator between about 736,088 and 740,234; neither 731,864 nor 749,119 (the analysed sample plus the excluded participants) falls in that range, and 749,119 gives 17.5%. The sex-column sum gives 17.5% against 731,864. The discrepancy is therefore inside the Hypertension row itself, and no single printed value explains both the count and the percentage. The row is sealed as a finding.

The Results paragraph repeats the total as "17.8% (unweighted)", so the same value appears in the text and in the table. The Abstract's prevalence of 18.1% (95% CI 17.8% to 18.4%) is weighted, is not derived from this row, and is not the same quantity.

Rows not sealed. The Results state that "49.4% were younger than 30 years". The three printed under-30 age groups sum to 362,249, which is 49.498% of 731,864, printed as 49.4%. The printed value equals the sum of the three rounded percentages (18.0 + 15.9 + 15.5), and the difference from the exact value (0.098) is larger than a single half-unit (0.05). The exact value rounds to 49.5, so the printed 49.4% does not reproduce from the counts. The count is the sum of three printed cells and a source binding accepts only two, so the gate cannot bind it and it is not sealed. Both values are reported here.

The Discussion states that the conditional proportion treated among those aware is "29%". The printed 13.3% (treated) and 44.7% (aware) imply 29.6% to 29.9%. The paper attributes the 29% to the flowchart in its Fig A (supplement), which is not cached, and the main text does not state the denominator basis, so the value cannot be tested from the main text.

Table 2 relative risks. All 88 printed relative risks with intervals were run through the log-scale midpoint check; 87 pass and one fails. The failing cell is BMI 23.0 to 24.9 kg/m2, treated, urban: RR 1.01 (95% CI 0.98 to 1.21), P = 0.767. The midpoint of its limits on the log scale is 1.089, and it stays between 1.084 and 1.094 over the rounding ranges of the limits, so it does not meet the printed 1.01. The Methods state a Poisson regression with a robust error structure, and the table notes state cluster-adjusted standard errors; no asymmetric interval method is described. The cell is sealed as a finding. With RR 1.01, the printed P of 0.767 fits an interval of about 0.95 to 1.08, so the P value agrees with the estimate and not with the printed interval. For the 54 cells with a numeric P value I also tested by hand whether P is reachable within rounding: 53 are, and the exception is the same cell. A further 34 P cells are printed as inequalities (for example "<0.001") and were not kernel-checked.

The Abstract's cascade proportions (76.1%, 44.7%, 13.3%, 7.9%) are sampling-weighted, and no weighted counts are printed, so they could not be recomputed. The midpoints of their printed confidence intervals agree with the point estimates within rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values are the counts and percentages in Table 1 and the figures quoted above. Derived values are the recomputed row sums, the sum of the three under-30 groups, the exact percentages, and the rounding bounds. No value was read from a figure image.

For the hypertension total, the value that would reproduce the printed 17.8% is a denominator between roughly 736,088 and 740,234, and no printed denominator falls there. The value that would reproduce the printed count when the sex columns are held fixed is 128,261, which gives 17.5%. The two printed values cannot both be reproduced by any single change, so the row is internally inconsistent in two places. Rounding does not close the gap: 17.95% lies outside the 17.75% to 17.85% window that the printed 17.8 requires.

## Falsification Checks & Alternative Explanations

For the failing row I considered the benign alternatives the paper does not rule out. Missing data cannot explain the mismatch: the paper states that no included participant had missing values for any Table 1 characteristic except BMI, and the hypertension row is not a BMI row. The weighted figures cannot explain it either, because the table states that its values are unweighted. The 749,119 denominator, which includes participants excluded for missing outcomes, gives 17.5%, not 17.8%. Summing female and male gives 128,261, which also does not reproduce 17.8%. Rounding half-up or half-even cannot move 17.95% to 17.8%. A single transposed or changed digit does not turn 131,391 into 128,261, and a single change to the total does not reproduce the printed percentage, so this is not a one-digit slip that closes both values.

For the Table 2 cell, an asymmetric interval method (such as a bootstrap or profile likelihood) could give an off-centre interval, but the paper states robust, cluster-adjusted standard errors and the other 87 intervals are centred on their estimates. Rounding cannot close a gap between 1.01 and 1.089. A misprinted limit is possible, and the paper does not show which value is off.

The other nine contingency checks reproduced without any alternative needed. The partition sums reconcile exactly, so no subgroup denominator is missing from any of them.

The Discussion and Results rely on the cascade proportions, and those are weighted. This report does not check any weighted value against counts, because none are printed. No claim about how the authors built the table is made here.

## Limitations & Scope of Verdict

The verdict covers the 10 contingency checks on Table 1 and the Results sentences that restate Table 1 values. It also covers the log-scale midpoint check on the Table 2 intervals, of which the one failing cell is sealed. It does not cover the weighted cascade estimates, the state-level results, Table 2 inequality P values, the supplement, or Figures 1 to 4. The 49.4% under-30 share and the 29% conditional proportion are reported as unsealed. Queries to the PubPeer and Crossref public interfaces on 2026-12-25 returned no comment, correction or retraction for this DOI. The findings concern printed counts and percentages only; they say nothing about how the survey was carried out or how the table was compiled.
