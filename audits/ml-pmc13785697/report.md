# Audit Report: Ancestry-specific effects of apolipoprotein E on Alzheimer's disease endophenotypes

- Work ID: `ml-pmc13785697`
- Track: `ml-compbio`
- DOI: `10.1002/alz.71987`
- PMCID: `PMC13785697`
- Journal: Alzheimer's & Dementia

## Target Work & Canonical Source Anchors

- `pmc_pmc13785697` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13785697&retmode=xml` (SHA-256 recorded in `source_snapshot.json`)

The paper analyses 2,733 participants of the Health and Aging Brain Study, Health Disparities cohort (HABS-HD), grouped by genetically inferred ancestry into EUR-like (1,138), AFR-like (642) and AMR-like (953) groups. Its main analyses are regressions of APOE carrier status on cognition, plasma biomarkers and brain morphometry. The audit tested only the printed counts, percentages and group sizes in the Results text and in Table 1. Supplementary tables and figures were not retrieved, and the analysis code and data were not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the cohort size and ancestry-group shares in the Results text, the counts and percentages in the four categorical blocks of Table 1, and the APOE carrier frequencies in the Results text.

- Cohort and ancestry groups: "The final cohort comprised 2,733 participants (mean age 67 years; 61% female) spanning the cognitive spectrum across three genetically inferred population groups: 1,138 EUR-like (41.64%), 642 AFR-like (23.48%), and 953 AMR-like (34.86%) participants (Table 1, Figure 1)."
- Table 1, race/ethnicity: White 1097 (96), 0 (0), 17 (1.8); Black 3 (0.3), 635 (99), 0 (0); Hispanic 38 (3.3), 7 (1.1), 936 (98).
- Table 1, cognitive status: Unimpaired 917 (81), 377 (59), 676 (71); MCI 157 (14), 217 (34), 207 (22); Dementia 64 (5.6), 48 (7.5), 70 (7.3).
- Table 1, APOE genotype: e3/e3 656 (58), 286 (45), 717 (75); e2+ 143 (13), 88 (14), 60 (6.3); e4+ 339 (30), 268 (42), 176 (18).
- Table 1, male sex: 493 (43), 248 (39), 329 (35).
- APOE carrier frequency in the text: "highest in AFR-like (42%), followed by EUR-like (30%) and AMR-like (18%) participants."

## Deterministic Forensic Verification

Rows run through the kernel: 5. Rows sealed: 5. Of these, four are substantive reproductions and one is a discrepancy.

Sealed checks:

- `chk-race-block-counts-percent`, `chk-cog-block-counts-percent`, `chk-apoe-block-counts-percent` (contingency). Each block is one check covering all nine cells. Each column of counts sums to its printed group size (derived: 1,138, 642 and 953), and every printed percentage equals its count over the group size, rounded to the printed decimals. All nine cells of each block passed.
- `chk-male-sex-counts-percent` (contingency). The three male counts divided by their group sizes give 43.32, 38.63 and 34.52 percent (derived), which round to the printed 43, 39 and 35. All three passed.
- `chk-ancestry-group-share-text` (contingency, FINDING_CONFIRMED candidate, confirmed by the kernel as CONTINGENCY_MARGIN_IMPOSSIBILITY). The three group sizes sum to the printed cohort of 2,733. The printed shares 41.64 and 23.48 and 34.86 percent are tested against the exact values 41.6392, 23.4907 and 34.8701 percent (derived). The first passes. The second and third miss by one unit in the second decimal. The three printed shares sum to 99.98 percent; the exact shares sum to 100.00 percent (derived).

Benign alternatives, rerun before sealing the discrepancy:

- Another denominator. Over 2,734 participants, 642 (23.48) and 953 (34.86) reproduce, but 1,138 gives 41.62 rather than 41.64 (derived). No single denominator reproduces all three printed shares.
- Truncation instead of rounding. Truncation gives 41.63 for 1,138 and 34.87 for 953 (derived), so it does not reproduce the printed values either.
- Whole counts over 2,733. No whole count gives 23.48: 641 gives 23.45 and 642 gives 23.49 (derived). No whole count gives 34.86: 952 gives 34.83 and 953 gives 34.87 (derived). The printed shares therefore cannot be a whole-count proportion of the printed cohort at two decimals.

Rows near a rounding threshold, all reproduced: AFR-like Hispanic 1.1 (derived 1.09); EUR-like Black 0.3 (derived 0.26); AMR-like White 1.8 (derived 1.78); AFR-like Dementia 7.5 (derived 7.48); AMR-like Dementia 7.3 (derived 7.34); AMR-like e4+ 18 (derived 18.47); AMR-like male 35 (derived 34.52).

Untested rows, with reasons: continuous means and SDs in Table 1, because candidate values are not constrained by the printed precision and the table does not print an overall value in the same row; Table 1 p-values, because the test statistics are not printed; and the APOE effect ratio (0.68 against 0.28, about 2.43 derived, described as approximately 2.5-fold), because the coefficients are model estimates with containment-only intervals.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The discrepancy is confined to the two printed shares in the Results text. The diagram shows the cohort partition whose group sizes sum to 2,733 and the one printed share that reproduces. If the two printed shares were replaced by their exact values, 23.49 and 34.87 percent, the printed shares would sum to 100.00 percent and each would match its exact value. Those replacements are not confirmed by the paper; the audit reports the printed values as published. The impact on the analysis is limited as far as the printed material shows: these shares are descriptive, and the group sizes they rest on are internally consistent (derived sum 2,733). The regression results were not tested, so no statement is made about them.

Sensitivity is bounded by rounding. The exact share for 41.64 percent differs from its printed value by 0.0008 percentage points (derived), inside the half-unit tolerance of 0.005. The exact shares for 23.48 and 34.86 percent differ by 0.0107 and 0.0101 percentage points (derived), outside it. Those two cells are the only failing rows.

## Falsification Checks & Alternative Explanations

- Alternative: the authors used a different cohort total for the shares. Over 2,734 the EUR-like share fails, so one common alternative denominator does not explain all three printed shares.
- Alternative: the shares were rounded from a different intermediate. The printed group sizes are integers, so no intermediate value is available to test.
- Alternative: the text and the table use different group definitions. The group sizes in the text and Table 1 headers agree (1,138, 642 and 953).
- Alternative: the APOE carrier frequencies in the Results text (42, 30 and 18 percent) reflect the Table 1 APOE block, which reproduces to the printed integers (derived 41.7, 29.8 and 18.5 percent). They are consistent.

## Limitations & Scope of Verdict

The verdict is limited to the sealed checks. It does not cover the regression coefficients, confidence intervals or model specifications, which were not recomputable from printed summaries, and it does not cover the supplementary tables (not retrieved). The one discrepancy is a rounding-level difference in two descriptive shares. It is sealed as a tier 3 rounding finding and is recorded as not affecting the paper's headline results. The count of checks is 5 sealed, of which 4 reproduced and 1 is a discrepancy.
