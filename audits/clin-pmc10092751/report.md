# Audit Report: Cabozantinib for previously treated radioiodine-refractory differentiated thyroid cancer: Updated results from the phase 3 COSMIC-311 trial

- Work ID: `clin-pmc10092751`
- Track: `clinical-trials`
- DOI: `10.1002/cncr.34493`
- PMCID: `PMC10092751`
- Journal: Cancer

## Target Work & Canonical Source Anchors

The audited article reports updated results of the phase 3 COSMIC-311 trial of cabozantinib versus placebo in radioiodine-refractory differentiated thyroid cancer (registered as NCT03690388). It is an exploratory analysis at extended follow-up (data cutoff February 8, 2021; 258 randomized patients, 170 cabozantinib and 88 placebo). The canonical source is the PMC JATS full text, anchored below with its retrieval hash. The trial registry record is listed as a source anchor; its outcome lists were not compared with the article in this audit. The supplementary material (Supporting Information S1, Tables S1 and S2, and Figure S1) and the Figure 1 to Figure 3 images were not retrieved or read.

- `pmc_pmc10092751` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10092751&retmode=xml` (SHA-256: `44a940c046dcfd276ea39f73c3da743fa6fe096e4812f7aa1d2a344ea20b7dd8`)
- `ctgov_nct03690388` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03690388` (SHA-256: `857ed9e3de70cb5703bf192147ace4888bb10725be6c5e088003603a9c7a6be3`)

Crossref lists a published erratum (DOI 10.1002/cncr.34638, dated 2023-01-13, PMC10316968). The erratum changes the Table 1 footnote b from "Per investigator" to "Per blinded independent radiology committee". The cached article text carries the original footnote. None of the checks in this bundle uses that footnote, so the erratum does not change any result reported here.

## Audited Claims & Verbatim Quotes

The main efficacy claims are a progression-free survival hazard ratio of 0.22 (96% CI 0.15 to 0.32) and an objective response rate (ORR) reported in the abstract. The abstract states the ORR as follows:

> The ORR was 11.0% (95% CI, 6.9%-16.9%) versus 0% (95% CI, 0.0%-4.1%) ( p = .0003) with one complete response

Table 2 prints the same quantity for the cabozantinib arm:

> Cabozantinib ( n = 170) Placebo ( n = 88) Objective response rate, % (95% CI) 11 (6.9-16.9) 0 (0.0-4.1) p value a .0003

The Results body states the same ORR as "11%". The number 100 used to convert a percentage into a proportion comes from the Methods sentence "The objective response rate (ORR) in the first 100 randomized patients". The quotations are verbatim from the cached source; the abstract and Table 2 use hyphens for en dashes in the source.

## Deterministic Forensic Verification

Every count and percentage printed in Tables 1 to 3 and the Results and Safety text was recomputed at the printed precision (half-up rounding), with each percentage taken over the printed arm n. The number of pairs run is 134: 40 in Table 1, 17 in Table 2, 66 in Table 3, and 11 counts or percentages in the text. All pairs reproduce except the abstract value 11.0%, which is the only one-decimal ORR in the paper that differs from the printed counts.

The derived values, all computed from printed numbers, are as follows. Cabozantinib responses are 1 complete plus 18 partial responses, so 19 of 170, which is 11.176% and prints as 11.2%. A Clopper-Pearson 95% interval for 19 of 170 is 6.86% to 16.90%, which prints as the 6.9 to 16.9 shown in Table 2. The placebo arm, 0 of 88, has a 95% interval of 0.00% to 4.11%, which prints as the 0.0 to 4.1 shown. The unstratified two-sided Fisher exact test for 19 of 170 against 0 of 88 gives p = 0.00029, which prints as .0003 as stated. These four values together identify 19 of 170 as the basis of the printed ORR and its interval.

Other sums close on the printed arms. The Table 2 best-response categories sum to 170 for cabozantinib (1 + 18 + 117 + 11 + 1 + 3 + 19) and to 88 for placebo (34 + 42 + 1 + 11). The disease stabilization rate of 90 equals 1 + 18 + 71, and the placebo rate of 17 equals the 17 with a response of 16 weeks or more. The Table 3 "Any event" row sums to 166 of 170 (97.6%, printed 98%) and 75 of 88 (85.2%, printed 85%). The Table 1 histology blocks close exactly on the footnote overlap (96 + 78 - 4 = 170; 54 + 35 - 1 = 88). The prior-therapy blocks close by inclusion-exclusion (101 + 108 - 39 = 170; 54 + 55 - 21 = 88).

