# Audit Report: Effects of an Immersive Virtual Reality-Based Exercise Intervention on Psychological and Physiological Outcomes in College Students: Randomized Controlled Trial.

- Work ID: `clin-pmc12750068`
- Track: `clinical-trials`
- DOI: `10.2196/75777`
- PMCID: `PMC12750068`
- Journal: JMIR serious games

## Target Work & Canonical Source Anchors

- `pmc_pmc12750068` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12750068&retmode=xml` (SHA-256: `c79c01b137b0fb4ec43b7ba741b4ca0b12e58404c1687b629656722b6649d2a4`)
- `ctgov_nct06902727` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06902727` (SHA-256: `f764b198fc605a10b2dda43d8afddc67de3cd7397fb39defdea12d5c89336b3b`)

The target is a two-arm randomized controlled trial of a four-week immersive virtual-reality cycling program in college students, registered as NCT06902727. The Results report 46 students contacted, 40 screened, 38 randomized and 36 analysed: 17 in the intervention arm and 19 in the control arm. The analysis uses 2-way repeated measures ANOVA with F(1,34) statistics, which matches 36 participants measured at two time points.

Precheck reported no retraction, correction or public scrutiny for this work. It did flag a retrospective registration: the registry start date is 2020-09-28 and the first submission date is 2025-03-03, about 1,617 days later. This is recorded as context and was not tested as a registry-diff check.

## Audited Claims & Verbatim Quotes

Three groups of printed statements were tested. The first is the set of F statistics and p-values in the Psychological Outcomes and Physiological Outcomes paragraphs, each stated with F(1,34). The second is the race or ethnicity count block of Table 1. The third is the control-arm baseline values that appear in both Table 1 and Table 4. Each check carries the verbatim locator returned by `desk.py quote`. Example locator text: "amotivation ( F 1,34 =6.10; P =.02; η²=0.15)". For the baseline comparison, Table 1 prints the control BMI as "25.37 (3.69)" and Table 4 prints it as "25.52 (3.71)".

## Deterministic Forensic Verification

Rows run: 23 (18 F-test p recomputations, 2 contingency tables, 3 matched baseline comparisons). All 23 are sealed. Seventeen reproduce: 16 `nhst` rows and the race or ethnicity table. Six are findings: three matched baseline comparisons (`CLAIM_CONSISTENCY_MISMATCH`), two F-test p-values (`MINOR_NHST_DRIFT`) and the sex split p-value (`CONTINGENCY_MARGIN_IMPOSSIBILITY`, raised by the p-value and not by the counts). Headline impact is recorded as "unclear" because of the baseline comparisons.

F-test p-values were recomputed from F(1,34) with the exact F distribution. Examples: intrinsic regulation time effect F=18.11 gives p=0.00015 (printed P<.001); vigor time effect F=50.79 gives p<0.00001 (printed P<.001); tension time×group interaction F=10.44 gives p=0.0027 (printed P=.003); body fat time effect F=3.07 gives p=0.089 (printed P=.09). These 16 rows reproduce at the printed precision. Two rows do not. The intrinsic regulation time×group interaction F=11.21 gives p=0.0020 against the printed P=.02, and the depression time×group interaction F=5.53 gives p=0.0246, which rounds to .02, against the printed P=.03. The partial η² values were also recomputed as F/(F+34). They reproduce the printed values for every row except tension (0.2349, printed 0.24), and they re-express the same F statistics, so they were not sealed separately. No kernel check tests a printed partial η².

The race or ethnicity counts in Table 1 sum to 17 (intervention) and 19 (control). The printed percentages reproduce as whole numbers: 59, 35 and 6 percent for the intervention arm, and 53, 26 and 21 percent for the control arm. The Pearson chi-square on the 2 by 3 table is 1.785 with 2 degrees of freedom, p=0.410, which rounds to the printed .41. The sex split reconciles by count (8+9=17; 7+12=19) and its percentages reproduce. Both categorical splits of Table 1 pass the count check. The sex split p-value does not reproduce: the uncorrected Pearson p is 0.5348, which rounds to .53 against the printed .54, the Yates-corrected p is 0.78, and Fisher's exact p is 0.74.

