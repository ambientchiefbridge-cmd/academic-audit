# Audit Report: Enrichment of Targetable Mutations in the Relapsed Neuroblastoma Genome.

- Work ID: `clin-pmc5172533`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pgen.1006501`
- PMCID: `PMC5172533`
- Journal: PLoS genetics

## Target Work & Canonical Source Anchors

The target is a retrospective cohort study of targeted panel sequencing (FoundationOne or FoundationOne Heme) in neuroblastoma tumors. The Results report 151 samples from 138 patients: 44 at diagnosis, 42 after treatment (36 at definitive surgery and 6 refractory or delayed), 59 at relapse and 6 of unknown time point. Nine patients had serial samples, giving 13 samples. Of the 151 samples, 118 were high risk, 23 intermediate risk, 8 low risk and 2 unclassified. Platform counts are 63 FoundationOne and 88 FoundationOne Heme, which sum to 151.

The canonical source is the PubMed Central full-text JATS XML, sha256 `319fea1d252eb1b99c446bff0c7a3d802993b00065adb0584a306a8803d4edc0`. Two ClinicalTrials.gov JSON records were cached (NCT02546453 and NCT02780128). They are not used in any check in this bundle. The supplementary tables S1 to S6 were not retrieved.

## Audited Claims & Verbatim Quotes

The Results state that 15 patients received targeted therapy and that "13 had reported outcomes". The following outcome groups follow: one ongoing complete response, two ongoing stable disease, two stable disease followed by progressive disease, and "the remaining nine" with progressive disease. The four groups are 1, 2, 2 and 9 patients, which sum to 14.

Other quoted Results values were checked against their printed counts: ALK suspected driver variants 3/43 (7.0%), 7/41 (17%) and 11/54 (20%); the text percentages 66% and 80% for any suspected driver variant, 41% and 58% for potentially actionable variants, and the Fisher P values 0.17 and 0.11 that accompany them; and the MAPK comparison 5 versus 15 with P = 0.076.

## Deterministic Forensic Verification

Sealed: one check, `chk-01` (`supplement_conservation`, mode `denominator_conservation`). Main text n = 13; supplement subgroup counts 1, 2, 2, 9; declared missing or excluded = 0. The subgroup sum is 14, which is 1 more than 13. Verdict: SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY, tier2.

Count sums run: 8 (44+42+59+6 = 151; 36+6 = 42; 118+23+8+2 = 151; 63+88 = 151; 46+17 = 63; 24+64 = 88; 2+7 = 9; and 1+2+2+9 = 14 against 13). Seven close exactly. One does not close, and it is the sealed check.

Percentages run: 7 (three ALK values with printed counts, four text values on implied denominators). All 7 reproduce at printed precision: 3/43 = 6.98 (printed 7.0), 7/41 = 17.07 (17), 11/54 = 20.37 (20), 29/44 = 65.91 (66), 47/59 = 79.66 (80), 18/44 = 40.91 (41), 34/59 = 57.63 (58).

Fisher tests run: 3 printed P values. For any suspected driver (29/44 vs 47/59) P = 0.1736 (printed 0.17). For potentially actionable variants (18/44 vs 34/59) P = 0.1129 (printed 0.11). For the MAPK comparison, 5/44 vs 15/59 gives P = 0.0842, and 5/43 vs 15/54 gives P = 0.0760 (printed 0.076). The denominators 43 and 54 are the ones the paper prints for ALK at diagnosis and relapse. The paper states no denominator for the MAPK comparison and compares unique patients with tumors, so the printed P is consistent with a per-patient count and is not sealed.

Sign-type tests: 2 printed values. An exact two-sided binomial test gives P = 0.0062 for 41 of 60 genes and P = 0.0078 for 8 of 8 amplified genes. The paper does not name the test, so these are listed as inconclusive.

Welch t-test P values: 4 printed values (P = 5.49x10-6, 0.0058, 0.038, 0.048) and one averages-only comparison (0.25). Per-sample values and standard deviations are not printed, so none can be recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mismatch is 14 minus 13, a difference of 1. Reducing either "two" group by one (2 to 1), or the final group from 9 to 8, makes the four groups sum to 13. The printed values are not rounded, so the rounding bound is zero. The verdict would not change if any one of these single-digit readings were the printed value, because the discrepancy is in the group count itself.

## Falsification Checks & Alternative Explanations

- Supplementary file: the S1 Table outcome column (`Response.FM.Based.Therapy`) was not retrieved, so the group counts could not be checked against per-patient rows.
- Missing outcomes: the text states 15 treated and 13 with reported outcomes. That difference is 2 and does not reduce 14 listed patients to 13.
- Overlapping groups: if the two patients with stable disease followed by progressive disease were also counted in the progressive disease group, the distinct total would be 13. The text describes the final group as "the remaining nine", which excludes that overlap. The overlap is therefore not a stated basis and is not accepted as an explanation.
- Denominator alternative for the MAPK comparison: 5/43 vs 15/54 reproduces P = 0.0760. That denominator is not stated for this comparison, so the comparison is listed as inconclusive and not sealed.
- Treated samples: the Methods state that 130 of 151 had received some therapy "at the time the samples were analyzed", while 44 were biopsied before treatment, which leaves 107. Analysis can be later than the biopsy, so the counts need not conflict and the item is not sealed.

## Limitations & Scope of Verdict

The verdict covers one count mismatch in the Results text. The sealed check does not test variant frequencies, the Welch tests or the supplementary tables. The headline impact is recorded as does_not_affect_headline because the mismatch concerns outcome group sizes and not the mutation frequencies that the title and abstract report. Items not sealed: the MAPK Fisher comparison, the two sign-type values, the Welch values and averages, the ALK patient percentage with an unstated denominator, the bar-chart counts in Figures 1 and 2, and Tables 1 and S1 to S6, which were not checked against per-patient records.
