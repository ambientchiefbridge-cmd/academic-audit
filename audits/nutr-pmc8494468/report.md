# Audit Report: The Lancet Commission on diagnostics: transforming access to diagnostics

- Work ID: `nutr-pmc8494468`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00673-5`
- PMCID: `PMC8494468`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is The Lancet Commission on diagnostics (2021, DOI `10.1016/s0140-6736(21)00673-5`, PMCID `PMC8494468`). The canonical source anchor is the Europe PMC JATS XML full text (`pmc_pmc8494468`), verified by SHA-256 hash in `source_snapshot.json`.

All audited numbers come from Table 1 (modelling the health impact in low-income and middle-income countries of reducing diagnostic and treatment gaps for six tracer conditions) and the Executive Summary and Modelling sections of the JATS XML. No figure images or supplementary appendix files were read.

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to exact verbatim quotes from Table 1 and the body text:

1. Table 1 baseline annual deaths across six tracer conditions: `839 682` (diabetes), `6225` (congenital hepatitis B), `938 891` (HIV), `6 605 400` (hypertension), `53 245` (congenital syphilis), and `1 167 623` (tuberculosis), against printed `"Total, six conditions .. .. 9 611,066"`.
2. Table 1 annual deaths averted under 90% diagnostic coverage: `82 073`, `1993`, `253 351`, `526 164`, `20 225`, and `192 465`, against printed `"1 076 271"`.
3. Executive Summary share of total annual LMIC deaths: `"1·1 million (2·5% of total annual deaths in LMICs)"` relative to `43 236 034` total annual LMIC deaths in Table 1.
4. Executive Summary share of total annual LMIC DALYs: `"38·5 million (1·8% of losses from all conditions)"` relative to `2 158 810 815` total annual LMIC DALYs in Table 1.

## Deterministic Forensic Verification

1. `chk-t1-six-cond-deaths-sum` (`supplement_conservation`): The six tracer-condition annual death counts sum to `9 611 066`, matching Table 1 exactly (noting a minor formatting comma in the XML string `9 611,066`). Verdict: clean.
2. `chk-t1-diag90-averted-sum` (`supplement_conservation`): The six tracer-condition deaths averted at 90% diagnostic coverage sum to `1 076 271`, matching Table 1 exactly. Verdict: clean.
3. `chk-exec-lmic-death-share` (`contingency`): `1 076 271 / 43 236 034 = 2.489%`, matching the printed 2.5% share at one decimal place. Verdict: clean.
4. `chk-exec-lmic-daly-share` (`contingency`): `38 508 564 / 2 158 810 815 = 1.784%`, matching the printed 1.8% share at one decimal place. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All remaining Table 1 columns were also summed across the six tracer conditions: current DALYs (`46 747 576 + 548 019 + 53 567 471 + 127 662 800 + 4 679 046 + 44 666 899 = 277 871 811`), DALYs averted at 90% diagnostic coverage (`38 508 564`), deaths averted at 90% diagnostic and treatment coverage (`1 618 033`), and DALYs averted at 90% diagnostic and treatment coverage (`53 893 815`). Every column total matches the exact sum of its six constituent rows.

## Falsification Checks & Alternative Explanations

No discrepancies were detected in Table 1 totals or in the Executive Summary shares. For each tracer condition, the proportional reduction in deaths equals the proportional reduction in DALYs to six decimal places, consistent with the Commission's comparative statics model applying the same condition-specific relative risk reduction to both mortality and DALY burden.

## Limitations & Scope of Verdict

This clean verdict applies strictly to the Table 1 conservation checks and Executive Summary percentage shares verified in the JATS XML. Underlying scoping-review parameter choices, benefit–cost ratios in Table 5, and appendix model assumptions were not independently re-estimated.