Rows run: 134 printed or stated count and percentage pairs, and 6 sum or inclusion-exclusion checks by hand. Rows sealed: 1, the abstract ORR. Table 2 and Table 3 rows that reproduce are not sealed, because a passing check does not count as a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The abstract value 11.0% over the cabozantinib n of 170 requires a true proportion in [10.95%, 11.05%), which corresponds to 18.62 to 18.78 responders. No integer lies in that range. The nearest whole counts are 18 (10.588%, printed 10.6%) and 19 (11.176%, printed 11.2%). The gap from 11.2% is 0.176 percentage points, beyond the 0.05 half-unit tolerance at one decimal. Rounding convention does not change the result, because neither candidate lies at a tie.

Benign alternatives were checked before sealing. A denominator of 172 or 173 with 19 responders would print 11.0%, but both alternatives contradict the printed n of 170, and the printed interval does not match them: 19 of 172 gives 6.78% to 16.71% and 19 of 173 gives 6.74% to 16.62%, against the printed 6.9 to 16.9. The first-100 primary analysis population would give 11.0% with 11 of 100, but its 95% interval would be 5.62% to 18.83%, which does not match the printed interval. No printed count supports either alternative, and the Fisher p of .0003 is reproduced only by 19 of 170.

Sensitivity of the headline to this value: the abstract's progression-free survival result (hazard ratio 0.22) and the Table 2 counts are not changed by the one-decimal ORR. The ORR is reported as a descriptive secondary result after the primary ORR analysis. The finding is therefore classed as tier 3 (minor rounding) and does not affect the headline conclusion.

## Falsification Checks & Alternative Explanations

Three alternative explanations were tested. First, a different denominator: the candidates that print 11.0% are 172 or 173 with 19 responders, and 11 of 100 (the first-100 population). Each is excluded above by the printed n or the printed 95% interval. Second, a different responder count: no count between 18.62 and 18.78 is an integer, so 11.0% cannot come from any responder count over 170. Third, a different interval method: the printed interval matches the Clopper-Pearson 95% exactly for 19 of 170, and the placebo interval matches the same method for 0 of 88.

Items that were not sealed, with reasons. (a) The Table 1 ECOG block (74 + 95 = 169) and the number-of-prior-TKIs block (126 + 43 = 169) each fall one short of the 170 cabozantinib patients. No missing-data row or footnote is printed, and both percentages reproduce on 169 as well as on 170. These are not sealed as findings, because the paper does not rule out unanswered items. (b) The Results sentence "74% (191 of 258) ... 26% (66 of 258)" sums to 257 of 258, with the same shortfall in the cabozantinib column. Not sealed, for the same reason. (c) The hazard ratio 0.22 (96% CI 0.15 to 0.32) and the median PFS values cannot be recomputed, because no time-to-event data are printed. (d) The first-100 primary ORR (15% for cabozantinib, p = .028) cannot be recomputed, because the first-100 arm counts are not printed. (e) The subgroup hazard ratios and the 80% vs 24% target-lesion reduction are in figures and Figure S1, which were not read. (f) The subsequent-therapy percentages (11%) and dose figures are in Tables S1 and S2, which were not retrieved.

## Limitations & Scope of Verdict

The verdict covers the PMC full text of the article as cached, which carries the original Table 1 footnote b (the erratum changes that footnote only). The supplement, the figures, and the registry outcome lists were not retrieved or compared, so nothing in this report tests them. Time-to-event analyses cannot be recomputed from printed summaries. The count checks assume that each printed percentage uses the arm n printed in the same column header, and no missing-data denominator is printed for the Table 2 or Table 3 rows; the response table prints its "Missing" category explicitly. The one sealed finding is a GRIM failure of a single abstract value. It is classed as tier 3 and does not affect the headline conclusion. The text does not characterize the trial design, its validity, or the authors' interpretation.
