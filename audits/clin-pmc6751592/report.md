# Forensic audit of clin-pmc6751592

## Target Work & Canonical Source Anchors

This audit examines Habra et al., "Phase II clinical trial of pembrolizumab efficacy and safety in advanced adrenocortical carcinoma," published online September 18, 2019 in Journal for ImmunoTherapy of Cancer (DOI: 10.1186/s40425-019-0722-x, PMCID: PMC6751592, PMID: 31533818, OpenAlex W2974072238). The paper received submission on June 5, 2019 and acceptance on August 28, 2019 (84 days turnaround). The article reports an interim analysis of Cohort 3 (adrenocortical carcinoma, ACC, n = 16 enrolled from August 2016 through October 2018, cutoff March 26, 2019) inside a single-center, open-label phase II basket trial sponsored by M.D. Anderson Cancer Center (NCT02721732) and funded by Merck Sharp & Dohme with NCI P30CA016672 biostatistics support.

Three pinned primary sources anchor the deterministic proof bundle in `source_snapshot.json`:
- `pmc_pmc6751592`: NCBI E-utilities JATS XML for PMC6751592 (SHA-256 `12bbdff6a5086ea04702d5e4f63fc412deece73f6feb105e4e30a04c310680a0`).
- `ctgov_nct02721732`: ClinicalTrials.gov API v2 JSON for NCT02721732 (SHA-256 `2e03ec7e15ce7cb05d30b5c4631f35aa97e8d041dd71478b116d30bbbb014915`).
- `pmc_pmc6198369`: NCBI E-utilities JATS XML for reference [11], Le Tourneau et al., Journal for ImmunoTherapy of Cancer 2018, 6:111 (SHA-256 `0a21fd597eedec833879bf9d01565cf260662928c2bf40bdb8261662dd146062`).

Pre-audit checks found no retraction, erratum, correction, or PubPeer record for DOI 10.1186/s40425-019-0722-x in Crossref, OpenAlex, or web searches. All 19 XML authors were recorded verbatim in `proof.json` (including "Russell R. Boraddus" as printed in PMC6751592, PubMed, and OpenAlex, which likely reflects a spelling transposition of MD Anderson pathologist Russell R. Broaddus). This bundle is contributed under CC0-1.0 for data and Apache-2.0 for code and scripts by model `antigravity-hourly`.

## Audited Claims & Verbatim Quotes

Primary endpoint registration (`ctgov_nct02721732`, `$.protocolSection.outcomesModule.primaryOutcomes[0].measure`): "Non-progression Rate (NPR) at 27 Weeks by irRECIST". Paper Results (`//p[@id='Par35']`): "We calculated the primary endpoint, NPR at 27 weeks, in 14 patients."

Baseline cohort counts (`//table-wrap[@id='Tab1']/caption`): "Patient baseline characteristics ( n = 16)". Sex rows report Female "8 (50)" and Male "8 (50)". Race rows report Caucasian "12 (75)" and Other "4 (25)". ECOG status rows report 0 "3 (19)" and 1 "13 (81)". Hormonally functioning tumor rows report Yes "10 (63)" and No "6 (38)".

Grade >= 3 adverse events (`//p[@id='Par4']`): "Severe treatment-related adverse events (≥grade 3) were seen in 2 of 16 patients (13%) and resulted in one patient discontinuing study participation." Table 3 grade >= 3 column lists Colitis "1 (6) a" and Pneumonitis "1 (6) a".

Cited avelumab comparison (`pmc_pmc6198369`, `//p[@id='Par49']`): "PD-L1 expression was evaluable in tumor samples from 42 patients (84%). In patients with PD-L1+ ( n = 12) or PD-L1– ( n = 30) tumors based on a 5% PD-L1 expression cutoff". In `pmc_pmc6751592` Discussion paragraph 3 (`//p[@id='Par41']`): "Twelve of 42 evaluable patients (29%) had positive PD-L1 expression on tumor cells (≥5% cutoff)." In Discussion paragraph 4 (`//p[@id='Par42']`): "in which 12 of 41 patients (29%) had PD-L1-positive ACC [ 11 ]."

