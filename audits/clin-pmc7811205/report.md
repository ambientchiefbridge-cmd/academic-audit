# Audit Report: Safety and immunogenicity of two novel type 2 oral poliovirus vaccine candidates compared with a monovalent type 2 oral poliovirus vaccine in children and infants: two clinical trials

- Work ID: `clin-pmc7811205`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)32540-x`
- PMCID: `PMC7811205`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target reports two clinical studies conducted in Panama City comparing a historical control phase 4 monovalent OPV2 trial (`NCT02521974`) against a subsequent phase 2 randomised study of two novel type 2 OPV candidates (`novel OPV2-c1` and `novel OPV2-c2`, low and high dose; `NCT03554798`) in healthy vaccinated children aged 1-4 years and infants aged 18 weeks at vaccination (`DOI 10.1016/s0140-6736(20)32540-x`). Canonical anchors are the PMC JATS XML (`pmc_pmc7811205`) and ClinicalTrials.gov records `NCT02521974` and `NCT03554798`, hashed in `source_snapshot.json`. No figure images were parsed.

## Audited Claims & Verbatim Quotes

Three deterministic checks audit ClinicalTrials.gov registration for `NCT02521974` (`para270`, `para300`, `para310`), Table 1 baseline sex distributions across all eight study groups (`tbl1`), and Table 5 primary infant Day 28 per-protocol seroprotection counts and percentages (`tbl5`). Verbatim quotes anchored in the XML include: `"These studies were registered with ClinicalTrials.gov , NCT02521974 and NCT03554798 ."` and `"Day 28, after dose 1 91/97 (94%); 87–98 122/131 (93%); 87–97 134/143 (94%); 88–97 115/127 (91%); 84–95 138/146 (95%); 90–98"`.

## Deterministic Forensic Verification

1. `chk-registry-nct02521974` (`registry_diff`): NCT02521974 was submitted on 2015-07-31 prior to the October 2015 study start (-62 days, prospective). Registry actual enrollment is 164 versus 160 vaccinated historical-control participants (`50` children + `110` infants, ratio `0.9756`, with pre-vaccination drop-offs accounted for between enrolment and first dose), and primary safety and seroprotection endpoints match. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-sex-all-arms` (`contingency`): Across all eight child and infant columns of Table 1 (`50, 110, 50, 138, 150, 51, 135, 151`; sum `835`), Girls and Boys sum cleanly to every column N and reproduce all 0-decimal percentages (`58, 45, 50, 50, 53, 57, 45, 52`). Verdict: REPRODUCED_CLEAN.
3. `chk-t5-seroprotection-d28` (`contingency`): Day 28 per-protocol infant seroprotection counts across all five infant cohorts (`91/97=93.8% -> 94%`, `122/131=93.1% -> 93%`, `134/143=93.7% -> 94%`, `115/127=90.6% -> 91%`, `138/146=94.5% -> 95%`; sum `644`) reproduce all printed integer percentages cleanly. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All baseline counts and Day 28 per-protocol infant seroprotection figures recompute cleanly. One minor display sign error was observed in Table 5 under `Non-inferiority comparison` for `Novel OPV2-c2 -> High dose`: the point difference prints `−0·7% [−5·3 to 7·9]`, whereas the Day 28 difference (`138/146 = 94.52%` minus `91/97 = 93.81%`) is `+0.71%` (`+0.7%`), matching the positive skew of the asymmetric Miettinen-Nurminen 95% CI `[-5.3 to 7.9]` (`(-5.3 + 7.9)/2 = +1.3`). Because `94.5% - 93.8% = +0.7%` and the `-5.3%` lower bound clearly exceeds the `-10%` non-inferiority margin regardless, the `-0.7%` sign typo leaves the trial conclusion unaffected and is documented as a non-counted observation.

## Falsification Checks & Alternative Explanations

We checked two potential registry and denominator discrepancies before finalizing clean verdicts. First, `NCT03554798` was submitted `2018-05-08` well before the `2018-12-04` registry start date (`para290` reports phase 2 initiation `Sept 19, 2018` after infant priming enrollment began at 6 weeks of age, `para130`, still 4+ months after May 2018 registration), and records `1025` actual participants across the broader multi-cohort protocol whereas this manuscript analyzes the `101` children and `574` infants in the novel OPV2 arms (`675` in Table 1; `100 + 574 = 674` dosed). Second, we checked whether Table 1's `50` children (`nOPV2-c1`) vs Table 2's `47` (`Dose 1`) could indicate missing exclusions: `para300` discloses `100` vaccinated children across both candidates (`47` c1 + `53` c2 = `100`), explaining the `101` vs `100` (`1` withdrawn) and dose distribution across safety columns.

## Limitations & Scope of Verdict

Deterministic verification covers `NCT02521974` alignment, Table 1 sex distributions, and Table 5 primary Day 28 infant seroprotection rates. It does not re-compute Miettinen-Nurminen confidence bounds, stool viral shedding proportions in Figure 2, or Day 56 second-dose immunogenicity outcomes.
