# Audit Report: Eicosapentaenoic acid and aspirin, alone and in combination, for the prevention of colorectal adenomas (seAFOod Polyp Prevention trial): a multicentre, randomised, double-blind, placebo-controlled, 2 x 2 factorial trial

- Work ID: `clin-pmc6294731`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)31775-6`
- PMCID: `PMC6294731`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper reports the seAFOod Polyp Prevention 2 x 2 factorial randomised trial of eicosapentaenoic acid (EPA) and aspirin in 709 high-risk patients in the English Bowel Cancer Screening Programme, published in The Lancet (DOI `10.1016/s0140-6736(18)31775-6`). The canonical anchor is the PubMed Central JATS XML (`pmc_pmc6294731`), hashed in `source_snapshot.json`.

All numerical values below come from the printed tables and text unless labelled as derived. Between Nov 11, 2011, and June 10, 2016, 709 participants were randomly assigned (176 placebo, 179 EPA, 177 aspirin, 177 EPA plus aspirin). After two immediate post-consent withdrawals, baseline data cover 707 participants, safety data cover 697 participants who received at least one dose, and surveillance colonoscopy adenoma data cover 640 participants (163, 153, 163, 161). The trial is registered with ISRCTN (ISRCTN05926847). No figure image was digitized.

## Audited Claims & Verbatim Quotes

Five deterministic checks cover a Results concomitant-medication statement, Table 2 per-arm primary adenoma detection rate (ADR) counts, Table 3 factorial-margin ADR counts, and Table 4 primary risk and incidence rate ratios. Exact locators appear in `proof.json`. In Results (`cesec90`), the text states: "During the intervention phase, 18 (26%) of 707 participants started other regular medication, which was balanced across treatment groups ( appendix )." In Table 2, the primary ADR row reads "100 (61%) 97 (63%) 100 (61%) 98 (61%)". In Table 3, the factorial margin row reads "195 (62%) 200 (61%) 198 (61%) 197 (62%)". In Table 4, the EPA risk ratio is "0·98 (0·87 to 1·12)" and the aspirin IRR is "0·78 (0·68 to 0·90)".

## Deterministic Forensic Verification

1. `chk-res-concomitant-med-pct` (contingency). Out of 707 baseline participants, 18 participants equals 2.55% (3% rounded to 0 decimals), whereas the Results text prints 26%. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t2-primary-adr-counts` (contingency). Per-arm ADR counts (100/163, 97/153, 100/163, 98/161) sum to 640 evaluable participants and reproduce all four printed percentages (61%, 63%, 61%, 61%). Verdict: REPRODUCED_CLEAN.
3. `chk-t3-factorial-margins-adr` (contingency). Factorial margin ADR counts (195/314 for EPA, 200/326 for no EPA, 198/324 for aspirin, 197/316 for no aspirin) match exact sums from Table 2 and reproduce all four printed percentages (62%, 61%, 61%, 62%). Verdict: REPRODUCED_CLEAN.
4. `chk-t4-primary-rr-epa` (table_ratio_and_subgroup). Primary EPA risk ratio 0.98 (95% CI 0.87 to 1.12) has geometric midpoint 0.987 (asymmetry z = 0.1123). Verdict: REPRODUCED_CLEAN.
5. `chk-t4-aspirin-irr` (table_ratio_and_subgroup). Aspirin adenoma IRR 0.78 (95% CI 0.68 to 0.90) has geometric midpoint 0.782 (asymmetry z = 0.0413). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the concomitant-medication discrepancy, 26% of 707 corresponds to 182 to 187 participants (182/707 = 25.74%, or 184/707 = 26.03%), suggesting either a truncated leading/trailing digit in 182/184 or an omitted decimal point in 2.6% (18/707 = 2.55%). Two other localized discrepancies were identified outside the checked ratio and count models: in Table 4, the aspirin-margin risk difference for reclassification to intermediate risk is printed as 0.9% (95% CI -14.1 to 6.2), whose interval midpoint is -3.95% rather than 0.9% (whereas 6.2 - 0.9 = 5.3 implies a symmetric lower bound of -4.4% matching the -0.2% [-5.4 to 5.1] EPA interval width); and in the Abstract, gastrointestinal adverse-event counts are printed as "85 in the placebo group, 86 in the aspirin group, and 68 in the aspirin plus placebo group", mislabeling the 68-event EPA-plus-aspirin arm from Table 5 as "aspirin plus placebo".

## Falsification Checks & Alternative Explanations

No smaller denominator in the trial matches 18 as 26% (18/0.26 = 69, which corresponds to no reported subgroup or center count), ruling out missing-data subgroup denominators within the 707-participant cohort. All Table 1 baseline counts, Table 2 and Table 3 adenoma outcomes, all 14 Table 4 risk ratios and incidence rate ratios, and all Table 5 adverse-event totals (e.g., EPA-plus-aspirin GI events: 30x1 + 14x2 + 2x3 + 1x4 = 68) reconcile cleanly.

## Limitations & Scope of Verdict

The confirmed defect is limited to the Results concomitant-medication percentage (18 [26%] of 707), alongside the uncounted Table 4 risk-difference CI (-14.1 to 6.2) and Abstract arm-label slip. Primary outcomes, factorial analyses, and safety counts are unaffected. The online appendix and ISRCTN05926847 registry webpage were not examined.
