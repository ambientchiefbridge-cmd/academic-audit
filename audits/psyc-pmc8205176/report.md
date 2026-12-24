# Audit Report: Attitudes, beliefs and behaviors of religiosity, spirituality, and cultural competence in the medical profession: A cross-sectional survey study.

- Work ID: `psyc-pmc8205176`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0252750`
- PMCID: `PMC8205176`
- Journal: PLoS ONE (metadata: PloS one), 2021

## Target Work & Canonical Source Anchors

The target is a cross-sectional online survey of medical students in the clinical years, residents, fellows and attending physicians practicing in the United States. The survey was distributed by email and social media from May to August 2019. The analysed sample is 144 participants. The participant flow printed in the Results section reads: 214 participants began the survey, 72 had incomplete responses, leaving 156 completed responses, and 12 of those 156 were removed for not meeting the inclusion criteria, leaving 144. Respondents were placed in a Christian or Non-Christian group and in a Highly Religious (HR) or Not Highly Religious (NHR) group.

The canonical source is the PMC JATS full-text XML, source id `pmc_pmc8205176`, SHA-256 `f4da520c8d3c201a487511745929f57c11d84deb9964145c04a7599179a1c051`. The printed tables used in this audit are Table 2 (participant information, N = 144) and Table 3 (demographic data and total score comparisons for the Christian versus Non-Christian and HR versus NHR splits). No supplementary appendix was read.

## Audited Claims & Verbatim Quotes

The audit tested one claim the paper implies through its tables: that the counts reported in Table 2 for the full sample equal the sums of the corresponding counts reported in Table 3 for the two split groups. The Table 3 position block reads, verbatim: "Medical Student 37 (38.95) 20 (40.82) 24 (38.71) 33 (40.24) Resident 18 (18.95) 5 (10.20) 13 (20.97) 10 (12.20) Fellow 4 (4.21) 1 (2.04) 3 (4.84) 2 (2.44) Attending Physician 36 (37.89) 23 (46.94) 22 (35.48) 37 (45.12)". The gender block of Table 3 reads, verbatim: "Woman 72 (75.79) 36 (73.47) 43 (69.35) 65 (79.27) Man 23 (24.21) 11 (22.45) 19 (30.65) 15 (18.29)". The methods state, verbatim: "Continuous variables were analyzed using Wilcoxon rank-sum test or two independent samples t-test which is two-tailed, while discrete variables were analyzed using Chi-square."

The Results text states, verbatim: "214 participants began the survey. 72 participants had incomplete responses, leaving 156 completed responses." This sentence is discussed under the falsification section below.

## Deterministic Forensic Verification

Rows run: 3 contingency rows (chk-1, chk-2, chk-3). Rows sealed: 3. Each row passed. Each row reconciles Table 2 row or column totals with the Table 3 cell counts, and checks printed percentages against their stated denominators.

- chk-1: Position counts in the Christian and Non-Christian columns of Table 3 sum to the Table 2 position totals 57, 23, 5 and 59. Column sums are 95 and 49. Eight printed percentages reproduce at two decimals.
- chk-2: Position counts in the HR and NHR columns of Table 3 sum to the same Table 2 totals 57, 23, 5 and 59. Column sums are 62 and 82. Eight printed percentages reproduce at two decimals.
- chk-3: Woman and Man counts in the Christian and Non-Christian columns sum to the Table 2 totals 108 and 34. Four printed percentages reproduce against denominators 95 and 49.

Values are printed in the paper, or derived by summation or division by the audit. Every derived value is the audit's own arithmetic. No value was read off a figure image.

Sibling variables of the same tables were checked with the same method. Location of practice and race/ethnicity are multi-select according to the Table 2 footnotes, so their columns are not partitions and were not used as conservation checks. Their margins nonetheless reconcile: location gives 85, 55, 14 and 0 in both splits, and race gives 3, 7, 43, 6, 0, 85, 3 and 3 in both splits. The gender row omits a Decline to Answer line in Table 3. The Non-Christian gender column sums to 47 of 49, and the NHR column sums to 80 of 82. Table 2 reports 2 gender declines, so the two unaccounted respondents are consistent with that total in both splits. This inference is not used as a check and no declared-missing count was set from it.

Two computed checks were not sealed because no kernel mode fits them. First, for each of the four groups, the sum of the four printed subscale means matches the printed overall mean within rounding bounds: Christian 24.92 against 24.90, Non-Christian 25.83 against 25.80, HR 24.44 against 24.45, and NHR 25.75 against 25.77. Second, the overall mean across all 144 respondents, computed from the religion split and from the religiosity split, gives overlapping intervals of roughly 25.201 to 25.211 and 25.197 to 25.207. These were computed from raw unweighted means and are reported here only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a partition check. If one Table 3 cell changed by one count, the affected column sum and the Table 2 row total would disagree by one, so the reconciliation would fail. The three sealed rows would each fail under such a change. No single-count change was needed to make any row pass.

Printed percentages in this paper are rounded to two decimals for the position rows and to two decimals for the gender rows. A count of 37 out of 95 is 38.947 percent, printed as 38.95. The rounding bound for a printed two-decimal percentage is plus or minus 0.005 points. Every percentage used in chk-1, chk-2 and chk-3 falls inside its bound.

The mean-based discrepancy described under the falsification section is a separate matter. It is not a percentage check and it is not counted here.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the Table 3 position rows could be computed on a different denominator than the Table 2 totals. The reconciliation holds on the stated denominators 95, 49, 62 and 82. Alternative explanation two: the gender row could hide a missing-data exclusion. The Non-Christian and NHR gender columns sum to 2 fewer than their group sizes, which matches the 2 declines in Table 2 only if both declining respondents fall in those groups. This is a consistent reading, not a verified one, and the paper does not state where the declines fall.

Discrepancies seen but not counted, listed for transparency:

1. GRIM on the Christian overall mean. The printed overall mean for Christian respondents is 24.90 with n = 95. If the composite scores are integer totals of dichotomized items, which the paper's Table 1 describes, no integer total gives 24.90. The nearest values are 2365 divided by 95, which is 24.8947, and 2366 divided by 95, which is 24.9053. The printed value misses its rounding bound by 0.0003. The paper does not state how missing items were handled, so a non-integer score construction would remove this test. It is therefore not counted, and it is not a percentage check.

2. Participant flow. The Results sentence reads 214 began, 72 incomplete, 156 completed. The printed numbers give 214 minus 72 equal to 142, not 156. This is a count-only sum with no printed percentage to reproduce, so it is not counted as a substantive check. The gap is 14 and is not closed by a single-digit change to one number.

3. Test attribution. The methods name both a Wilcoxon rank-sum test and a two-sample t-test for continuous variables. The p-values printed on the mean rows cannot be attributed to one named test, so no recomputation of them was counted.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed Table 2 and Table 3 counts and percentages. It does not test the inferential statistics, because the Wilcoxon and t-test p-values need the individual responses, which are not published. The supplementary appendices (S1 to S3) and the figures were not read. The verdict is REPRODUCED_CLEAN on three substantive contingency reconciliations. It does not assess the survey design, the sampling, the instrument validity, or the conclusions the authors draw. The discrepancies listed above remain uncounted and are reported so that a reader can weigh them.
