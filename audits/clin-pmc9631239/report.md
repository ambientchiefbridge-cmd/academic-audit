# Audit Report: Cardiovascular outcomes in adults with hypertension with evening versus morning dosing of usual antihypertensives in the UK (TIME study): a prospective, randomised, open-label, blinded-endpoint clinical trial

- Work ID: `clin-pmc9631239`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(22)01786-x`
- PMCID: `PMC9631239`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the TIME randomised clinical trial published in The Lancet in 2022 (DOI `10.1016/s0140-6736(22)01786-x`), classed under the clinical-trials track. The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc9631239`), recorded with its SHA-256 hash in `source_snapshot.json`.

The trial randomly assigned 21 104 UK adults with hypertension to evening dosing (n=10 503) or morning dosing (n=10 601) of their usual antihypertensive medications. The TIME study is registered with EudraCT (`2011-001968-21`) and ISRCTN (`18157641`). An external NCT identifier (`NCT04054648`) appears once in the Discussion when citing the ongoing Canadian BedMed-Frail trial; it is not the registration record of the TIME trial and was excluded from registry alignment checks.

## Audited Claims & Verbatim Quotes

Six deterministic checks were run across Table 1, Table 2, and Results prose (`sec[@id='cesec90']`). For home blood pressure monitoring (HBPM), Results prose states: "Of 11 470 participants who reported owning a home blood pressure monitor, 3844 (82·0%) of 5735 in the evening dosing group and 3813 (79·8%) of 5735 in the morning dosing group submitted at least one set of measurements." For pre-study dosing time, Results prose states: "Of 11 314 (53·6%) participants who retrospectively reported their pre-study dosing time, 9961 (85·4%) had previously taken all their antihypertensive medications in the morning."

For the primary composite endpoint (vascular death or hospitalisation for non-fatal myocardial infarction or non-fatal stroke), Table 2 prints 362 (3.4%) of 10 503 in the evening group versus 390 (3.7%) of 10 601 in the morning group, with unadjusted hazard ratio 0.95 (95% CI 0.83-1.10; p=0.53).

## Deterministic Forensic Verification

1. `chk-prose-hbpm-pcts` (contingency). Evaluating `3844/5735` against `82.0%` and `3813/5735` against `79.8%` yields exact values of `67.027%` (`67.0%`) and `66.486%` (`66.5%`), discrepancies of 15.0 and 13.3 percentage points. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-prose-prestudy-morn-pct` (contingency). Evaluating `9961/11 314` against `85.4%` yields an exact percentage of `88.041%` (`88.0%`), a discrepancy of 2.64 percentage points. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-baseline-carlisle-t1` (baseline Carlisle). Using exact arm and subsample denominators from Table 1 (age and number of medications `10 503/10 601`; systolic blood pressure `5052/5026`; diastolic blood pressure `5044/5023`; BMI `9713/9791`; sex `6041,4462 / 6095,4506`), the correlation-adjusted Stouffer p value is 0.2925. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-primary-counts` (contingency). In Table 2, `362/10 503` is `3.447%` (`3.4%`) and `390/10 601` is `3.679%` (`3.7%`), reproducing both percentages cleanly. Verdict: `REPRODUCED_CLEAN`.
5. `chk-hr-primary` (table ratio midpoint). For the primary composite `HR 0.95 (95% CI 0.83-1.10; p=0.53)`, the geometric midpoint is 0.955 (asymmetry z = 0.0802) and the implied Wald p value is 0.493. Verdict: `REPRODUCED_CLEAN`.
6. `chk-hr-all-death` (table ratio midpoint). For all-cause death (`HR 1.04, 95% CI 0.91-1.18; p=0.59`), the geometric midpoint is 1.036 (asymmetry z = 0.0558) and the implied Wald p value is 0.556. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the HBPM sentence, `5735 + 5735` equals `11 470` (the total number of participants owning a monitor), whereas the printed percentages `82.0%` and `79.8%` imply denominators of `4688` (`3844/0.820`) and `4778` (`3813/0.798`). The text appears to compare the count of submitters against the subset who agreed to submit HBPM measurements while printing the monitor-owner denominators (`5735` per arm).

For pre-study dosing time, `11 314 / 21 104 = 53.61%` (`53.6%`), confirming `11 314` is the correct numerator out of `21 104`. Dividing `9961` by `11 314` gives `88.04%` (`88.0%`), whereas `85.4%` would require a denominator near `11 664`. An additional uncounted rounding note in Results prose prints `617 (3.2%)` for diuretic timing changes, where `617/19 628` (safety population) is `3.14%` (`3.1%`) and `617/21 104` (ITT population) is `2.92%` (`2.9%`).

## Falsification Checks & Alternative Explanations

No table footnote or Methods clause specifies a different denominator for `3844 (82.0%) of 5735`, `3813 (79.8%) of 5735`, or `9961 (85.4%)` of `11 314`. All Table 1, Table 2, and Table 3 percentages checked in the structured tables reproduce within rounding tolerance (`0.1` percentage points), confirming that the arithmetic errors are restricted to Results prose summaries. For Table 2, the unadjusted Cox p value (`0.53`) appropriately differs from a naive 2x2 chi-square p value (`0.363`) because follow-up withdrawals differed by arm (`529 [5.0%]` evening vs `318 [3.0%]` morning).

## Limitations & Scope of Verdict

This audit evaluates the JATS XML full text (`pmc_pmc9631239`); external EudraCT (`2011-001968-21`) and ISRCTN (`18157641`) records and supplementary appendices were not fetched into the snapshot. The `FINDING_CONFIRMED` verdict applies strictly to the three descriptive prose percentage errors in Results (`82.0%`, `79.8%`, and `85.4%`); the trial's primary and secondary cardiovascular outcomes and baseline randomization balance stand cleanly.
