# Audit Report: Altered peripheral immune profiles in treatment-resistant depression: response to ketamine and prediction of treatment outcome.

- Work ID: `clin-pmc5416674`
- Track: `clinical-trials`
- DOI: `10.1038/tp.2017.31`
- PMCID: `PMC5416674`
- Journal: Translational psychiatry

## Target Work & Canonical Source Anchors

- `pmc_pmc5416674` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5416674&retmode=xml` (SHA-256: `1da8c5e56a3ff5e07d259062c160a73d6ea4d8f3ee4b3c6c415c5b847c72003d`)
- `ctgov_nct00548964` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00548964` (SHA-256: `eaa9984acc46017555fa131a7095916ff224f1708adeb61a04ae151fcd170029`)
- `ctgov_nct00768430` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00768430` (SHA-256: `daad3a8aeeaaf6e18877b588544e193894aa98f58cc38e3a64335a46ed69de77`)
- `ctgov_nct01880593` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01880593` (SHA-256: `968e2ec8d2c5bd27a8736b378d55090c72b40d6b889266d1bc92decf0d810b60`)

This bundle covers a 2017 translational psychiatry study of 26 healthy controls (HC) and 33 medication-free patients with treatment-resistant depression (TRD). Table 1 gives demographics, Table 2 gives raw cytokine, chemokine and growth factor values (pg/ml, mean and s.e.m.) for 41 analytes, and Figures 1 to 3 show the inflammatory cytokines, exploratory analytes and the FGF-2 analysis. The ClinicalTrials.gov records listed above were cached but were not compared with the paper in this bundle. Supplementary Tables S1 and S2 and Supplementary Figures S1 and S2 were not retrieved, so covariate-adjusted values are not tested here.

## Audited Claims & Verbatim Quotes

The audited claims are the demographic percentages and tests in Table 1, the summary values and P values in Table 2, and the numbers in the Results text that can be compared with those tables. Each sealed check carries its own verbatim quotation from the cached JATS source, and the quotations for the exclusion sentence and the table footnote are listed under the falsification checks.

The Table 1 ethnicity block prints "Hispanic 4 (14%) 2 (6%) Non-Hispanic 22 (85%) 31 (94%)" under the header HC and TRD, and the participant row prints "Paricipants, n (%) 26 (44%) 33 (56%)". The Table 1 race block prints "Caucasian 12 (46%) 25 (76%) African-American 8 (31%) 4 (12%) Other 6 (23%) 4 (12%)" with a race P value of 0.062. The gender row prints "Gender (M/F) 14/14 21/14 0.303". The Methods state that four samples (two HCs and two TRD) "had aberrant values on every analyte and were thus excluded from further analyses," and the Table 1 footnote states that categorical variables were analysed with a chi-square test.

## Deterministic Forensic Verification

Every percentage and count that sits in a row with a printed column total was tested with the contingency kernel, and the printed race and sex P values were tested against the same 2x2 and 2x3 tables. The kernel tries the Pearson, Yates and Fisher forms. Table 2 mean differences were recomputed from the printed means, with each difference checked against the rounding bounds of the two printed means.

Rows run and outcomes. Ethnicity block: 4 percentage cells run, 3 reproduce, 1 sealed (HC Hispanic, printed 14%, recomputed 15.4% on 26). Race block: 6 percentage cells run and all 6 reproduce on the printed column totals, and the race P value of 0.062 reproduces under Pearson (0.0624). Sex row: 1 P value run and sealed, because the printed 0.303 does not match the Pearson value (0.427), the Yates value (0.590), the Fisher value (0.456) or the likelihood-ratio value (0.427) from the printed counts. Table 1 depression-history block: 10 TRD percentages run; all 10 reproduce on a denominator of 35, and 9 of 10 fail on the printed analysed TRD n of 33. Table 2: 41 mean differences run and all 41 fall inside their rounding bounds. Age P value: 1 run, inside its rounding range. Body mass index P value: 1 run, outside its range and not sealed (see below). Text values: 5 items run (the likelihood ratio, the log10 cutoff, the two paired t-test P values, the FGF-2 correlation P and the Bonferroni-corrected IL-6 P). Three items are consistent (the likelihood ratio, the log10 cutoff and the paired t-test P values), and two cannot be tested (the correlation P and the Bonferroni-corrected P).

The ethnicity P value of 0.390 was also run: Fisher exact gives 0.390, while Pearson gives 0.239 and Yates 0.458. The footnote names only a chi-square analysis, so the printed value implies an unstated Fisher test for that row.

Sealed checks: three. Two failed (the healthy-control Hispanic percentage and the sex P value) and one reproduced (the race block). The sealed failures are small and do not change any significance decision in the text.

