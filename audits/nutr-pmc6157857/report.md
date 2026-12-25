# Audit Report: A randomized, controlled pilot study of the effects of vitamin D supplementation on balance in Parkinson's disease: Does age matter?

- Work ID: `nutr-pmc6157857`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0203637`
- PMCID: `PMC6157857`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6157857` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6157857&retmode=xml` (SHA-256: `5736c11b0fdb97855b9cc490ea8ea0a8a3a5b0f31e8d660015102690217f8048`)
- `ctgov_nct01119131` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01119131` (SHA-256: `1b375354982833342454f17a9f28174deedf274980f514c94a41e2ebfa2def1f`)

The canonical source is the PubMed Central JATS XML for PMC6157857. Its four tables carry cell text, so the baseline table (Table 2) and the outcome table (Table 3) were read from the XML. The adverse-event table (Table 4) also carries text. Figures 1 to 3 are image references only and were not retrieved. The Supporting Information files listed in the article (DOC, XLSX and DOCX) were not retrieved. The trial record NCT01119131 was used for the registry comparison only.

The study is a pilot, double-blind, randomized trial of 16 weeks of high-dose vitamin D (about 10,000 IU per day) against placebo, with calcium in both arms, in people with Parkinson's disease. The primary outcome is the composite Sensory Organization Test (SOT) score. The completers' analysis includes 51 randomized participants: 27 in the vitamin D arm and 24 in the placebo arm.

## Audited Claims & Verbatim Quotes

The baseline table reports, for the gender (male) row, 52 of 68 (76.5%) in all subjects, 23 (82.1%) in the randomized vitamin D arm and 20 (66.7%) in the placebo arm. The table header gives the arm sizes as N = 27 and N = 24. The verified table text is: "Randomized Vitamin D (N = 27) Placebo group (N = 24) t-test p-value Age 51 66.57 (8.07) 64.63 (8.134) 68.75 (7.577) 0.067 Gender (Male) 68 52 (76.5%) 23 (82.1%) 20 (66.7%)".

The Methods state that "a completers’ analysis was performed on the randomized patients", and the Results state that "There were 51 randomized participants analyzed in the completers’ analysis."

The primary outcome is reported in Table 3 with P = 0.43. The post hoc age split is reported in the abstract and Results as a 10.6-point improvement in the younger half with t = 2.59 and P = 0.012.

## Deterministic Forensic Verification

Four checks are sealed, and all four pass.

chk-1 to chk-3 test whether the two arm means in Table 2, weighted by 27 and 24, give the printed all-subjects mean. Age gives 66.569 against the printed 66.57, UPDRS gives 23.767 against 23.76, and baseline vitamin D gives 30.137 against 30.14. Each printed total SD is inside the feasible range. chk-4 tests the all-subjects gender cell: 52 of 68 is 76.47%, printed as 76.5%. The Hoehn and Yahr, levodopa equivalence, MoCA and falls rows print no arm counts, so their weighted means could not be tested.

The two arm cells in the gender row print 23 (82.1%) and 20 (66.7%). At the header sizes, 23 of 27 is 85.2% and 20 of 24 is 83.3%. The header sizes are not the denominators of this row. The row prints a Subject Count of 68, and its all-subjects percentage uses 68. The arm percentages reproduce with 28 and 30, which sum to the 58 participants the Results say were randomized. Adding the 10 non-randomized participants gives the printed 68. The cells are recorded as explained by the row's own count, with the arm sizes 28 and 30 inferred and not printed.

The Table 3 rows were checked by hand. Twenty-one of the 24 rows reproduce their printed p-values within rounding under a Welch two-sample t-test computed from the printed means, SDs and n. Forty-seven of the 48 confidence intervals reproduce as the mean plus or minus 1.96 x SD / sqrt(n).

Four Table 3 cells do not reproduce:

- SOT composite (primary outcome), vitamin D arm: the printed interval is -2.641 to 6.723. The mean 1.741, SD 11.618 and n = 27 give -2.641 to 6.123. The lower limit matches exactly and the upper limit differs by 0.600, which is consistent with one changed digit. The row's p-value of 0.43 reproduces (0.431), and the interval includes zero either way.
- PDQ39 total: printed P = 0.516, Welch 0.767, Student 0.769.
- Activities-specific Balance Confidence: printed P = 0.862, Welch 0.444, Student 0.448.
- POMS total mood disturbance: printed P = 0.972, Welch 0.926, Student 0.927.

