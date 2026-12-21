# Audit Report: JNK inhibition reduces lung remodeling and pulmonary fibrotic systemic markers.

- Work ID: `clin-pmc5010551`
- Track: `clinical-trials`
- DOI: `10.1186/s40169-016-0117-2`
- PMCID: `PMC5010551`
- Journal: Clinical and translational medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc5010551` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5010551&retmode=xml` (SHA-256: `4ec3114b2094317e54df7b7254659a94fac34ac9ccddf9028eec8308a5e91bf1`)
- `ctgov_nct01203943` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01203943` (SHA-256: `c57e149c991b3b5ee641f946732bf61ad306c668113e9bcea6cc53cdef927fa4`)

The target is a 2016 report that combines three parts: a house dust mite mouse model, a phase I healthy-volunteer study (15 enrolled, 14 completed, per the text), and a phase II study in idiopathic pulmonary fibrosis (IPF) with a 4-week placebo-controlled, ascending-dose period and a 52-week open-label extension. The phase II study is registered as NCT01203943. The study cohort is 28 patients. The audit used the cached JATS full text as the primary source and the two printed tables it contains. The ClinicalTrials.gov record was read only for the registration and completion dates that precheck extracts; no statistic in this audit was taken from the registry.

## Audited Claims & Verbatim Quotes

The audit covers the two printed tables of the phase II IPF study. Table 1 gives baseline characteristics for four arms (placebo n = 5, CC-930 50 mg QD n = 8, 100 mg QD n = 8, 100 mg BID n = 7) and an all-patient column with N = 28. Table 2 gives adverse events for the double-blind period and for the CC-930 exposure period (arms n = 10, 10 and 8, total N = 28). The text-level claims that were tested are the all-patient count of 13 subjects who stopped study drug because of adverse events (Abstract and Results), which matches Table 2.

The row strings below were extracted with `python tools/desk.py quote` and are numeric table cells only:

- Table 1, age: `Age, mean (±SD), years 67.2 (±3.90) 70.0 (± 6.82) 62.0 (±7.98) 69.7 (±7.02) 67.1 (±7.33)`
- Table 1, males: `Males, n (%) 3 (60.0) 8 (100.0) 5 (62.5) 4 (57.1) 20 (71.4)`
- Table 2, exposure arm sizes: `CC-930 exposure period, patients, n (%) CC-930 Total N = 28 50 mg QD n = 10 100 mg QD n = 10 100 mg BID n = 8`
- Table 2, exposure withdrawals: `AE leading to drug withdrawal 2 (20.0) 5 (50.0) 6 (75.0) 13 (46.4)`

The Results text states the cohort mean age as 67.1 years and the sex and race percentages as printed in Table 1. That sentence is the methods-side anchor for the raw baseline means used below.

## Deterministic Forensic Verification

Eleven deterministic rows were run and sealed. All eleven returned REPRODUCED_CLEAN. Four further rows were checked by hand and were not sealed. Each of the four, and the other rows that were not sealed, is listed in the examination inventory with its reason.

Six rows test whether the printed arm means and pooled SDs in Table 1 are consistent with the printed arm sizes (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`). These are raw, unadjusted baseline means, so the weighted-mean identity applies. The arm sizes sum to 28, which equals N. For each variable the kernel reports the implied weighted mean and the feasible range for the all-patient SD. Printed values are taken from Table 1. Derived values are computed from the printed arm means and sizes.

- Age: derived weighted mean 67.139 against printed 67.1; derived all-patient SD range 7.3046 to 7.3547 against printed 7.33.
- Weight: derived 88.629 against printed 88.6; SD range 16.4192 to 16.4739 against printed 16.46.
- Body mass index: derived 29.264 against printed 29.3; SD range 3.3437 to 3.3926 against printed 3.37.
- FVC percent predicted: derived 67.075 against printed 67.1; SD range 9.0792 to 9.1132 against printed 9.10.
- DLCO percent predicted: derived 41.511 against printed 41.5; SD range 9.7448 to 9.7778 against printed 9.76.
- SpO2: derived 95.525 against printed 95.5; SD range 1.7104 to 1.7595 against printed 1.73.

The kernel flags a mean only when the derived and printed values differ by more than twice the half-unit of the printed decimal, which is 0.10 for one-decimal means. The largest gap in this set is 0.039 (age). No sibling variable failed, so no failure is listed for this table. Each row's SD also falls inside its feasible range.

Five rows are count-sum reconciliations (`supplement_conservation`, mode `denominator_conservation`). Each sums arm counts and compares the sum with the printed total, and the printed percentages were recomputed.