The control-arm baseline values differ between Table 1 and Table 4. For BMI the values are 25.37 and 25.52, a difference of 0.15. For body fat percentage they are 27.65 and 27.28, a difference of 0.37. For cardiovascular fitness they are 115.95 and 115.19 bpm, a difference of 0.76. Each value is printed to two decimals, so the combined half-unit tolerance is 0.01. All three differences exceed it. The intervention-arm baselines are identical in the two tables.

Other observations, with the reason each is not sealed:

1. Identified regulation. The main-effect and interaction sentences both print F(1,34)=6.55, P=.02, η²=0.16. The tuple reproduces, and it is sealed once.
2. Table 1 t-tests. The t statistics are not printed, and the paper does not say whether Student's or Welch's test was used, so no kernel check applies. From the printed means, SDs and group sizes, the anger p is 0.286 (Student) or 0.272 (Welch) against printed .30, the vigor p is 0.288 or 0.279 against printed .30, and the fatigue p is 0.745 or 0.738 against printed .74.
3. Tables 2 to 4 print a P-value column without labelling the effect. For amotivation the Table 2 column shows .05 while the text reports P=.02 for the time effect, so the column could not be assigned.
4. The control-arm anger baseline is 1.60 in Table 1 and 1.59 in Table 3. The difference of 0.01 is inside the combined rounding tolerance.

Near-threshold rows: the sex split p-value and the depression interaction each miss their rounding bound by less than 0.001.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Reconciling Table 4 with Table 1 would require the Table 4 control means to shift by 0.15 (BMI), 0.37 (body fat percentage) and 0.76 (cardiovascular fitness), against a combined rounding tolerance of 0.01.

The Methods state that outliers were excluded by a robust regression procedure but do not print how many were removed, and Table 4 prints no sample size. I tested whether an exclusion could connect the two tables. Removing one participant from a group of 19, in either direction, cannot turn one printed mean and SD into the other for any of the three outcomes within rounding. Removing two could. However, the paper prints the ANOVA results for these outcomes as F(1,34) (BMI time effect 1.48, body fat 3.07, cardiovascular fitness 20.65), and 34 denominator degrees of freedom require all 36 participants, 17 and 19. The printed degrees of freedom therefore do not support a smaller control group in the Table 4 analysis, and Table 1 prints n=19. The printed values do not show which table is correct.

For the p-values, a printed .002 would reproduce the intrinsic regulation interaction, .02 would reproduce the depression interaction, and .53 would reproduce the sex split. All three results stay on the same side of 0.05.

## Falsification Checks & Alternative Explanations

The three matched findings were tested against the falsification fields the kernel requires. Both values in each pair are control-arm baseline means in the same unit, unadjusted, on an absolute scale. The main alternative is an undisclosed subset from outlier exclusion. The printed degrees of freedom and the printed Table 1 group size both point to 19 control participants, so the paper does not support that alternative, although a descriptive subset that differs from the ANOVA sample cannot be ruled out without the data.

The two p-value findings use the printed statistic, the printed degrees of freedom and the test the Methods name. Allowing the printed F to vary by its rounding half-unit gives p from 0.00199 to 0.00200 for intrinsic regulation and from 0.02457 to 0.02469 for depression. For the sex split, the three common versions of the test were run and none gives .54.

The other F-test rows reproduce under the 2-way repeated measures ANOVA design that the Methods quote describes. Every sealed row was tested as a two-tailed F test with df1=1 and df2=34, the degrees of freedom implied by 36 participants and two groups. Each effect has one numerator degree of freedom because time and group each have two levels, so a sphericity correction does not apply to these rows, and none is reported.

The race or ethnicity contingency reproduces under the Pearson chi-square test stated in the Methods. Fisher's exact test was not applied to this table because the paper does not say which test was used for the race row.

## Limitations & Scope of Verdict

This audit used only printed summary statistics: tables, F values with p-values, and the group counts. It does not reproduce any analysis from participant-level data, and the registry record was not diffed against the published primary outcomes. The verdict is FINDING_CONFIRMED because three baseline control-arm means differ between Table 1 and Table 4 by amounts that rounding cannot explain, and three printed p-values do not match their own statistics or counts. The cause is not determined by the printed values. Headline impact is recorded as unclear, because the baseline values feed the change comparisons that carry the paper's main conclusions. The p-value findings do not change any decision at 0.05.

The verdict does not evaluate causal interpretation, the choice of an inactive control, the registration timing, or the pandemic context, all of which the authors discuss in their limitations.
