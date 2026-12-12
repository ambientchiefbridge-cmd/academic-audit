# Audit Report: Impact of anaemia and the effect of empagliflozin in heart failure with reduced ejection fraction: findings from EMPEROR-Reduced.

- Work ID: `clin-pmc9303456`
- Track: `clinical-trials`
- DOI: `10.1002/ejhf.2409`
- PMCID: `PMC9303456`
- Journal: European journal of heart failure

## Target Work & Canonical Source Anchors

- `pmc_pmc9303456` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9303456&retmode=xml` (SHA-256: `420ce6548428922fa9f3e2e96315a973b769829c042395d655ddd732eaf2336c`)

The target is a secondary analysis of the EMPEROR-Reduced trial of empagliflozin in chronic heart failure with reduced ejection fraction. The article compares patients with and without anaemia at baseline and reports whether the effect of empagliflozin on outcomes differed by anaemia status. The abstract states that 3726 patients of 3730 had baseline haematocrit values, with 3013 (81%) without anaemia and 713 (19%) with anaemia. The audit used only the cached JATS full text: the abstract, Table 1 (baseline characteristics), and Table 2 (outcomes by anaemia status, haematocrit definition). The supplementary Tables S1 to S4 are listed in the article but their contents were not in the cache, so no check depends on them. The precheck reported two tables, one supplement file, and one trial registry identifier (NCT03057977); the registry record was not used by any check.

## Audited Claims & Verbatim Quotes

The following verbatim fragments were extracted with `desk.py quote` and are the source locators for the six checks in `proof.json`.

- Abstract: "A total of 3726 patients (out of 3730) had baseline haematocrit values, 3013 (81%) had no anaemia and 713 (19%) had"
- Table 1: "Male sex, n (%) 2271 (75.4) 562 (78.8) 0.052"
- Table 1: "Ischaemic HF, n (%) 1509 (50.1) 419 (58.8) <0.001"
- Table 2: "CV death or HFH ... 0.74 (0.63-0.86) ... 0.81 (0.61-1.07)"
- Table 2: "Kidney composite ... 0.31 (0.13-0.73)"
- Methods: "using Chi-squared test for categorical variables" and "assessed using a Cox proportional hazards model"

Each printed number in this report is labelled as printed. Values labelled derived were computed in this audit from printed counts or printed interval bounds. No value was read from a figure image.

## Deterministic Forensic Verification

Six checks were run. All six reproduced within the printed rounding.

1. `chk-1-male-sex-chi2` (`contingency`). Printed percentages 75.4 and 78.8 were recomputed as 2271/3013 = 75.37 and 562/713 = 78.82 (derived). The derived 2x2 table (female counts are row totals minus male counts, derived) gives an uncorrected Pearson chi-square of 3.763 and p = 0.0524 (derived). The printed p is 0.052 (printed). The check passes.
2. `chk-2-ischaemic-hf-chi2` (`contingency`). Printed 50.1 and 58.8 were recomputed as 50.08 and 58.77 (derived). The derived chi-square is 17.41 with p = 3.0e-5 (derived), consistent with the printed p below 0.001.
3. `chk-3-anaemia-status-denominator` (`supplement_conservation`). The printed counts 3013 and 713 sum to 3726 (derived sum), which equals the printed analysed N. Shares 80.86% and 19.14% (derived) match the printed 81% and 19%.
4. `chk-4-hr-cv-death-hfh-no-anaemia` (`table_ratio_and_subgroup`). Printed HR 0.74 with interval 0.63 to 0.86. The geometric midpoint is 0.7361 (derived), with bounds 0.7310 to 0.7411 (derived) when each printed bound is allowed a rounding of plus or minus 0.005. These bounds overlap the printed HR interval [0.735, 0.745].
5. `chk-5-hr-cv-death-hfh-anaemia` (`table_ratio_and_subgroup`). Printed HR 0.81 with interval 0.61 to 1.07. The geometric midpoint is 0.8079 (derived), bounds 0.8027 to 0.8131 (derived), overlapping [0.805, 0.815].
6. `chk-6-hr-kidney-composite-anaemia` (`table_ratio_and_subgroup`). Printed HR 0.31 with interval 0.13 to 0.73. The geometric midpoint is 0.3081 (derived), bounds 0.3010 to 0.3150 (derived), overlapping [0.305, 0.315]. The printed event counts 22/355 and 7/358 give 6.20% and 1.96% (derived), matching the printed 6.2 and 2.0.

No check was run on the interaction p-values, the event rates per 100 patient-years (person-time is not printed), or the time-to-event models. Those values cannot be recomputed from the printed tables.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sex comparison, the printed p of 0.052 matches the uncorrected chi-square (derived p = 0.0524). The continuity-corrected p (0.0586, derived, printed as 0.059) and the two-sided Fisher p (0.0570, derived, printed as 0.057) would both lead to the same conclusion relative to alpha 0.05, but neither reproduces the printed 0.052, so the printed value is consistent with the uncorrected chi-square test. For the ischaemic heart failure comparison every variant is far below 0.001, so the printed inequality is consistent with any of them.

For the hazard ratios, the printed point estimate matches the log-scale midpoint of the printed interval within rounding. For the first ratio the gap between the printed 0.74 and the derived midpoint 0.7361 is 0.0039 on the ratio scale, which lies inside the 0.005 rounding allowance. The other two midpoints (0.8079 and 0.3081) differ from their printed values by 0.0021 and 0.0019. A printed point estimate would need to fall outside the derived bounds to be counted as a discrepancy; none did.

Discrepancies that were seen but not counted:

- Table 1 footnote reads "Anaemia defined by haematocrit <39% in men or <39% in women." The Methods section and the Table 2 footnote read "<36% in women." No check depends on the threshold, so this was not counted.
- The text reports the iron supplementation denominators as 1794 (placebo) and 1798 (empagliflozin). These sum to 3592 (derived), not 3726, and the text does not explain the difference.
- The text reports a 51% reduction of new-onset anaemia. That figure equals 1 minus the printed hazard ratio 0.49. The crude proportions printed in the text, 22.6% and 12.3%, give a relative reduction of 45.7% (derived). Both are stated here for clarity and neither was counted.

## Falsification Checks & Alternative Explanations

The most direct alternative for the sex and ischaemic comparisons is that the paper used a different test, such as Fisher exact or a continuity-corrected chi-square. The variants were computed (derived) and the uncorrected Pearson test was the only one that matched the printed value of 0.052 to the printed precision, so the alternative is not supported by the printed numbers, although the printed methods do not state which variant was used.

A second alternative is that the female counts in the derived table are not the counts the authors used. Those counts are implied by the printed totals and the printed male counts. The printed p-value matching the derived table is evidence against a different tabulation for that comparison.

For the hazard ratios, an alternative is that the intervals were built on an asymmetric scale, which would break log-scale symmetry. The Methods describe a Cox proportional hazards model and no asymmetric method is disclosed. The bounds computed under symmetric rounding overlap the printed intervals in all three cases, so no asymmetry is needed to explain the printed values.

Denominator alternatives were considered. The four patients of 3730 without a haematocrit value are excluded from the analysed N in the abstract, and no printed count in Table 1 differs from that N. The check recorded no anomaly.

## Limitations & Scope of Verdict

The verdict covers the arithmetic consistency of the printed counts, percentages, p-values, and interval midpoints in the abstract and in Tables 1 and 2 of this article. It does not assess the trial design, the choice of covariates, the multiplicity of the subgroup analyses (which the authors state is not controlled), the interaction tests, the supplementary tables, or the registry entry. No individual-level records were available, so no value was recomputed from person-level data. The derived values in this report depend on the printed rounding. The rounding bounds are stated where they were used. The verdict is REPRODUCED_CLEAN on six checks and is limited to the scope above.