The column is headed "t-test p-value", so the three p-values are not explained by the covariate-adjusted models described in the Methods unless the heading is wrong. None of the recomputed values is below 0.05. These four cells are open discrepancies. They are not sealed because no available check type accepts a mean, SD and n without a printed test statistic or standard error. The REPRODUCED_CLEAN verdict does not cover them.

The counts in the text hold: 101 screened less 33 screen failures = 68 receiving study drug; 10 non-randomized plus 58 randomized = 68; 58 randomized less 7 withdrawn = 51; 27 plus 24 = 51; and 33 of 101 = 32.7%, printed as 33%.

Rows not sealed, with the reason for each:

- Post hoc age split (t = 2.59, P = 0.012): the degrees of freedom are not stated. A two-sided p of 0.012 (to three decimals) is reproduced for df of about 50 and above, allowing for rounding of t. Table 3 has 50 participants for this outcome, which would leave at most 48 and p = 0.0125 to 0.0128, just above that range. The model and its df are not stated, so this is not sealed.
- Adverse-event table (Table 4): no arm denominators are printed. With arm sizes 27 and 24, a two-sided Fisher exact test gives p = 0.008 for any AE (12 against 20), printed as 0.32, and p = 0.238 for foot problems (3 against 0), printed as 0.97. These denominators are not stated, so no check was sealed.
- Table 1 sample sizes (91, 63 and 47 per group): the simulation uses PASS 2008 with a Mann-Whitney test, and the seed and settings are not in the text. A normal-approximation calculation for the same inputs gives about 76 per group for correlation 0.66, which differs from 63, but the simulation is not reproducible from the text.
- Holm-Bonferroni correction: the Methods say it was applied, but the Results print only unadjusted p values, so no adjusted-p check is possible.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The baseline table mixes two populations. Most rows describe the 51 completers, split 27 and 24. The gender row prints a Subject Count of 68 and describes everyone who received a study drug. Reading the gender row against the header sizes gives an apparent mismatch of 3.1 and 16.6 percentage points. Reading it against the row's own count removes the mismatch, because 28 + 30 + 10 = 68.

Sensitivity: a printed 82.1% covers 82.05% to 82.15%, which 23 of 28 (82.14%) satisfies. A printed 66.7% covers 66.65% to 66.75%, which 20 of 30 (66.67%) satisfies. The male counts are also consistent: 23 + 20 = 43 of the 52 men, leaving 9 men among the 10 non-randomized participants.

For the primary-outcome interval, changing the printed 6.723 to 6.123 restores symmetry around the mean. The interval includes zero under either value, so the reading of the primary outcome as not significant is the same.

## Falsification Checks & Alternative Explanations

Alternative 1, for the gender row: the percentages were computed on the 27 and 24 completers and are wrong. This requires both cells to be wrong and requires the coincidence that the two implied denominators sum to 58. The printed Subject Count of 68 supports the other reading.

Alternative 2, for the SOT interval: the interval comes from an adjusted model. The lower limit and all 47 other intervals match the unadjusted formula, so this does not account for one limit.

Alternative 3, for the three p-values: they come from covariate-adjusted models. The other 21 p-values in the same column match an unadjusted t-test, and the column is headed as a t-test. The paper does not say that some rows differ.

Registry comparison: the registry lists five primary outcomes (SOT 1 to 3, SOT 4 to 6, iTUG turn duration, and knee flexion and extension total work) and no composite. The paper names the composite SOT as its primary outcome. The registry enrollment is 101, which matches the number screened in the paper and not the number randomized. The registry record is the current version and its history was not checked, so this comparison is recorded but not sealed.

## Limitations & Scope of Verdict

The verdict covers the four sealed checks in Table 2 of PMC6157857. It is not a statement that the whole paper reproduces: one confidence limit for the primary outcome and three secondary p-values in Table 3 do not follow from the printed summary statistics, as listed above. It does not assess the trial's conclusion that the intervention did not improve balance.

The adverse-event table prints no denominators, so its p-values could not be tested. The Supporting Information, the figures and the consort diagram were not retrieved, and the data file there could settle the open cells. The post hoc age result depends on degrees of freedom that the article does not state. The registry record is the current version.