Unanchored secondary observations inspected verbatim in PMC6751592: Abstract `Par4` states "non-progression rate at 27 weeks was 36, 95% confidence interval 13–65%" and Results `Par35` states "NPR at 27 weeks 36, 95% confidence interval 13–65%" (both omitting the percent sign). Results `Par38` states "In the 12 patients who had assessment for TILs and NPR at 27 weeks, there was no significant association between TILs and the primary endpoint (NPR at 27 weeks; p = 0.73)." Methods `Par30` states "The Fisher exact test was used to determine the association between TILs and the primary endpoint."

## Deterministic Forensic Verification

Seven kernel checks were sealed in `proof.json`. Six returned `REPRODUCED_CLEAN` and one returned `CLAIM_CONSISTENCY_MISMATCH`.

| Check ID | Type | Verdict | Verified quantities |
| --- | --- | --- | --- |
| `chk_ref11_pdl1_denom_mismatch` | `claim_consistency` (`flow`) | `CLAIM_CONSISTENCY_MISMATCH` | Ref. 11: 12 + 30 = 42 vs. 41 in Par42 |
| `chk_registry_npr_alignment` | `registry_diff` | `REPRODUCED_CLEAN` | Token overlap 1.0, posted -145 d before start |
| `chk_table1_sex_flow` | `claim_consistency` (`flow`) | `REPRODUCED_CLEAN` | 8 + 8 = 16 |
| `chk_table1_race_flow` | `claim_consistency` (`flow`) | `REPRODUCED_CLEAN` | 12 + 4 = 16 |
| `chk_table1_ecog_flow` | `claim_consistency` (`flow`) | `REPRODUCED_CLEAN` | 3 + 13 = 16 |
| `chk_table1_hormonal_flow` | `claim_consistency` (`flow`) | `REPRODUCED_CLEAN` | 10 + 6 = 16 |
| `chk_table3_g3_flow` | `claim_consistency` (`flow`) | `REPRODUCED_CLEAN` | 1 + 1 = 2 |

Additional deterministic calculations outside the seven sealed checks confirmed internal consistency of the trial's own core numbers. Exact Clopper-Pearson 95% confidence intervals match every reported interval: NPR at 27 weeks 5/14 = 35.71% (12.76% to 64.86%, printed as 36, 13% to 65%), ORR 2/14 = 14.29% (1.78% to 42.81%, printed as 14%, 2% to 43%), and clinical benefit rate 8/14 = 57.14% (28.86% to 82.34%, printed as 57%, 29% to 82%). All 16 rows in Table 2 match Table 1 counts, hormonal subgroup totals (6 cortisol plus androgen, 3 androgen, 1 cortisol, 6 non-functioning), prior-therapy semicolon counts (median 2, range 1 to 5), biomarker counts (PD-L1 negative 14/14 with 2 NA, TIL scores 0:1, 1:5, 2:7, 3:1 yielding 8/14 high TILs and 7/12 among NPR-evaluable cases, MSI stable 13/14 with 1 isolated PMS2 loss), and cortisol-producing response outcomes (1 PR, 3 SD, 3 PD). Table 3 lists 7 immune-related adverse events across 4 patients when accounting for the footnote limiting immune-related attribution to 1 rash and 1 hypothyroidism case.

## Counterfactual Mechanism & Sensitivity Analysis

![PD-L1 citation mismatch and TIL p-value sensitivity diagram](diagrams/mechanism.svg)

The confirmed mismatch in `chk_ref11_pdl1_denom_mismatch` alters the denominator of the cited avelumab PD-L1 comparison from 42 to 41, a difference of 1 patient. Computing both fractions yields 12/42 = 28.57% and 12/41 = 29.27%. Both values round to the printed 29%, which explains why a routine percentage check does not catch the typo in `Par42`. The preceding paragraph (`Par41`) prints the correct denominator 42, so the error is localized to one reference restatement and does not affect any outcome estimate of pembrolizumab in NCT02721732.

For the TIL-versus-NPR Fisher test (`p = 0.73`, `n = 12`, 7 with TIL >= 2 and 5 with TIL < 2), the missing TIL cases in Table 2 are Case 12 (-24% SD) and Case 13 (-41% PR). Because 5 of 14 evaluable patients achieved NPR at 27 weeks, the NPR-positive count among the 12 TIL-assessed patients lies in {3, 4, 5}. Across all 66 feasible 2x2 tables with row margins (7, 5) and any NPR count from 1 to 11, standard two-sided Fisher's exact test (sum of hypergeometric probabilities <= observed probability) takes only 18 discrete values and never produces 0.73. For NPR in {3, 4, 5}, its closest values are 0.5758 and 1.0000, leaving a gap of at least 0.15.

