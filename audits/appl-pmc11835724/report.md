# Audit Report: Evaluating generalizability of oncology trial results to real-world patients using machine learning-based trial emulations

- Work ID: `appl-pmc11835724`
- Track: `applied-econ`
- DOI: `10.1038/s41591-024-03352-5`
- PMCID: `PMC11835724`
- Journal: Nature Medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc11835724` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11835724&retmode=xml` (SHA-256: `da7e5cc559a6bed0aec5acb771cdd5d383a0e510b669f0a8c92301539e013ba6`)

The paper builds TrialTranslator, a framework that uses gradient-boosting prognostic models on Flatiron Health electronic records to split real-world patients into low-, medium- and high-risk phenotypes, then emulates eleven phase 3 trials in four cancers (aNSCLC, mBC, mPC, mCRC). Table 1 gives baseline characteristics for the four cohorts (n = 68,483, 31,677, 18,927 and 34,315). Table 2 gives median overall survival (mOS) with 95% intervals for treatment and control arms within each phenotype and for each RCT. The cached source contains five parsed tables. The Extended Data hazard-ratio, mOS and RMST tables and Supplementary Table 1 are not present as parsed tables in the cached source. Precheck flag counts were zero for the fabrication, NHST, fragility and correlation-matrix screens.

## Audited Claims & Verbatim Quotes

Verbatim source text used in this report:

- Table 1 cohort sizes: "The final cohort comprised 68,483 patients with aNSCLC, 31,677 patients with mBC, 18,927 patients with mPC and 34,315 patients".
- Table 1 ECOG block: "ECOG score 0 10,482 (15.3) 6,813 (21.5) 2,680 (14.2) 7,261 (21.2) 1 14,357 (21.0) 4,908 (15.5) 2,343 (12.4) 6,200 (18.1)".
- Table 1 caption: "Features were selected at the time nearest to advanced or metastatic diagnosis."
- Results claim on greater-than-3-month mOS: "only three of the eleven emulated trials in low-risk and medium-risk phenotypes failed to achieve a greater-than-3-month mOS, compared with seven of the eleven in high-risk phenotypes (Table 2)."
- Abstract claim: the real-world median overall survival benefit would be "on average, 3 months lower than in RCTs, with high-risk phenotypes faring worse."

The audited printed values are the counts and percentages in Table 1 and the arm and difference values in Table 2.

## Deterministic Forensic Verification

Sealed checks: 9 denominator reconciliations, each a `supplement_conservation` run in `denominator_conservation` mode with the printed cohort n as `main_text_n`, the printed mutually exclusive category counts as `supplement_subgroup_ns`, and zero declared missing or excluded. All nine return REPRODUCED_CLEAN (exact integer equality, gap 0):

- chk-t1-ecog-ansclc-partition, chk-t1-ecog-mbc-partition, chk-t1-ecog-mpc-partition, chk-t1-ecog-mcrc-partition: the ECOG rows (0, 1, 2 or more, Unknown) sum exactly to each cohort n.
- chk-t1-year-ansclc-partition, chk-t1-year-mbc-partition, chk-t1-year-mpc-partition, chk-t1-year-mcrc-partition: the three diagnosis-year bands sum exactly to each cohort n.
- chk-t1-practice-ansclc-partition: community and academic practice counts sum exactly to the aNSCLC n.

Printed percentages reproduce for these nine blocks at one decimal, within 0.05 of each derived value (all 30 printed percentages in these blocks checked).

Sibling blocks run under the same test, per the verification rules. Each failure below is a sum that falls short of the printed n with no missing or unknown row printed. The kernel requires a verified partition and these blocks do not establish one, so none is counted and none is sealed:

- Race (White, Black, Asian, Other): short by 7,678 (aNSCLC), 3,197 (mBC), 2,138 (mPC), 3,648 (mCRC).
- Region (aNSCLC, mBC, mCRC; mPC is n/a): short by 9,292, 7,258 and 6,853.
- Insurance (Commercial, Medicare, Medicaid): short by 13,986 (aNSCLC), 4,700 (mBC), 1,039 (mPC), 5,416 (mCRC).
- Practice type in mBC, mPC and mCRC: short by 404, 323 and 317.
- Male sex: one printed category per cancer, so not a partition. Its percentages reproduce (52.29 for aNSCLC against printed 52.3; 1.18 against 1.2; 100.00 against 100.0; 55.01 against 55.0).

Table 2 arithmetic: treatment minus control matches the printed Delta Arms column within printed rounding (both arms can move by 0.05, so the difference can move by 0.1) in all 43 trial-phenotype rows where all three values are printed. The LATITUDE low-risk row has n/a for the treatment arm and is excluded. No kernel mode expresses a difference, so this arithmetic is reported and not counted.

Text count on greater-than-3-month benefit: the high-risk count reproduces. Seven of eleven printed high-risk deltas are 3 months or less (3.3, 0.4, 0.8, -0.6, -1.1, 1.6, 0.3). The low-risk count is three of ten computable rows, and the medium-risk count is three of eleven. The sentence's combined grouping ("three of the eleven ... in low-risk and medium-risk") does not reproduce as a single figure. Reported, not counted.

Rows run: 9 denominator checks; 15 sibling blocks in Table 1 (race 4, region 3, insurance 4, practice type 4, of which the aNSCLC block is one of the sealed nine); 4 male-sex percentage rows; 43 Table 2 arithmetic rows; and 3 text-claim counts. Rows sealed: 9.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values: every count, percentage and mOS value in Tables 1 and 2. Derived values: the sums, gaps, percentages, and the Table 2 differences.

Sensitivity of the sealed checks. If any single printed count in an ECOG or year block were changed by one patient, the sum would fail the exact-equality test, so the sealed results depend on each printed integer being correct as printed. The percentages add a second reconciliation: each derived share lies within 0.05 of its printed share. A one-patient change moves a share by about 0.0015 points, too little for the printed percentages to detect, so only the exact sum can catch it. The checks do not establish the cohort's inclusion rules, and the partition assumption rests on the printed row labels.

What the sibling gaps would require. For the race, region, insurance and practice blocks, the gap could be closed only by an undeclared missing or unknown category, which the paper does not print. If such a category exists, the shortfall would reconcile, and no finding would follow. The gaps are reported as printed and are not treated as errors.

Survival results. The headline mOS comparisons depend on patient-level Flatiron data that are not in the cached source. The printed Table 2 medians and intervals were not re-derived, and the abstract's three-month average depends on a weighting across trials and phenotypes that the paper does not state, so the average was not recomputed.

## Falsification Checks & Alternative Explanations

Alternative partition: an incomplete set of year bands or ECOG rows would not produce exact sums to n in all eight year and ECOG blocks, so the printed sums are consistent with exhaustive partitions.

Alternative missing-data handling: the ECOG blocks print an explicit Unknown row, so their partition does not depend on an undisclosed exclusion. The sibling blocks that fall short may reflect an unprinted missing category, which the paper does not describe; that alternative is not ruled out for those blocks.

Alternative count for the text: the three-versus-seven sentence may refer to a different outcome, such as progression-free survival or a different threshold; the paper does not say, so the sentence is reported as not reproduced from Table 2 under the Delta Arms reading.

## Limitations & Scope of Verdict

The verdict covers only the printed Table 1 counts and percentages for the ECOG and year blocks and the aNSCLC practice block, plus the printed Table 2 arithmetic and text counts. It does not evaluate the machine-learning models, the eligibility matching, the Cox-IPTW adjustment, the hazard-ratio agreement metrics, or any survival result, because the patient-level data and the Extended Data and Supplementary tables are not in the cached source. The sibling blocks are reported as printed and are not counted. Verdict: REPRODUCED_CLEAN on nine substantive denominator checks; the other items above are discrepancies or untested claims and are not findings under this audit's rules.
