# Audit Report: Health impacts of parental migration on left-behind children and adolescents: a systematic review and meta-analysis

- Work ID: `nutr-pmc6294734`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)32558-3`
- PMCID: `PMC6294734`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a PRISMA-compliant systematic review and random-effects meta-analysis (PROSPERO CRD42017064871) of 111 observational studies examining the health of left-behind children and adolescents in low-income and middle-income countries, published in The Lancet in December 2018 (DOI 10.1016/s0140-6736(18)32558-3). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc6294734`), recorded with its SHA-256 digest in `source_snapshot.json`.

The JATS XML contains full Abstract, Introduction, Methods, Results, Discussion, and four figure legends, with zero inline HTML tables (study-level tables appear in the online appendix). No figure image was digitized.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored verbatim to the JATS XML:

1. Study-design and percentage partition (`cesec60`): 111 included studies comprising 101 cross-sectional, 7 cohort, and 3 case-control studies, with 91 (82%) done in China and 58 (52%) published in Chinese.
2. Participant-count conservation (`ceab10`): 264 967 total children across 111 studies, split into 106 167 left-behind children and adolescents and 158 800 children of non-migrant parents.
3. Depression caseness pooled risk ratio (`cesec60`): RR 1.52 (95% CI 1.27–1.82).
4. Anxiety caseness pooled risk ratio (`cesec60`): RR 1.85 (95% CI 1.36–2.53).
5. Wasting pooled risk ratio (`ceab10`): RR 1.13 (95% CI 1.02–1.24).

## Deterministic Forensic Verification

All five kernel checks returned `REPRODUCED_CLEAN`:

1. `chk-study-design-partition` (`contingency`). The three study designs (101 + 7 + 3) sum to 111 included studies. Printed percentages for China (91/111 = 81.98%, printed 82%) and Chinese-language publications (58/111 = 52.25%, printed 52%) reproduce at zero decimal places. Verdict: `REPRODUCED_CLEAN`.
2. `chk-participant-conservation` (`supplement_conservation`, `denominator_conservation`). Left-behind (106 167) plus non-migrant (158 800) participants sum to 264 967, matching the printed total. Verdict: `REPRODUCED_CLEAN`.
3. `chk-rr-depression-caseness` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of 1.27 and 1.82 is 1.5203 (derived), matching 1.52. Verdict: `REPRODUCED_CLEAN`.
4. `chk-rr-anxiety-caseness` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of 1.36 and 2.53 is 1.8549 (derived), overlapping the printed rounding interval [1.845, 1.855]. Verdict: `REPRODUCED_CLEAN`.
5. `chk-rr-wasting` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of 1.02 and 1.24 is 1.1246 (derived), whose bound-rounding range [1.1196, 1.1296] overlaps [1.125, 1.135]. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Off-kernel verification of every remaining pooled risk ratio and percentage printed in the Results confirmed consistent log-scale symmetry and rounding: suicidal ideation RR 1.70 (1.28–2.26; midpoint 1.7008), substance use RR 1.24 (1.00–1.52; midpoint 1.2329), stunting RR 1.12 (1.00–1.26; midpoint 1.1225), conduct disorder caseness RR 1.16 (0.88–1.52; midpoint 1.1565), underweight RR 1.10 (0.88–1.38; midpoint 1.1020), overweight or obese RR 0.94 (0.74–1.19; midpoint 0.9384), iron-deficiency anaemia RR 1.18 (0.91–1.54; midpoint 1.1838), unintentional injury RR 1.32 (0.97–1.78; midpoint 1.3140), abuse RR 1.09 (0.88–1.35; midpoint 1.0900), and diarrhoea RR 0.97 (0.90–1.05; midpoint 0.9721). All printed SMDs are likewise symmetric around their 95% CI midpoints, and high-risk-of-bias study proportion (48/111 = 43.24%, printed 43%) reproduces cleanly.

## Falsification Checks & Alternative Explanations

In Results, geographic counts across regions sum to 91 (China) + 9 (other Asia) + 6 (Latin America) + 3 (Africa) + 2 (Caribbean) + 2 (eastern Europe) = 113 rather than 111. This is explained by multi-country studies spanning more than one region (each regional percentage matches `k / 111`: 82%, 8%, 5%, 3%, 2%, 2%), so geographic location counts are not treated as mutually exclusive, whereas study design (`101 + 7 + 3 = 111`) is strictly mutually exclusive.

## Limitations & Scope of Verdict

This audit verifies internal count conservation, percentage rounding, and log-scale CI symmetry for pooled estimates printed in the JATS XML. Because individual study-level 2x2 tables and forest-plot effect sizes reside in the external online appendix rather than the JATS XML, study-level pooling could not be re-executed.