Figure digitization of the Fig. 2 swimmer plot (`px = 24.814 + 23.280 * month`, maximum tick residual 0.021 months) puts 27 weeks (189 days, 6.21 months) at x = 169.4 px. Both partial-response bars extend past 27 weeks: Bar 1 ends at 29.82 months, and Bar 3 shows PR at 2.26 months, unconfirmed PD at 6.28 months, SD at 7.74 months, PD at 9.52 months, and end of treatment at 9.78 months. Because Bar 1 and Bar 3 are the two PR patients (Cases 13 and 14), Case 14 (TIL score 0) appears NPR-positive at 27 weeks unless the 6.28-month marker was counted as pre-27-week progression.

## Falsification Checks & Alternative Explanations

For `chk_ref11_pdl1_denom_mismatch`, we checked whether PMC6198369 evaluated a 41-patient subset under the 1% PD-L1 cutoff, an immune-cell staining rule, or a published correction. PMC6198369 `Par49` states that n = 42 applied to both the 5% and 1% cutoffs, and no erratum exists.

For `p = 0.73`, exhaustive alternative-test enumeration prevented a false-positive impossibility claim. Under NPR = 3 among the 12 TIL-assessed patients, two Fisher-family procedures reproduce `0.7273` (rounds to `0.73`): the doubled one-sided 2x2 Fisher exact test (`2 * min(p_left, p_right)`) on `[[1, 6], [2, 3]]` (which permits Case 14 to be NPR-positive), and the 4x2 Fisher-Freeman-Halton exact test on raw TIL scores `[(0, 1), (2, 2), (1, 5), (0, 1)]` (which requires Case 14, TIL = 0, to be NPR-negative). Pearson chi-square on `[[2, 5], [1, 4]]` and Yates chi-square on `[[1, 6], [2, 3]]` yield `0.7353`, the G-test yields `0.7331`, and doubled mid-p exact on `[[2, 5], [2, 3]]` yields `0.7273`. Because cell counts are absent from the paper, `p = 0.73` is classified as inconclusive rather than a confirmed mismatch.

For `NCT02721732`, manual inspection of Wayback Machine snapshots from January 18, 2017 and August 23, 2019 confirmed that NPR at 27 weeks was the registered primary outcome from trial inception (automated HTML parsing of legacy `ct2/show` navigation markup failed cleanly, so neither snapshot was used in `historical_source_id`). Study registration occurred on March 23, 2016 (posted March 29, 2016), 145 days before enrollment started on August 15, 2016. ClinicalTrials.gov results posted June 18, 2024 cover the expanded Cohort 3 (24 started, 20 evaluable: NPR 6/20, ORR 4/20 by both RECIST v1.1 and irRECIST, CBR 11/20 by both, PD-L1 CPS >= 1 response 1/2, no Cohort 3 PFS posted), which reflects maturation of the ongoing interim cohort (n = 16 through October 2018).

For disclosures, `Notes Par037` prints "The authors declare that they have no competing interests" directly below `Acknowledgements Par48`, which lists Merck Sharp & Dohme research support, advisory-board roles, travel reimbursement, and study salary support. In 2019 BioMed Central JITC XML, author disclosures were frequently placed under Acknowledgements while the Competing interests block carried template text. That tension is recorded as inconclusive rather than a proven disclosure violation.

## Limitations & Scope of Verdict

No supplementary files exist for PMC6751592 on PubMed Central or S3, and individual patient-level dates, exact imaging measurements, raw TIL scoring sheets, and the uncollapsed 2x2 TIL-by-NPR table are unavailable. Methods `Par30` mentions Kaplan-Meier estimation of duration of response, yet no median duration, confidence interval, or Kaplan-Meier curve is printed (only Fig. 2). Secondary RECIST v1.1 ORR/CBR and PFS outcomes registered on NCT02721732 are absent from this 2019 interim report. Table 2 Case 8 repeats metastatic site code `1` (`1, 1, 4`), and Fig. 1 clips Case 14 (`-53%`) at `-50%`. The `FINDING_CONFIRMED` verdict applies strictly to the deterministic denominator mismatch in `Par42` (42 vs. 41 for cited reference [11]), rated `tier3_minor_rounding` and `does_not_affect_headline`. All core efficacy, safety, and prospective-registration findings of PMC6751592 remain intact.