Not sealed, with reasons. The body mass index P value of 0.189 is printed for a t-test of 27.2±5.3 against 28.2±6.2 with 26 and 33 participants. Recomputing that t-test from the printed means, SDs and group sizes gives P values between 0.46 and 0.56 (pooled and Welch forms). This is a mismatch, but the paper prints no t statistic and no kernel binds a t value computed from summary values, so it is reported here and not sealed. The ten TRD depression-history percentages fit a denominator of 35, which is the analysed 33 plus the two excluded TRD samples, and do not fit 33. The paper does not state which denominator this block uses, so no finding is sealed for it. The gender row sums to 28 in HC and 35 in TRD, exceeding the analysed 26 and 33 by 2 each, for the same reason. The 24-hour response rate of 60% has the same pattern: no whole count of 33 gives it, and 21 of 35 does. The Discussion gives this study's IL-6 as 0.83 pg/ml (HC) and 2.42 pg/ml (TRD), while Table 2 prints means of 5.30 and 6.99 pg/ml; the Discussion does not name its statistic (a median or a back-transformed log mean is possible), so the two places are not a matched comparison. The FGF-2 correlation (r=-0.565, P=0.0009) prints no N; a two-tailed P of 0.0009 corresponds to N of about 31, which is a derived value and not a printed N. The Bonferroni-corrected IL-6 P (0.01 from raw 0.004) needs the number of comparisons, which is not printed.

The Table 2 P values are derived from regression on log-transformed values, and those log values are not printed. The IL-6 primary result therefore cannot be tested by any kernel in this bundle.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the healthy-control Hispanic cell, the printed count of 4 over the printed column total of 26 gives 15.38%, which rounds to 15 at 0 decimals. The printed 14% would require a denominator between 27.6 and 29.6, for example 28. The stated exclusion of two HC samples gives exactly 28, so the benign alternative was run. On 28, the same column's Caucasian cell gives 42.9% (printed 46%) and the Non-Hispanic cell gives 78.6% (printed 85%). Because those cells do not reproduce on 28, the denominator of 26 is the one the column's printed percentages share, and the 14% cell is a single-cell discrepancy of about one percentage point.

For the sex P value, the printed 14/14 and 21/14 counts give a Pearson P of 0.427. Reducing the female counts to 12 in each group, which matches the analysed totals of 26 and 33, gives 0.447. No integer split of the 26 and 33 totals or of the 28 and 35 totals gives 0.303 to three decimals under the Pearson test, so the printed P is not explained by the exclusions.

Rounding bounds. The likelihood ratio in the FGF-2 analysis is sensitivity divided by one minus specificity. With sensitivity 79% (0.785 to 0.795) and specificity 92% (0.915 to 0.925), the ratio lies between 9.24 and 10.6, which includes the printed 9.47. The cutoff of 34 pg/ml, taken as any integer rounding from 33.5 to 34.5, has log10 between 1.525 and 1.538, which includes the printed 1.536. The Table 2 mean differences match their printed means within the half-unit bounds of the two decimal means. The age P value of 0.082 matches the pooled t-test over the rounding bounds of the means and SDs, which give 0.078 to 0.090.

The sealed failures are small. Each is a single printed value, and neither changes a result reported in the text, because the demographic rows are not used in the cytokine comparisons.

## Falsification Checks & Alternative Explanations

For each sealed check, the falsification fields record the methods quotation and the footnote or exclusion quotation. The exclusion sentence states that four samples were excluded from further analyses. That sentence is the only source in the paper for a denominator other than the printed 26 and 33, and the checks above test it directly. A two-sample exclusion could explain the gender row sums (28 and 35), but not the HC race and ethnicity cells, which reproduce on 26.

The table footnote states that categorical variables were analysed with a chi-square test and continuous variables with a t-test. The kernel applied the Pearson, Yates and Fisher forms to the race and sex tables, and the race P value reproduces under the Pearson form. The sex P value matched none of the forms.

Alternative explanations for the two sealed failures were checked. For the HC Hispanic cell, a denominator of 28 was tested, and it fails other cells in the same column. For the sex P value, the Yates, Fisher and likelihood-ratio forms were tested, and none matches. The body mass index P value was not sealed because it has no printed test statistic; the pattern suggests a different test or adjustment, but the paper does not state one beyond the t-test footnote, so that comparison is left open. The paper's adjusted values in Supplementary Table S2 were not retrieved and might explain a covariate-adjusted P value, which would not be tested here.

The primary IL-6 claim rests on P values from regression on log-transformed data. Those log values are not printed, so the primary result is reported as untested.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED because one printed percentage and one printed P value fail a deterministic kernel check. Both failures are small, and neither changes the significance decision of any result reported in the text. The verdict does not address the cytokine comparisons in Table 2 or the FGF-2 analysis, because their P values depend on log-transformed data that are not printed, and the Table 2 mean differences only test arithmetic, not inference.

Supplementary Tables S1 and S2 (quality control and covariate-adjusted values) and Supplementary Figures S1 and S2 were not retrieved. The figures were not read, so values read only from figures are not used. The ClinicalTrials.gov records were cached but not compared with the paper. The verdict is limited to the printed tables, the printed text and the cached JATS source.
