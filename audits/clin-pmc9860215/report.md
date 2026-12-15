# Audit Report: Evaluation of the safety, immunogenicity, and faecal shedding of novel oral polio vaccine type 2 in healthy newborn infants in Bangladesh: a randomised, controlled, phase 2 clinical trial

- Work ID: `clin-pmc9860215`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(22)02397-2`
- PMCID: `PMC9860215`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a phase 2, randomised, double-blind, placebo-controlled trial of novel oral polio vaccine type 2 (nOPV2) in 330 healthy newborn infants in Matlab, Bangladesh (DOI `10.1016/s0140-6736(22)02397-2`). Canonical anchors are the JATS XML full text (`pmc_pmc9860215`) and ClinicalTrials.gov record NCT04693286 (`ctgov_nct04693286`), each hashed in `source_snapshot.json`. Note that a second ClinicalTrials.gov identifier mentioned in the Discussion (`NCT04579510`) refers to a separate parallel trial and is not the registry record for this study.

All counts and percentages below come directly from the XML text and Tables 1 to 3 unless labelled as derived. The precheck reference check returned HTTP 429, so no citation-level checks were run, and figure images were not read.

## Audited Claims & Verbatim Quotes

Five deterministic checks cover Table 1 baseline breastfeeding and sex counts, the Results prose statement on week-8 placebo seroprotection, Table 2 week-8 seroconversion counts, and ClinicalTrials.gov record NCT04693286. In Table 1 (`tbl1`), breastfeeding at enrolment in the `nOPV2 (n=220)` column reads `Breastfeeding At enrolment 219/200 (>99%) 110/110 (100%)`. In the Results section (`cesec90`), the text states `with 81 (75%) of 108 having protective titres at week 4 and 55 (56%) of 104 at week 8`, whereas the Abstract and Table 2 (`tbl2`) report `58 (56%) of 104` and `58/104 (55·8%; 45·7–65·5)`, respectively. Table 2 seroconversion at week 8 reads `196/217 (90·3%; 85·6–93·9)` and `2/104 (1·9%; 0·2–6·8)`.

## Deterministic Forensic Verification

1. `chk-t1-breastfeeding-denom` (`contingency`). Table 1 prints `219/200 (>99%)` under `nOPV2 (n=220)`. Numerator `219` exceeds denominator `200`, producing `109.5%` (derived) against the printed `>99%` and conflicting with the arm total `220`. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-results-placebo-wk8-55-104` (`contingency`). Results prose states `55 (56%) of 104` at week 8 in the placebo group. Exact calculation gives `55/104 = 52.88%` (derived, rounds to `53%`), a `3.1` percentage-point discrepancy from the printed `56%`, reflecting an internal count mismatch against `58/104 (55.8%)` in Table 2 and the Abstract. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. `chk-t1-sex-by-arm` (`contingency`). Sex counts `[[99, 121], [56, 54]]` sum to `220` and `110` (`330` total) and reproduce `45%`, `55%`, `51%`, and `49%`. Verdict: REPRODUCED_CLEAN.
4. `chk-t2-seroconversion-8w` (`contingency`). Week-8 seroconversion counts `196/217` and `2/104` reproduce `90.3%` and `1.9%` at one decimal. Verdict: REPRODUCED_CLEAN.
5. `chk-registry-nct04693286` (`registry_diff`). Registered enrollment (`330`, ACTUAL) matches the `330` assigned infants (`ratio = 1.00` derived). First submission (`2020-12-14`) followed study start (`2020-09-21`) by `84` days (derived), below the 90-day retrospective threshold. Both published coprimary endpoints match registered primary outcomes. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the counterfactual where Table 1 uses the arm denominator `220`, `219/220` equals `99.55%` (derived), matching `>99%`, indicating a typographical digit substitution (`200` for `220`). Similarly, under the counterfactual where Results prose matches Table 2 and the Abstract (`58` instead of `55`), `58/104` equals `55.77%` (derived), rounding to `56%`. Neither discrepancy alters the trial's primary immunogenicity or safety conclusions.

## Falsification Checks & Alternative Explanations

All Table 1 and Table 2 denominators were cross-checked against the CONSORT text (`330` ITT; `325` per-protocol). No Table 1 subgroup had `n=200`, ruling out a subgroup denominator for `219/200`. No timepoint in Table 2 has `55` placebo participants seroprotected, ruling out a different visit in `55 (56%) of 104`.

Two additional observations were noted without counting as kernel defects: (a) in Table 3 (`tbl3`), `2 weeks | Type 2 PCR positive | Placebo` prints `1 (0·9%; 0·0–3·3)` whereas the exact Clopper-Pearson 95% CI for `1/110` is `0.0–5.0%` (derived), matching `0/110` (`0.0–3.3%`) in the row above; and (b) NCT04693286 lists faecal viral shedding among three primary outcomes, whereas the Methods classify viral shedding as a secondary outcome while still reporting it fully in Table 3.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict applies specifically to the two arithmetic and denominator discrepancies in Table 1 and the Results text. As noted in `what_still_stands`, the primary immunogenicity tables, Clopper-Pearson intervals in Table 2, and safety counts reproduce cleanly and the clinical findings remain intact.
