# Audit Report: Interim analyses of a first-in-human phase 1/2 mRNA trial for propionic acidaemia.

- Work ID: `clin-pmc11156579`
- Track: `clinical-trials`
- DOI: `10.1038/s41586-024-07266-7`
- PMCID: `PMC11156579`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc11156579` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11156579&retmode=xml` (SHA-256: `8bb7454be5dec8bbe32db8999e309e85c20a64f76c686b3481fc2bb662e902dd`)
- `ctgov_nct04159103` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04159103` (SHA-256: `3ef4c6f85fdb691d0b4723e9f07259351a1302d50f38423eae5671d8a3e786c2`)
- `ctgov_nct05130437` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05130437` (SHA-256: `17930b64af0201796a1f5e18aad75c27f7d0eb243818ddf70f9fd459b51a44f5`)

The article reports interim results of a phase 1/2 open-label dose-optimization study of mRNA-3927, a dual mRNA therapy encoding PCCA and PCCB, in 16 participants across five dose cohorts (cohort 1, n = 4; cohorts 2 to 5, n = 3 each in the initial assignment). The safety population is 16 participants and 346 intravenous doses are reported. The study reports Table 1 (baseline characteristics, intention-to-treat population), Table 2 (most common treatment-emergent adverse events, safety population) and four Extended Data tables. The source anchors above are the cached full text and the two registry records. Only the JATS full text was read for the printed values; the registry records were not compared with the publication.

## Audited Claims & Verbatim Quotes

The audited claims are the cohort-level and total counts and percentages in Table 1 (age group, race, region and comorbidities) and Table 2 (treatment-emergent adverse events), the abstract figure of 15 of 16 participants (93.8%) with treatment-emergent adverse events, the relative risk of metabolic decompensation events (0.30, 95% CI 0.066 to 1.315, P = 0.0927; 0.18, 95% CI 0.011 to 2.907, P = 0.1832), and the text figures for infusion-related reactions and dose counts. Each sealed check carries, as its source locators, the verified quotes of the printed table rows it tests, taken from the cached full text. The Results sentence that reads "Twelve (75.0%) participants completed the treatment period of the dose-optimization study" is recomputed as 12 of 16 in the examination inventory.

## Deterministic Forensic Verification

Five contingency checks were sealed as REPRODUCED_CLEAN. Each covers one printed block: Table 1 age group (chk-1), race (chk-2), region (chk-3), comorbidities (chk-4), and Table 2 TEAE rows (chk-5). Across the five checks, 41 printed rows and 180 printed percentages were run. Every percentage reproduces at one decimal on its printed denominator. The age, race and region blocks are partitions, so their cohort columns were tested against the printed cohort n (4, 3, 3, 3, 3) and the total against 16. The comorbidity block is multi-select and was tested for percentages only. The Table 2 TEAE rows use the printed receiving count of each cohort (4, 5, 3, 7, 3; total 16) as the denominator, and no column total is tested because the regimen columns are not disjoint.

Derived values are computed by the checks and by hand from the printed counts. Printed values are the table and text figures as they appear in the cached full text. No value was read from a figure image. Several percentages fall on exact half-unit ties (31.25, 18.75, 43.75, 6.25, 56.25, 68.75, 81.25 and 93.75 before rounding). They round half-up, which matches the printed values; the kernel accepts both rounding variants, so these are not findings.

The lead tool reported eight column-level leads (Table 1 cohorts 1 to 5; Table 2 cohorts 1, 3 and 5). Within those leads it listed five individual cells that do not fit their own block sum: Table 1 cohort 4, UK 3 (100.0); Table 2 cohort 1, participants with at least one TEAE and pyrexia, each 3 (75.0); and Table 2 cohorts 3 and 5, participants with at least one TEAE, each 3 (100.0). The tool estimates the denominator from neighbouring rows. Each of these cells reproduces on the printed cohort n or the printed receiving count, so none fails, and the tool's denominator guess is not used in any sealed check.

