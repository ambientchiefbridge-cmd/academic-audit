# Audit Report: Seasonal plasticity of cognition and related biological measures in adults with and without Alzheimer disease: Analysis of multiple cohorts.

- Work ID: `nutr-pmc6122787`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1002647`
- PMCID: `PMC6122787`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc6122787` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6122787&retmode=xml` (SHA-256: `6fd2cb08a7d6ffffab79060ddfa572356921be511db78a2dfb521b99f3ee3129`)
- `ctgov_nct01800214` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01800214` (SHA-256: `084f846d2a4e8f798ffa43ba3299606bca72aa37b407126ceacae52fd858ed25`)

The paper analyzes cross-sectional cognitive data from five cohorts of older adults: three community cohorts (ROS, MAP and MARS) and two clinic-based series (CNC and SDS). The primary analysis includes 2,761 participants without cognitive impairment at baseline. The Methods text states that 3,924 participants completed the baseline cognitive battery and that 2,761 of them were without cognitive impairment. Table 1 is the only table in the JATS source. It reports counts and percentages for each cohort, with a combined baseline column that equals the ROS/MAP and MARS baseline columns added together. The source also contains five figures. This audit uses only the JATS full text and the cached ClinicalTrials.gov record. No figure image was read, and no value in this report was read off a figure.

## Audited Claims & Verbatim Quotes

The Methods text states the primary-analysis denominator: "Cognitive, demographic, and clinical data from these 2,761 participants were included in our primary analyses." Table 1 prints the same value in its combined baseline column, with counts 2,234 (ROS/MAP) and 527 (MARS). The table row for sex reads "Female sex 1,663 (74.4%) 418 (79.3%) 2,081 (75.4%)". The audit checked whether these printed counts sum to the printed totals and whether the printed percentages reproduce from those counts and denominators.

The Results text gives a different share for the ROS and MAP cohorts than Table 1 does. The Methods text says: "Both the ROS and MAP cohorts consist primarily of individuals of self-reported European descent (93%)." Table 1 prints "European descent 2,103 (94.1%)" for the ROS/MAP baseline column, where 2,103 of 2,234 is 94.1%. This difference is recorded under discrepancies below and is left open as an unresolved item.

## Deterministic Forensic Verification

Rows run and sealed: five partition (count-sum) checks were run on the combined baseline split (n, female sex, European descent, MCI and clinical dementia). Two were sealed as substantive checks, chk-1 for the sample size n and chk-2 for female sex. The other three (European descent, MCI and clinical dementia) were run as sibling variables and reconciled exactly, so they are not sealed separately. Every sibling partition passed, so no sibling failure needed listing.

- chk-1 (`supplement_conservation`, `denominator_conservation`): main_text_n = 2,761 (printed). Subgroups 2,234 (ROS/MAP, printed) and 527 (MARS, printed). Sum of subgroups = 2,761. Result: reproduces.
- chk-2 (`supplement_conservation`, `denominator_conservation`): main_text_n = 2,081 (printed). Subgroups 1,663 (ROS/MAP, printed) and 418 (MARS, printed). Sum of subgroups = 2,081. Result: reproduces.
- Percentage reproduction, which is not a separately sealed check: all 24 non-zero printed percentages in the female sex, European descent, MCI, clinical dementia and pathological AD rows were recomputed as count divided by denominator and rounded to one decimal place. All 24 reproduced. For example, 2,081 / 2,761 = 75.37% (printed 75.4%) and 2,103 / 2,234 = 94.14% (printed 94.1%). The eight printed zero cells (0 of n, or 0.0%) also reproduce. The denominators used are printed n values from the same table: 2,234, 527, 2,761, 1,410, 507, 271 and 321. Derived values are the exact percentages computed in Python.
- Conservation sibling results, all derived from printed values: European descent 2,103 + 0 = 2,103 (pass); MCI 0 + 0 = 0 (pass, trivially); clinical dementia 0 + 0 = 0 (pass, trivially).
- Neither chk-1 nor chk-2 is a single printed statistic counted twice. chk-1 reconciles the combined n, and chk-2 reconciles the female count. The percentages used in the reproduction check were not entered a second time as separate checks.

