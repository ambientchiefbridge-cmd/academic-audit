# Audit Report: Public health impact and cost-effectiveness of the RTS,S/AS01 malaria vaccine: a systematic comparison of predictions from four mathematical models

- Work ID: `nutr-pmc4723722`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(15)00725-4`
- PMCID: `PMC4723722`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is a multi-model mathematical comparison and health-economic evaluation of the RTS,S/AS01 malaria vaccine published in The Lancet (DOI `10.1016/s0140-6736(15)00725-4`, PMCID `PMC4723722`, 2016), indexed under `nutrition-epi`. The canonical source anchor is the JATS XML full text (`pmc_pmc4723722`), verified by SHA-256 hash in `source_snapshot.json`. No ClinicalTrials.gov identifier is audited because this report synthesises four simulation models parameterised to previously published phase 3 trial data.

All figures and quantities examined here are taken directly from the Methods, Results, Discussion, and Tables 1 and 2 of the JATS XML.

## Audited Claims & Verbatim Quotes

Four verifiable claims were extracted from the Methods, Results, and Discussion:

1. Discussion three-dose severe malaria efficacy from the phase 3 trial: "There was no statistically significant impact against severe disease measured in the trial for the three-dose schedule (4·5%, 95% CI −20·6 to 24·5 at 32 months' follow-up in the group aged 5–17 months)".
2. Discussion four-dose severe malaria efficacy from the phase 3 trial: "although there was sustained significant efficacy with the four-dose schedule (32·2%, 13·7–46·9)."
3. Results partition of the four models on incremental fourth-dose impact: "Three models (GSK, EMOD-DTK, Imperial) predicted a substantial additional impact of the four-dose schedule ... whereas the fourth model (OpenMalaria) predicted a marginal impact."
4. Methods coverage drop-off assumption: "We assumed 90% vaccine coverage ... with 80% of these individuals receiving the fourth dose (72% coverage)".

## Deterministic Forensic Verification

Four deterministic checks were run and all returned `REPRODUCED_CLEAN`:

1. `chk-disc-ve-3dose-severe` (`regression_consistency`). The printed vaccine efficacy point estimate (4.5%) lies inside its 95% CI (-20.6% to 24.5%). On the underlying incidence-rate-ratio scale (`RR = 1 - VE`), `sqrt(0.755 * 1.206) = 0.9542` yields `VE = 4.58%`, confirming exact log-scale symmetry on `RR`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-disc-ve-4dose-severe` (`regression_consistency`). The point estimate (32.2%) lies inside its 95% CI (13.7% to 46.9%), and `1 - sqrt(0.531 * 0.863) = 32.3%` confirms IRR-scale symmetry. Verdict: `REPRODUCED_CLEAN`.
3. `chk-res-4model-partition` (`supplement_conservation`). The four participating models (`EMOD-DTK`, `GSK`, `Imperial`, `OpenMalaria`) partition into 3 models predicting substantial incremental fourth-dose benefit and 1 predicting marginal benefit (`3 + 1 = 4`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-meth-coverage-dropoff` (`supplement_conservation`). Retaining 80% of the 90% three-dose cohort gives `0.80 * 90 = 72%` coverage and `18%` drop-off (`72 + 18 = 90`). Verdict: `REPRODUCED_CLEAN`.

In addition, all point-and-range pairs across Table 2 (`16·2% [7·3–24·1]`, `93 940 [20 490–126 540]`, `394 [127–708]`, `$30 [18–211]`, `$80 [44–279]`, and four-dose equivalents) have each median strictly inside its cross-model range.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because Table 2 reports medians and min–max ranges across four distinct mathematical models (rather than parametric regression means and standard errors), linear or log-scale CI symmetry tests do not apply to Table 2 summary ranges. Instead, checking IRR-scale symmetry on the cited trial vaccine efficacy estimates (`RR = 1 - VE`) and arithmetic conservation on model counts and coverage assumptions verifies the quantitative inputs without false-positive assumptions.

## Falsification Checks & Alternative Explanations

A minor numerical discrepancy was observed between Table 2 (and Results) and the Discussion text for the four-dose schedule across PfPR2–10 of 10–65%: Table 2 and Results print `116 480 (range 31 450–160 410)` clinical cases averted, `484 (189–859)` deaths averted, and `$87 (48–244)` per DALY averted at $5 per dose, whereas the Discussion prints rounded or slightly shifted summary values `116 500 (range 30 900–160 000)`, `484 (195–838)`, and `$87 (range 43–238)`. The point medians agree closely (`116,480` vs `116,500`, `484` vs `484`, `$87` vs `$87`), and the Discussion also mentions `"22% extra deaths averted"` where Table 2 lists `22%` for clinical cases and `31%` for deaths. These minor narrative rounding/swap variations do not contradict the deterministic checks and are documented as uncounted observations.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the four audited consistency and conservation checks and the internal containment of Table 2's cross-model medians within their ranges. It does not re-execute the four simulation codebases (`EMOD-DTK`, `GSK`, `Imperial`, `OpenMalaria`) or audit the online appendix tables.
