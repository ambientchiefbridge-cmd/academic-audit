# Audit Report: The combination of a cancer vaccine, pembrolizumab, and stereotactic body radiation in patients with locally advanced pancreatic cancer: a single-arm, phase II study.

- Work ID: `clin-pmc13149998`
- Track: `clinical-trials`
- DOI: `10.1038/s41467-026-69294-3`
- PMCID: `PMC13149998`
- Journal: Nature Communications (2026)

## Target Work & Canonical Source Anchors

- `pmc_pmc13149998` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13149998&retmode=xml` (SHA-256: `fc5a71872b914870a7d557cab1c55a8f45c2f171e717cbadbdf18dd6eebae568`)
- `ctgov_nct02648282` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02648282` (the trial registration for this study, J15237)

The study is a single-center, single-arm phase II trial of intradermal GVAX with cyclophosphamide and pembrolizumab, followed by stereotactic body radiation, in locally advanced pancreatic cancer. Fifty-eight patients were enrolled between 2016 and 2020, and 54 were evaluable for response. Thirty-five underwent surgical exploration, 24 of whom had R0/R1 resection. A historical control cohort of 45 explored patients was used for hazard-ratio comparisons. The canonical source is the full-text JATS XML, with five tables and survival figures. The registration NCT02648282 lists disease-free survival (DMFS) as the primary outcome and an actual enrollment of 58, both consistent with the paper. The second registration cited in the discussion (NCT03767582) belongs to a different trial and was not compared. The supplementary information was not retrieved.

## Audited Claims & Verbatim Quotes

Two claims were sealed as discrepancies. Both are shares of the 54 evaluable patients.

1. Table 2, surgery block: "Resected 24 (45%)" under "Surgery outcomes N = 54". The printed count and denominator give 44.4%, which rounds to 44%, not 45%.
2. Results text: "The majority of patients (88.9%) had a poorly or moderately differentiated adenocarcinoma." Table 1 prints "Moderately differentiated 34 (63%) Poorly differentiated 16 (30%)", which is 50 of 54, or 92.6%.

The Results text also reads "including 24 subjects who underwent R0/R1 resections (44.4% of total evaluable subjects)". That value agrees with the count and denominator, so the resected discrepancy is confined to the Table 2 cell.

Other claims that were checked and agree with the tables include the following. The text gives a mean age of 64.2 years with range 42.0 to 84.0, which matches Table 1. Table 5 lists the explored DMFS median as 10.2 (7.4, 26.3), the resected DMFS median as 20.3 (10.2, NA), the explored OS median as 27.9 (17.3, 59.8), and the hazard ratio of 0.34 (0.19, 0.61) for explored DMFS, which the text repeats. The text states 35 explored patients (64.8%), which is 35 of 54. It states 91.7% R0 among the 24 resected patients, which is 22 of 24 in Table 3.

## Deterministic Forensic Verification

Every count and percentage pair in Tables 1 to 4 was recomputed. There were 107 such cells. Table 1, Table 3 and Table 4 cells reproduce on their printed denominators of 54, 24 and 58 under half-up rounding. Table 2 has 13 cells, and 100 of the 107 cells in total reproduce on some denominator. Seven Table 2 cells reproduce only on their block denominators (19 for the reasons not explored, 11 for the reasons not resected among the explored), and they reproduce there. One cell does not reproduce on its denominator: the Resected row, 24 of 54 (44.44%), printed as 45%.

Two checks were sealed, both as FINDING_CONFIRMED contingency checks. The first covers the surgery block (tier 3): the counts 19, 11 and 24 sum to 54, and 24/54 = 44.44% rounds to 44%, while Table 2 prints 45%. The text gives 44.4%, which agrees with the count. The text and table difference is the same cell error, so it is sealed once. The second covers tumor grade (tier 2): the counts 2, 34, 16 and 2 sum to 54, and the group named in the text (moderately or poorly differentiated) is 50 of 54, or 92.6%, while the text prints 88.9%.