The primary Results statistics are not recomputed in this audit. The Results report seasonal amplitudes, confidence intervals and p-values for several models, but the source does not print test statistics, degrees of freedom or standard errors for them, and the statistical methods are in the supplement (S1 Methods), which is not in the cached source. Those values are listed below as open items, and no regression_consistency or nhst check was sealed on them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Rounding bounds for the two sealed sums are derived from the printed denominators. A printed one-decimal percentage of 75.4% with denominator 2,761 is reproduced by counts 2,081, 2,082 and 2,083 (the interval 2,080.4 to 2,083.2 covers these three counts). The printed sum 1,663 + 418 = 2,081 selects count 2,081 for the female total, so the female check is exact and does not depend on the rounding bound. For European descent with denominator 2,761 and printed 76.2%, the counts 2,103, 2,104 and 2,105 reproduce the percentage. The printed 2,103 is one of these three, so the printed count and percentage agree.

The kernel tolerance is half a unit in the last printed place, which is 0.05 percentage points for one decimal. A row flags only when the derived and printed values differ by more than 2 times that half-unit, which is 0.1 percentage points. Under that tolerance, the text figure of 93% differs from the table's 94.1% by 1.1 percentage points and would flag if the text's denominator were the 2,234 ROS/MAP subset. The text does not print its denominator, so no counterfactual count is asserted for it.

For the CNC MCI cell, 56 of 321 is 17.4455%, which rounds to the printed 17.4. The count 56 is the only integer in the range that gives 17.4 at denominator 321. Counts 55 and 57 give 17.13% and 17.76%, which round to different values. The printed cell therefore pins its count exactly.

## Falsification Checks & Alternative Explanations

- Whole-row duplication: none of the Table 1 rows repeat a row of values. The MCI and clinical dementia rows are different sequences, and no tuple of values is cloned across rows.
- Alternative denominator for the sealed sums: the sums are reconciled on the printed denominators 2,761 and 2,081, which are the figures the paper itself uses in the Methods text. No alternative denominator is needed to make them reproduce.
- Exclusions: the Methods text discloses that 1,163 participants (3,924 minus 2,761) completed the battery but were not free of cognitive impairment. The sealed denominator is the printed post-exclusion n, so no undisclosed exclusion is implied. declared_missing_or_excluded is set to 0 because no missingness within the 2,761 is printed.
- Open discrepancies (listed in this section; none is entered in checks):
  (a) Text "European descent (93%)" (Methods) versus Table 1 94.1% for ROS/MAP baseline. Difference 1.1 points, beyond the 0.1-point tolerance. The text does not print the denominator, so this cannot be resolved from the source and is left open.
  (b) Unadjusted season effect "0.20 SD (95% CI 0.09 to 0.32, p = 0.004)". A Wald approximation from the printed interval gives standard error 0.059, z = 3.41 and two-sided p about 0.0007, which differs from the printed 0.004. The test that produced p = 0.004 is not named for this contrast, and both values are below 0.05, so the significance decision is unchanged. Left open.
  (c) Adjusted season effect "0.13 SD higher (95% CI 0.04 to 0.24, p = 0.039)". The printed midpoint of the interval is 0.14. The estimate 0.13 can round from [0.125, 0.135), and the midpoint can round from [0.135, 0.145), so the two intervals touch only at the half-unit edge. Left open because the offset does not clearly exceed the rounding tolerance.
  (d) Pooled amplitude "0.14 SD [95% CI 0.07 to 0.23], p = 0.007". The printed midpoint is 0.15 against an estimate of 0.14, again only at the half-unit edge. The interval is asymmetric, which is expected for an amplitude (a non-negative quantity), so no asymmetry finding is made.
  (e) MARS amplitude "0.21 SD (95% CI 0.06 to 0.47, p = 0.109)". The printed interval excludes zero but the printed p is above 0.05. The Methods name an F-test for rhythmicity, but no test statistic or degrees of freedom are printed for this cohort, and the method behind the interval is not named. This decision-level inconsistency cannot be recomputed from the source and is left open. It is listed here so the reader can check it against S1 Methods.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the arithmetic of Table 1 only: two substantive count-sum checks on the combined baseline, with the printed percentages reproduced. It does not cover the seasonal regression estimates, the confidence intervals, the p-values, the gene-module analyses, the Spearman correlations, or the logistic-regression results, none of which were recomputed. The S1 Methods file, which describes the models, and the S1 and S2 supplementary figures and tables are not in the cached source. The five figures were not read. Two Results discrepancies, (b) and (e) above, could not be resolved from the printed values and are left as open items for a reader with the supplement. The verdict is limited to what was recomputed and makes no statement about the paper's conclusions.
