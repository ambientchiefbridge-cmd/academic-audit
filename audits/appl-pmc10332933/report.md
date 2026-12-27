# Audit Report: Payer reimbursement practices and incentives for improving interpretation of germline genetic testing.

- Work ID: `appl-pmc10332933`
- Track: `applied-econ`
- DOI: `10.1093/jlb/lsad020`
- PMCID: `PMC10332933`
- Journal: Journal of law and the biosciences

## Target Work & Canonical Source Anchors

The target is a 2023 policy article in the Journal of Law and the Biosciences by Deverka, Geary, Mathews, Cohen and Cook-Deegan. The canonical source is the JATS XML full text of the article, `pmc_pmc10332933` (`jats_xml`), retrieved from the NCBI E-utilities endpoint for PMC ID 10332933 (SHA-256: `dfd8ef318c083b887825883a769f71b6997b97d87ac1eea76e708533dc312013`). The article is a narrative policy analysis. It contains two tables: Table 1 gives billing characteristics for hereditary breast and ovarian cancer (HBOC) and Lynch syndrome multi-gene panels from 11 laboratories, and Table 2 gives coverage determinations from 14 health plans. The Supplemental Methods were not retrieved. The companion study (Cook-Deegan et al.), whose 33-company figures the article reports, was not retrieved, so its underlying counts are not available here.

## Audited Claims & Verbatim Quotes

Section 3 states that the companion study "showed that of 33 companies that have MGPT for hereditary breast and ovarian cancer (HBOC) or Lynch syndrome, 27 per cent share no data with ClinVar, and an additional 51 per cent have not shared variants of at least one gene included on their MGPTs." The two percentages are the audited claims. The denominator, 33, is printed in the same sentence. Section 10 prints "up to 100 per cent", which is used only as the constant 100 that converts a printed percentage into a proportion.

The coding and utilization text states that three companies billed the CPT 81432 code ("($679)") and five used the CPT 81162 code ("($1825)"), and that the estimated average amount billed by each laboratory "ranged from $679 to $8589". These statements are compared with Table 1 below. Table 1 is captioned as covering 11 companies with available CPT code data.

## Deterministic Forensic Verification

Two percentage rows from the Section 3 sentence were run with GRIM, using the percentage as a proportion, two decimals, items per score 1, and a 0 to 1 scale, with n = 33 taken from the same sentence. Two checks were sealed. The 27 per cent row passes: 9 of 33 is 27.27 per cent, which prints as 27. The 51 per cent row fails: no whole count of companies out of 33 gives a value that prints as 51 per cent at whole-percent precision. Count 16 gives 48.48 per cent and count 17 gives 51.52 per cent. The failing check is `chk-grim-51pct-of-33` (ARITHMETIC_IMPOSSIBILITY). The article's overall result is FINDING_CONFIRMED on that single check.

Text-against-table agreements were checked by hand and are not recomputations. The text's "three companies" using CPT 81432 matches the three Table 1 rows with a non-zero 81432 count (LabCorp, ARUP and Blueprint). The text's "five" using CPT 81162 matches the five rows with a non-zero count (Prevention Genetics 6, LabCorp 3, Ambry 4, GeneDx 3, University of Washington 1). The text's "ranged from 1 to 12" unique codes matches Table 1 (1.0 for Blueprint, 11.9 for Prevention Genetics). The text's "$679 to $8589" matches the HBOC cost column (679.05 for Blueprint, 8,589.17 for Prevention Genetics). None of these is a percentage or statistic that a kernel check can recompute.

Not sealed: the text gives $1117.98 as the Medicare payment for CPT 81432, while Table 1 gives $1,117.98 as ARUP's average HBOC cost, and the text ties the $679 figure to the three CPT 81432 users. The article does not state whether the company averages and the Medicare rate are the same quantity, so no matched comparison applies. The other numbers in the text (for example 16 per cent of genes, 25 to 80 per cent, 45 to 88 per cent, $4 million to $288 million, $118 million, $1824.88 and $584.23) have no printed denominator or table counterpart, so no kernel check applies to them. Table 2 covered lives have no printed total or percentage, so they were not recomputed. In all, 2 percentage rows were run and both were sealed; 4 text-table agreements were checked by hand.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed 51 per cent is entered as the proportion 0.51, with n = 33 printed in the sentence. The rounding interval for a value printed as 51 at whole-percent precision is [50.5, 51.5). On 33 companies, that interval corresponds to counts in [16.665, 16.995]. No integer lies in it. The nearest count is 17, which gives 51.52 per cent. Under standard rounding, 17 of 33 prints as 52. The printed 51 is therefore one percentage point below the value that the printed denominator implies under standard rounding.

Sensitivity: the value 51.52 would print as 51 only under truncation rather than rounding. The article states no rounding convention, so this alternative was recorded and does not clear the check. A different denominator would also change the result. A denominator of 37 fits both printed percentages (10 of 37 is 27.03 per cent and 19 of 37 is 51.35 per cent), but the same sentence prints 33, so 37 is not used. The values in this section are derived from the printed 33 and 51 per cent; the 17-company count is derived; no value was read off a figure image.

The 27 per cent row is unaffected: 9 of 33 gives 27.27 per cent. If the implied 17 companies is correct, the two shares together would cover 26 of 33 companies (78.8 per cent), but the article does not print that total, so the combined share is not checked.

## Falsification Checks & Alternative Explanations

For the failing 51 per cent check, the falsification fields are as follows. Items per score is 1 because each company is counted as sharing or not sharing variants for a gene group. The items quote is the printed category sentence. No weighting is described for the 33 companies, and the article prints no missing-data or exclusion count for this sentence. Because the companion study was not retrieved, the possibility that its own tables use a different denominator or a different rounding convention cannot be tested here. The truncation and denominator-37 alternatives are reported above. Truncating to whole percents would reproduce both printed figures on 33 companies (27.27 to 27 and 51.52 to 51), so it is the most likely source of the gap, but the article does not state that it truncates. The denominator 37 also fits both figures but contradicts the printed 33.

The 27 per cent check is a passing GRIM check at two decimals. It is recorded as consistent with the printed denominator of 33 (9 companies). It is a single-row check on one printed percentage and is not offered as independent confirmation of the article's other figures.

Alternative explanations that the article does not rule out are the companion study using an exclusion that the article does not describe, and the 51 per cent figure using a different base (for example companies with at least one panel) while the sentence prints 33. Neither can be tested from this article alone. They are recorded as untested rather than cleared.

## Limitations & Scope of Verdict

This audit covers the article's cached JATS XML text and its two tables. It does not cover the Supplemental Methods, the companion study's underlying counts, the ClinVar sharing data, the Medicare payment schedule, or the policy recommendations. The verdict is FINDING_CONFIRMED on one sealed GRIM check: the printed 51 per cent share of 33 companies does not reproduce at whole-percent precision. The finding is minor (tier 3, rounding scale) and does not affect the headline conclusion. Checks sealed: 2 (1 passing, 1 failing). Rows run: 2 percentage rows and 4 text-table agreements checked by hand. Rows not sealed: Table 2 coverage counts, the Table 1 Medicare-rate comparison, and the Supplemental Methods.