- Table 1 males: 3 + 8 + 5 + 4 = 20, printed total 20 (71.4 %). Recomputed arm percentages 60.0, 100.0, 62.5, 57.1 and 71.4 match print.
- Table 1 supplemental oxygen: 1 + 0 + 3 + 2 = 6, printed total 6 (21.4 %). Recomputed percentages 20.0, 0.0, 37.5, 28.6 and 21.4 match print.
- Table 2 exposure arm sizes: 10 + 10 + 8 = 28, printed N = 28.
- Table 2 exposure, at least one adverse event: 7 + 9 + 8 = 24, printed 24 (85.7 %). Recomputed percentages 70.0, 90.0, 100.0 and 85.7 match print.
- Table 2 exposure, withdrawal for adverse events: 2 + 5 + 6 = 13, printed 13 (46.4 %). The abstract's 13 subjects (46.4 %) matches.

Four rows were hand-checked and not sealed. The double-blind at-least-one-adverse-event row sums to 14 and 14/28 gives 50.0 percent, which matches print. The progression counts in the Efficacy paragraph (3 + 5 + 1 = 9, and 9/28 = 32.1 percent) also match. The Phase I proportion of 14 of 15 completers (93.3 percent) is a single proportion. The race block of Table 1 sums to 28 in each column, but the paper does not state that the categories are mutually exclusive, so the block is not used as a conservation check.

Near thresholds: no sealed row misses or sits within the flag margin. The closest sealed row is the age mean, with a gap of 0.039 against a flag threshold of 0.10.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed arm sizes, arm means and arm SDs feed the weighted-mean identity, and how the arm counts feed the count-sum rows. No sealed row fails, so there is no failing count to explain. The sensitivity question is therefore: how far would a printed value have to move for a sealed row to flag?

For the count rows, a flag requires any non-zero integer gap. The printed percentage and denominator together pin the count. For the withdrawal row, 13/28 = 46.4 percent, while 12/28 = 42.9 percent and 14/28 = 50.0 percent. Only 13 reproduces the printed figure. The same logic applies to the other count rows, where each printed percentage reproduces only the printed count.

For the mean rows, a flag requires a derived-minus-printed gap above 0.10 for a one-decimal mean. The derived means sit between 0.011 and 0.039 from the printed values. The age row is the closest, so the printed age mean would have to be off by a further 0.061 before that row flagged. The printed rounding window for each mean is plus or minus 0.05, and every derived value lies inside it. The SD ranges were derived from the printed arm SDs and sizes, so they are not read off any figure image.

No value in this audit was read from a figure image. Fig. 8 was not used for any number.

## Falsification Checks & Alternative Explanations

The weighted-mean rows assume that the all-patient column and the arm columns describe the same 28 patients. The printed arm sizes sum to N = 28, which supports that assumption. The rows use raw means, not covariate-adjusted or weighted means, because Table 1 prints raw baseline summaries.

The exposure-period arm sizes (10, 10 and 8) differ from the double-blind arm sizes (5, 8, 8 and 7). The Results text states that the total exposure includes patients who switched from placebo on entry into the open-label extension, which is a benign reason for the different arm sizes. The exposure table's own N = 28 reconciles, so the exposure checks use the exposure arm sizes.

The race block of Table 1 is not treated as a partition. The paper does not state that the race categories are mutually exclusive, and the rules for category rows that are not stated as exclusive apply. It was therefore not sealed.

Three correlations in the Results (FVC change against MMP-7, SP-D and tenascin-C, with r = -0.397, -0.310 and -0.523 and P = 0.008, 0.04 and below 0.001) could not be checked. The paper prints the Spearman coefficients and P values but not the number of paired observations, and the Fig. 8 legend does not give it. An asymptotic P value depends on that number, so the row is inconclusive and not sealed. The correlation values are not evidence either way in this audit.

The registry record shows a last update posted 2,852 days after the recorded completion date (precheck field `post_completion_update_days`). This is a registry metadata observation. It concerns when the registry entry was edited, not any statistic in the paper, and it was not used in any check.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the eleven sealed rows. These rows test the printed baseline table (Table 1), the count rows of the adverse-event table (Table 2), and one text count that matches Table 2. The verdict does not evaluate the mouse experiments, the pharmacokinetic models, the figure data, or the efficacy analyses, and it does not state whether the trial's conclusions are correct.

The Additional file 1 supplement was not parsed, so no supplementary number was checked. The Spearman correlation rows are inconclusive because the number of paired observations is not printed. The race block and the double-blind adverse-event row are not sealed for the reasons stated above. The verdict is limited to arithmetic reproducibility of the printed tables and the text counts that match them, and it makes no claim about the underlying data.
