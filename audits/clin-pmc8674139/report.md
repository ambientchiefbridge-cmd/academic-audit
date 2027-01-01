# Audit Report: Efficacy and safety of avapritinib in advanced systemic mastocytosis: interim analysis of the phase 2 PATHFINDER trial.

- Work ID: `clin-pmc8674139`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-021-01539-8`
- PMCID: `PMC8674139`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

This is a prespecified interim analysis of the single-arm phase 2 PATHFINDER trial (NCT03580655) of avapritinib 200 mg once daily in advanced systemic mastocytosis. The safety population is 62 patients; the interim efficacy population is 32 response-evaluable patients in cohort 1. The canonical source is the PMC JATS full text of the article (PMC8674139), published in Nature Medicine in 2021. The registry records for NCT02561988 and NCT03580655 were cached, and the registration identifiers are listed in the bundle metadata. The full text was parsed from the cached JATS XML. Extended Data figures and supplementary files were not part of the retrieved full text and were not read.

## Audited Claims & Verbatim Quotes

The audited claims are the primary endpoint (confirmed overall response rate of 75%, 24 of 32, 95% CI 57-89, P = 1.6 x 10^-9), the bone marrow, tryptase and VAF reduction percentages in the abstract and results, the grade 3 or higher adverse event percentages in the abstract, and every count and percentage printed in Tables 1, 2 and 3. Sealed quotes are the Table 1 subtype and ECOG rows, the safety population header, and the Table 2 best-response rows for the full efficacy population. The text sentence on discontinuation is quoted in the unsealed list below.

Verbatim quote, Table 1 (safety population, n = 62): "AdvSM subtype as per central assessment, n (%) ASM 9 (15) 2 (6) SM-AHN 43 (69) 26 (81) MCL 10 (16) 4 (13)".

Verbatim quote, Table 2 (all AdvSM, n = 32): "CRh 6 (19) 1 (50) 5 (19) 0 3 (13) 3 (33) 3 (18) 3 (20) PR 10 (31) 1 (50) 8 (31) 1 (25) 7 (30) 3 (33) 5 (29) 5 (33) CI 8 (25) 0 8 (31) 0 7 (30) 1 (11) 6 (35) 2 (13)".

Verbatim quote, results text: "Among 32 patients in the interim analysis efficacy population (median follow-up of 10.4 months), the confirmed ORR (CR/CRh/PR/CI; primary endpoint) was 75% (n = 24, 95% confidence interval, 57–89, P = 1.6 × 10-9), with six patients (19%) achieving CRh."

## Deterministic Forensic Verification

Three contingency checks were sealed, all passing: the safety-population AdvSM subtype row (9, 43 and 10 of 62, printed 15%, 69% and 16%), the safety-population ECOG row (43 and 19 of 62, printed 69% and 31%), and the all-AdvSM best-response rows for CRh, PR and CI (6, 10 and 8 of 32, printed 19%, 31% and 25%). Together they cover eight printed percentages, and every one reproduces at integer precision.

Beyond the sealed checks, every count and percentage pair printed in the three tables was recomputed by script, not by memory. Table 1 has 32 pairs (16 in the safety population, 16 in the efficacy population). Table 2 has 50 pairs across the eight columns. Table 3 has 60 pairs at the safety denominator of 62. In total, 142 pairs were run and 142 reproduce at the printed decimals. The 142 figure is the recomputation count, not the sealed count.

The subgroup columns of Table 2 add to the all-AdvSM column for every response row: for example CRh 1 + 5 + 0 = 6, PR 1 + 8 + 1 = 10, CI 0 + 8 + 0 = 8, SD 0 + 2 + 2 = 4, PD 0 + 0 + 1 = 1 and NE 0 + 3 + 0 = 3, with column totals 2, 26 and 4 matching the ASM, SM-AHN and MCL headers (all derived by addition). The prior-therapy columns (23 + 9) and the prior-midostaurin columns (17 + 15) also total 32. The ORR row (24) equals CRh + PR + CI in the all-AdvSM column (6 + 10 + 8, derived), and the subtype ORR counts 2 + 21 + 1 also total 24. Table 1 subtype counts sum to 62 and 32, matching both headers.

The 95% confidence intervals were recomputed from the exact binomial (Clopper-Pearson) method, which the methods section names. All ten printed intervals in Table 2 and the two intervals in the text (44-90 and 52-96 for 12/17 and 12/15) reproduce when the exact limits are rounded to integers. These are recomputations, and no kernel mode for a single-rate exact interval was run.

The primary P value of 1.6 x 10^-9 reproduces as a one-sided one-sample normal approximation of 24/32 against the 28% comparator: z = 5.92 (derived), one-sided p = 1.6 x 10^-9 (derived). The two-sided value for the same test is 3.2 x 10^-9 (derived), and an exact one-sided binomial test gives 4.7 x 10^-8 (derived). Each variant is below the interim threshold of one-sided P < 0.00625 stated in the methods, so the decision does not change. The test is not named in the paper, so the P value is not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Rounding sensitivity was computed for each sealed cell. The printed integer percentage has a half-unit tolerance of 0.5 percentage points. For the 6, 10 and 8 of 32 cells, the exact values are 18.75%, 31.25% and 25.00% (derived), each within 0.5 points of its printed integer (19, 31 and 25). For the 9, 10, 43 and 19 of 62 cells, the exact values are 14.52%, 16.13%, 69.35% and 30.65% (derived), each within 0.5 points of its printed integer (15, 16, 69 and 31). The bounds were computed, not asserted.

The one printed percentage that does not reproduce is in the safety discontinuation sentence, described in the unsealed list below. Its count is printed as a word, so no sealed check can bind it. The percentage alone can be tested: with a denominator of 62, 5% is consistent with three patients (3/62 = 4.84%, derived) and not with two (2/62 = 3.23%, derived). The kernel therefore does not fail on the percentage alone, and a sealed check would need the count as a digit.

Denominator alternatives were tested on the same paragraph. The sentence "In total, six patients (10%) experienced AEs leading to permanent treatment discontinuation" requires a denominator between 58 and 63 (derived, from 6/n in [9.5%, 10.5%)). The figure of 5% for two patients requires a denominator between 37 and 44 (derived, from 2/n in [4.5%, 5.5%)). No single denominator satisfies both, so a smaller denominator does not explain the sentence.

## Falsification Checks & Alternative Explanations

Alternative denominators were checked for the sealed checks. The subtype and ECOG rows use the printed safety population of 62; no other printed denominator reproduces them. The best-response rows use the printed all-AdvSM n of 32. The interim denominators are stated in the text, so no hidden subgroup denominator is suggested.

Table 3 rows are overlapping adverse-event categories, not a partition, so they were not summed. Each percentage was checked against n = 62 and all reproduce. The Table 1 safety and efficacy blocks reproduce individually. The efficacy-population sex, ECOG and subtype values reproduce at n = 32 (for example 18/32 = 56.25%, printed 56).

The sealed best-response check covers the CRh, PR and CI rows of the all-AdvSM column only. The SD, PD and NE rows of that column, and the subtype and prior-therapy columns, were recomputed within the 142-pair count and reproduce, but they were not sealed as separate checks.

The unsealed discrepancy in the safety text is the sentence "Two (5%) patients discontinued due to a treatment-related serious AE (subdural hematoma and bleeding propensity with subcutaneous hematoma)". The count is printed as a word and the percentage is printed as 5%. With the safety denominator of 62, the count would be 3.23% (derived). A denominator of 40 to 44 gives 5% for two patients, but the same paragraph gives 10% for six patients, which requires a denominator of 58 to 63 (derived). The numbers cannot share one denominator. The discrepancy is therefore reported here. It was not sealed because the word "Two" cannot be bound to a numeric input.

Other printed claims reproduce: 52 (84%) of 62 patients still on treatment (52/62 = 83.9%, derived), the 10 discontinuations implied by 62 minus 52 (6 adverse events, 3 progression and 1 consent withdrawal, summing to 10, derived), and the 1.6% intracranial bleeding rate (1/62, derived). The text percentage of 12/17 (71%) and 12/15 (80%) for the baseline S/A/R subgroups reproduces, and the counts match Table 1 (17 and 15 in the efficacy population).

Unsealed items, listed with their reasons: (1) the discontinuation sentence above, because its count is printed as a word; (2) the primary P value, because the test is not named in the paper; (3) the ten Table 2 confidence intervals and the two text intervals, because no kernel mode tests a single-rate exact interval, although they reproduce; (4) the Table 3 percentages, because the categories overlap and only the percentages were tested, although all reproduce at n = 62.

## Limitations & Scope of Verdict

The verdict covers the text, the three tables and the confidence intervals in the cached full text. Extended Data figures and supplementary tables were not read, so the dose-interruption, dose-reduction, spleen-volume and marrow-response percentages that rely only on figures are untested. The percentages that appear only in Extended Data (for example 83% of pleural effusions and 79% of splenomegaly resolved) were not checked.

The primary P value reproduces under a one-sided normal approximation. The paper does not name the test, so no kernel check was sealed for it. Kaplan-Meier estimates (progression-free and overall survival) were not recomputed because the risk sets are not printed.

The verdict is REPRODUCED_CLEAN for the three sealed checks. It does not cover the unsealed discontinuation sentence, which is a printed discrepancy that could not be bound. Nothing in the verdict depends on that sentence for the response rates, the confidence intervals or the baseline tables.
