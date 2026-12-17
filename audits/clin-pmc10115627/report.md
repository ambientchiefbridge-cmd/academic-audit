# Audit Report: Blinded, randomized trial of sonographer versus AI cardiac function assessment.

- Work ID: `clin-pmc10115627`
- Track: `clinical-trials`
- DOI: `10.1038/s41586-023-05947-3`
- PMCID: `PMC10115627`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc10115627` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10115627&retmode=xml` (SHA-256: `ccb8e46bf92ddbb5a138ba062a7b1d98d251fec67e862b8f777df88b5336e8a2`)
- `ctgov_nct05140642` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05140642` (SHA-256: `bf91d83dfc5b60920c4dfb54984a433cc5d2c4150c74b30085d64814f56ced0d`)

The article reports a blinded randomized comparison of AI and sonographer assessment of cardiac function, registered as NCT05140642. The unit of analysis is the echocardiogram study. The text states 3,495 studies from 3,035 patients, split into an AI arm of 1,740 studies and a sonographer arm of 1,755 studies. Table 1 gives baseline characteristics, Table 2 the efficacy and safety outcomes, and Table 3 subgroup mean absolute differences (MAD). All printed values were taken from the JATS full text. The ClinicalTrials.gov record was retrieved, but no counts were drawn from it. Precheck listed three supplement files; they were not retrieved. No figure values were read.

## Audited Claims & Verbatim Quotes

The primary outcome row of Table 2 reads "Substantial change 292 (16.8%) 478 (27.2%) -10.5% (-13.2% to -7.7%) <0.001". The Results text gives the same counts and a difference of "-10.4%". The table value of -10.5 matches the exact counts, which give a difference of -10.46 points (derived). The key secondary outcome row reads "Substantial change 871 (50.1%) 957 (54.5%) -4.5% (-7.8% to -1.2%) 0.008". Table 1 reads "Male 1,983 (57%) 982 (56%) 1,001 (57%)" and the eight race rows sum to the printed total of 3,495. The Table 2 footnote states the tests: "Fisher’s exact test was used for categorial outcomes and double-sided Student’s t -test was used for quantitative outcomes."

## Deterministic Forensic Verification

Table 2 has seven rows. Three count-based comparisons were recomputed (primary, secondary, and any change). The two MAD rows were checked from printed means and SDs as derived Welch and pooled t tests. Table 1 has five partition blocks (sex, race, study quality, location, LVEF method), which were run for both arms. Their totals were recomputed, and the 18 total-column percentages and 14 arm-level percentages in the sex and race blocks were recomputed to the printed integer. Table 3 has six splits, each run for both arms, giving twelve weighted-mean conservation tests on raw MAD values. Table 1 age and prior EF were also run as raw-mean conservation tests. Five partition checks were sealed (chk-1 to chk-5). The two-by-two outcome tests and the weighted-mean tests are reported here, and they are not part of the sealed set.

Results of the count-based checks, with all values derived from the printed counts:

- Primary: 292/1,740 is 16.78% and 478/1,755 is 27.24%. Pearson chi-square is 55.6, and Fisher p is below 0.001. The Wald 95% interval for the AI-minus-sonographer difference is -13.18 to -7.73 points, against printed -13.2 to -7.7.
- Secondary: 871/1,740 is 50.06% and 957/1,755 is 54.53%. Pearson chi-square is 7.006 with p = 0.0081. Fisher p is 0.0083. Both round to the printed 0.008. The Wald interval is -7.78 to -1.16, against printed -7.8 to -1.2.
- Any change: 1,100/1,740 and 1,218/1,755 give chi-square 14.96 and p = 0.00011, against printed below 0.001. The Wald interval is -9.31 to -3.06, against printed -9.3 to -3.1.
- MAD, primary: means 2.79 and 3.77 with SDs 5.53 and 5.22 give Welch t = -5.39 and pooled t = -5.39, both p below 0.001. MAD, secondary: means 6.29 and 7.23 with SDs 5.94 and 6.18 give Welch t = -4.59 and pooled t = -4.58, both p below 0.001.

Table 1 partitions reconcile. Sex sums to 3,495 (AI 982 + 758 = 1,740; sonographer 1,001 + 754 = 1,755). Race, study quality, location and LVEF method each sum to 3,495 with the same arm totals. Each printed integer percentage reproduces. Comorbidity rows are multi-select and were not treated as a partition. BMI is missing in 52 studies, so its denominators are not printed and it was not tested.

Table 3 weighted-mean conservation. Each subgroup mean was bounded by half a unit in its last printed decimal (plus or minus 0.005). The arm-level weighted means were then intersected with the printed overall means (AI 2.79, sonographer 3.77). Every split is feasible:

- LVEF method: AI 2.7912 to 2.8012; sonographer 3.7568 to 3.7668 (narrow overlap with printed 3.77).
- Race: AI 2.7885 to 2.7985; sonographer 3.7614 to 3.7714.
- Sex: AI 2.7886 to 2.7986; sonographer 3.7595 to 3.7695.
- Image quality: AI 2.7883 to 2.7983; sonographer 3.7591 to 3.7691.
- Location: AI 2.7884 to 2.7984; sonographer 3.7626 to 3.7726.
- Cardiologist group prediction: AI 2.7935 to 2.8035; sonographer 3.7606 to 3.7706.

Table 1 age (66.3 overall; 66.1 AI, 66.6 sonographer) is feasible at 66.301 to 66.401. Prior EF (58.1 overall; 58.1 AI, 58.0 sonographer) is feasible at 58.000 to 58.100.

Sealed checks. chk-1 to chk-5 are count-sum reconciliations of Table 1: sex, race, study quality, location and LVEF method. Each block sums to the printed total of 3,495, and its printed percentages reproduce. The primary and secondary two-by-two tests are not sealed. The validator requires every cell to bind to a printed token, but the cells 1,448, 1,277, 869 and 798 are derived, and the printed totals (1,740 and 1,755) carry thousands separators that the derivation step cannot parse. The recomputed values above are reported as values, not as sealed checks.

Discrepancies seen but not counted:

1. The Results text gives the primary difference as -10.4%, while Table 2 gives -10.5%. The exact value is -10.46. The gap is 0.1 point, inside the 0.2-point tolerance, so it is not counted.
2. Table 3 prints n = 152 (AI) and 145 (sonographer) for race "Other". Table 1 prints 120 and 117 for "Other". The Table 3 values equal Table 1 "Other" plus Unknown, Pacific Islander and American Indian (120 + 20 + 8 + 4 = 152; 117 + 18 + 6 + 4 = 145). The paper does not state this grouping. With it, the mismatch disappears, so it is not counted.
3. The Table 3 "Incorrect prediction" row prints a difference of -0.44 with interval "(11.12 to 0.22)". As printed, the interval does not contain -0.44. The lower bound appears to have lost its minus sign. With -1.12 the interval contains the point estimate and matches the printed midpoint. This row is recorded here and is not sealed in the checks.
4. The Results text gives the secondary MAD difference as -0.96, while Table 2 gives -0.94. The printed means (6.29 and 7.23, each to two decimals) bound the difference to -0.95 to -0.93. The -0.96 in the text lies 0.01 outside that range, which is well under the 0.2-point tolerance, so it is not counted.
5. The "Correct prediction" and "Incorrect prediction" rows repeat the arm-level predicted-group rows with cross-labels (for example, the AI-arm "Correct prediction" row equals the AI predicted-group row). These are cross-references rather than duplicated tuples, so they are not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed counts determine the percentages, the 2x2 tests and the interval endpoints. Rounding leaves some slack in the counts: against denominator 1,740, 50.1% is consistent with 871 or 872, and against 1,755, 54.5% is consistent with 956 or 957. The printed counts (871 and 957) are the ones that reproduce the printed p-value and interval, and they are used throughout. The printed denominators are study counts (1,740 and 1,755). Patient-level denominators are not printed.

For the secondary comparison, Pearson and Fisher tests give p = 0.0081 and 0.0083. A Yates-corrected chi-square gives 0.0090, which would round to 0.009. The Methods footnote names Fisher's test for categorical outcomes, and Fisher reproduces the printed 0.008, so the printed value is consistent with the stated method. For the primary comparison, every test gives p below 0.001, so the printed significance statement holds under any of them. The printed secondary p-value reproduces only as a two-sided value: the two-sided Fisher p is 0.0083, and the one-sided value would be about 0.004. The statistical analysis section states that non-inferiority p-values are one-sided and superiority p-values are two-sided, so the secondary comparison is treated as two-sided here.

## Falsification Checks & Alternative Explanations

Test choice. The Table 2 footnote specifies Fisher's exact test for categorical outcomes and Student's t for quantitative outcomes. Pearson chi-square reproduces the printed p-values, and Fisher reproduces them as well. The Yates-corrected version is not the stated method and is noted only for completeness.

Clustering. The study units are nested within 3,035 patients, so some patients contribute more than one study. The Methods state that studies were sampled "without regard to patient identity, so that multiple studies from the same patient would be randomized and assessed independently." The printed p-values reproduce under the independent-studies assumption, and no patient-level adjustment is described. Within-patient correlation cannot be tested without patient-level data, so a clustered analysis could give different p-values; this alternative is not ruled out.

MAD tests. The footnote specifies a double-sided Student's t test. Pooled and Welch versions give the same conclusion (t of about -5.4 and -4.6), so the test variant does not change the finding that the difference is below 0.001.

Race grouping. The Table 3 "Other" counts reconcile only if Unknown, Pacific Islander and American Indian are merged into "Other". The paper does not state this. The reconciliation is exact for both arms, so the alternative is consistent with the printed values.

Subgroup rows. The cardiologist-prediction rows cross-reference each other, and the independent tests above cannot separate the correct and incorrect predictions. These rows were checked for arithmetic only.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the five sealed Table 1 partition checks. It means those printed totals and percentages reproduce from the JATS text. The primary and secondary outcome tests were recomputed and reproduce, but they are not part of the sealed set. It does not assess the randomization, blinding, pre-specification, non-inferiority margin, clinical interpretation, or whether the design supports the conclusions.

The audit did not read the three supplement files listed by precheck, did not analyse the GitHub data repositories listed in the source record, and did not read any figure. Individual-level data were not available, so patient clustering could not be tested. Tests: the printed secondary p-value reproduces as two-sided, and the non-inferiority p-values reported in the text are one-sided; the primary p-values are below 0.001 under either. Values are labelled as printed (taken from the table or text), derived (recomputed from printed counts or means), or read off a figure (none used). Bounds were computed from the rounding half-unit and were not asserted.