Not sealed, with reasons. (a) Table 2, receiving row: the cohort counts 4, 5, 3, 7 and 3 total 22 against 16 participants. The footnote states that participants who changed regimen are counted in each regimen. The text states that five participants changed regimen, which allows 21 cohort appearances. Cohort 4 (7) is one more than the three enrolled participants plus the three transfers into 0.60 mg per kg Q2W described in the extended-data footnote (two from cohort 2, one from cohort 5) would give. No kernel mode tests non-disjoint regimen counts, so this is reported as inconclusive rather than sealed. (b) Relative risk 0.30 (95% CI 0.066 to 1.315, P = 0.0927): the relative risk is consistent with its interval, since the geometric midpoint of the rounding-bound interval is 0.2934 to 0.2958. The printed P could not be reproduced. A Wald test on the log scale gives P = 0.115. The paper does not name the test, so the p-value was not sealed. (c) Relative risk 0.18 (95% CI 0.011 to 2.907, P = 0.1832): the geometric midpoint is 0.1747 to 0.1829, which is consistent with 0.18. A Wald test on the log scale gives P = 0.228, and the test is not named, so this p-value was not sealed.

Text figures checked by hand and not sealed as kernel checks because no table prints them: 5/16 (31.3%) with infusion-related reactions, 18 of 346 doses (5.2%), regimen fractions 13/73 (17.8%), 0/136, 1/68 (1.5%), 1/45 (2.2%) and 3/24 (12.5%); the regimen dose counts summing to 346; 8/16 (50.0%), 2/16 (12.5%) and 3/16 (18.8%) participants with metabolic decompensation events; and 12 of 16 (75.0%) completing the dose-optimization study. All of these reproduce.

Participants receiving at least one dose by cohort, sex, genotype and ethnicity counts were checked by hand. The sex, genotype and ethnicity counts sum to the printed totals (8:8, 8:8 and 16). The unsealed receiving-count discrepancy in (a) is the only count that does not close.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes how the sealed blocks relate to the printed cohort n and the receiving counts. For the receiving row, the value that would close the sum with the printed transfer numbers is 6 in cohort 4, in place of 7. With that value, the cohort 4 percentages in Table 2 would be on a denominator of 6 (for example, 4/6 = 66.7%, not the printed 4/7 = 57.1%). Because the printed percentages reproduce on 7, the printed denominator is internally consistent, and the discrepancy lies between the receiving count and the transfer statements. No alternative denominator was adopted for the sealed checks.

For the relative-risk p-values, the sensitivity analysis is the Wald test on the log scale, which gives P = 0.115 for the first ratio and P = 0.228 for the second. Neither equals the printed value, and neither is sealed. The printed interval endpoints are consistent with the printed ratios within rounding, so the interval values do not by themselves indicate a defect.

## Falsification Checks & Alternative Explanations

The methods statement "Baseline demographics were assessed in the intention-to-treat population" was used as the methods quote for each sealed check. The alternative explanation that a block uses a different denominator was tested for each block. Each cohort column reproduces on the printed cohort n, and each percentage reproduces on that n, so no alternative denominator is needed. The comorbidity rows are multi-select, so their percentages were tested only against the printed n; the rows are not treated as a partition. For Table 2, the alternative explanation that the regimen overlap accounts for the excess in column sums was considered: it explains the cohort-to-total excess of one or two in several TEAE rows, but it does not by itself account for the receiving-count excess, which depends on the transfer count. That excess is reported above and is not sealed.

The relative-risk p-values were tested against a Wald test on the log scale, the usual default for a ratio with a published interval. Neither matched, and a different test (for example an exact conditional test on the event counts) cannot be checked because the event counts by period and cohort are not printed in the cached text. The 70% reduction in the abstract is arithmetic on the printed ratio (1 minus 0.30). The Discussion attributes the 70% figure to the dose-optimization study alone, while the printed ratio pools the dose-optimization and extension periods; the two statements describe different populations, and that difference is noted rather than tested.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 and Table 2 blocks in the cached full text and the arithmetic in the text that reproduces from those tables. It does not cover the four Extended Data tables, which are not present in the cached full text and were not downloaded. Supplementary Table 1 (laboratory exclusion thresholds) was not retrieved. The figure images, including the PK and MDE figures, were not read. The trial registry records were not compared with the publication. The publication carries two Crossref correction notices (2024-04-22 and 2024-06-06), recorded in the prior-scrutiny field; this audit did not evaluate what the corrections changed.

The sealed checks establish internal consistency of the printed block counts and percentages. They do not establish the accuracy of the underlying trial data. The unsealed items above are reported as inconclusive, not as clean. The relative-risk and receiving-count items would need the event counts by period and cohort and the list of regimen changes to be resolved. The verdict is REPRODUCED_CLEAN for the five sealed blocks, with those named exceptions.