Hazard ratios in Table 5 were checked for containment and for consistency with the printed p values. All nine intervals contain their hazard ratio. For eight of the nine ratios, a Wald p value was derived from the printed interval on the log scale, and each derived value falls within rounding of the printed p value. The ninth, the unresected DMFS comparison with hazard ratio 0 and interval 0 to infinity, cannot be evaluated on the log scale. These derived values were not sealed, because no kernel check binds a test statistic for them.

Not sealed, with the reason for each. The text gives median time from immunotherapy to surgical exploration as 75.5 days (95% CI 71.0 to 86.0), while Table 3 gives 75.5 (Q1 70.8, Q3 86.0) for the resected group of 24. These are a confidence interval and an interquartile range for different populations, so the quantities differ. The text attaches p values of 0.338, 0.426, 0.284 and 0.2 to median OS comparisons, while Table 5 gives 0.340, 0.427, 0.286 and 0.203 for the Cox hazard ratios. The test used for the medians is not stated, so the comparison is inconclusive.

Several survival medians in the text are not printed in any table, including the median DMFS of 9.8 months for all 54 evaluable patients, the median OS of 21.8 months for those patients, and the median OS of 12.1 months for the unresected group, which is printed in Table 5 but not repeated for the evaluable cohort. The text states that the trial did not meet its primary endpoint of DMFS at 13.6 months. The registration gives DMFS as the primary outcome and no numeric target, so the 13.6-month target cannot be checked against it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the printed denominator of 54, the resected count of 24 gives 44.44%. The printed 45% would require a denominator of about 53 (24/53 = 45.3%). That denominator is not used anywhere else in the paper, and the other rows of the same block reproduce on 54. The printed 45% therefore does not follow from the printed count and denominator. If the printed percentage were correct, the count would have to be 24.3 of 54, which is not a whole number, so the count and the percentage cannot both be as printed.

The same count is reported as 44.4% in the text. Changing the printed table value to 44% would make the table agree with both the count and the text. For tumor grade, the text figure of 88.9% equals 48 of 54, two fewer than the 50 patients in Table 1. The difference of two patients does not change the statement that most tumors were in this group.

The conclusion of the paper rests on DMFS and OS hazard ratios and on the resectability rate as context, not on the resected percentage. The one-point difference therefore does not change the reported survival comparisons. Derived values in this report were computed from the printed numbers. No figure image was used for any value.

## Falsification Checks & Alternative Explanations

The footnotes of the tables were read. Table 1 and Table 3 carry no missing-data footnote, and Table 2 has no footnote. Table 5 carries a footnote stating that the comparisons were two-sided and that stratification was by resectability, with no multiple-comparison adjustment.

Benign alternatives were considered for the resected row. A different denominator (53 instead of 54) would produce 45.3% and fit the printed value. It is excluded because the caption and the other rows use 54, and because the text says 44.4% of the 54 evaluable subjects. A missing-data denominator is not stated for this table. A different rounding convention (half-even instead of half-up) gives 44% for 44.44 as well, so it does not rescue the printed value. The discrepancy is therefore not a rounding-convention question.

For tumor grade, the text sentence describes the 54 evaluable patients and cites Table 1. Two patients are listed as unknown grade. Leaving them out gives 50 of 52, or 96.2%, which is further from 88.9%. No other subset is stated.

The registration was compared with the paper. The registered primary outcome is DMFS with a 62-month time frame, and the paper names DMFS as its primary endpoint. The registered actual enrollment is 58, matching the 58 enrolled in the paper. No registered outcome is missing from the paper, and no outcome was added.

## Limitations & Scope of Verdict

This audit used the JATS XML text, the five tables, and the cached registration record. The survival curves and the supplementary tables were not retrieved, so the Kaplan-Meier estimates, the historical-control characteristics, and the supplementary comparisons were not checked. The hazard-ratio p values were checked only by hand against their printed intervals, not by a kernel check. The sealed discrepancies are gaps of 0.6 and 3.7 percentage points in descriptive shares, and the verdict is limited to them. It does not assess the trial design, the choice of historical control, the handling of patient selection, or the correlative immune analyses described in the discussion. The number of checks run and sealed is stated in the forensic verification section above: 107 count and percentage cells were recomputed, and two checks were sealed.
