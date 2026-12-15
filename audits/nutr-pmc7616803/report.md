# Audit Report: The 2020 report of The Lancet Countdown on health and climate change: responding to converging crises

- Work ID: `nutr-pmc7616803`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)32290-x`
- PMCID: `PMC7616803`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2020 Lancet Countdown report (DOI 10.1016/s0140-6736(20)32290-x; PMCID PMC7616803; 2365 citations in OpenAlex), which tracks 43 climate-health indicators across five sections. The canonical source anchor is the NCBI PMC JATS full text (`pmc_pmc7616803`), recorded with its SHA-256 digest in `source_snapshot.json`. No clinical trial registry record applies to this global indicator monitoring report.

The JATS XML contains two tables (`T1`, potential heat-related work hours lost; `T2`, detection and attribution studies from 2015 to 2020) and 29 figures. No figure image was read, and all audited quantities are printed in the JATS XML text.

## Audited Claims & Verbatim Quotes

Three quantitative count-and-percentage claims in Section 2 (`S25`, adaptation, planning, and resilience for health) were audited. Under Indicator 2.1.3 (city-level climate change risk assessments), the headline states "in 2019, 605 (77%) of 789 global cities surveyed had either already completed or were currently undertaking climate change risk assessments", and the body paragraph states "In 2019, 491 (62%) of 789 cities had completed an assessment of climate change risk or vulnerability, and a further 114 (28%) cities were either in the process of an assessment or will have completed one within the next 2 years." The same paragraph reports "545 (67%) of 814 cities reported that their public health infrastructure would be seriously compromised by climate change." Under Indicator 2.3.1 (national health emergency framework), the text reports "166 (86%) of 194 WHO member states completed the assessment", of which "109 (66%) countries reported having medium-to-high degrees of implementation", followed by counts across all six WHO regions: `26 (90%) of 29`, `41 (87%) of 47`, `11 (85%) of 13`, `7 (64%) of 11`, `12 (63%) of 19`, and `12 (26%) of 47`.

## Deterministic Forensic Verification

Three `contingency` checks were run against the JATS XML:

1. `chk-ind213-cities-pct-mismatch` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). Partitioning the 789 surveyed cities into completed (`491`), in progress or planned (`114`), and remaining (`184`) satisfies `491 + 114 = 605` (matching the headline 605) and `491 + 114 + 184 = 789`. Checking the printed percentages against denominator `789` reproduces `491/789 = 62.23%` (62%) and `605/789 = 76.68%` (77%), but `114/789 = 14.45%` (14%), contradicting the printed `28%` by 13.55 percentage points.
2. `chk-ind213-vulnerability-814` (`REPRODUCED_CLEAN`). For public health infrastructure vulnerability, `[545, 269]` sums to 814, and `545/814 = 66.95%`, reproducing the printed `67%` at zero decimals.
3. `chk-ind231-ihr-regions` (`REPRODUCED_CLEAN`). Constructing the six-by-two regional matrix `[[26, 3], [41, 6], [11, 2], [7, 4], [12, 7], [12, 35]]` yields row totals `[29, 47, 13, 11, 19, 47]`, column totals `[109, 57]` (grand total `166`), and exact reproduction of all eight printed zero-decimal percentages (`90%`, `87%`, `85%`, `64%`, `63%`, `26%`, `66%`, and `86%` of 194).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Indicator 2.1.3, the printed counts `491` and `114` sum cleanly to the headline `605` (`77%` of `789`), leaving `184` remaining cities (`23.32%`). Because `491/789 = 62.23%` (`62%`) and `114/789 = 14.45%` (`14%`), the component percentages sum to `76.68%` (`77%`), matching the headline `605 (77%)`. By contrast, the printed `28%` is roughly double the true share (`14.45%`), and adding `62% + 28%` would give `90%` (`710` cities), contradicting the headline `77%` (`605` cities).

## Falsification Checks & Alternative Explanations

Alternative denominators were tested to see whether `114` could correspond to `28%` of another printed count in Indicator 2.1.3. Dividing `114` by the `298` cities that had not completed an assessment (`789 - 491 = 298`) gives `38.26%`, not `28%`. Dividing `114` by `814` gives `14.00%`, not `28%`. A `28%` share of `789` would require `221` cities (`221/789 = 28.01%`), which contradicts both the printed count `114` and the headline sum `491 + 114 = 605`. Table `T1` (`199.0` billion hours in 2000 and `302.4` billion in 2019 across 13 named countries plus rest of world) was also checked and sums exactly to `199.0` and `302.4` with all 15 percentages matching at one decimal place. In Table `T2`, individual hazard rows sum to 120 studies and 107 events against `Total studies` (`81 + 6 + 27 = 114`) and `Total events` (`76 + 5 + 28 = 109`), which was not counted because individual multi-hazard studies (such as reference 58) and events with varied effects across columns (`*Anthropogenic influence had varied effects`) can span multiple cells.

## Limitations & Scope of Verdict

This audit covers selected indicator count-and-percentage partitions in Section 2 and Table 1 arithmetic in the main JATS XML; it does not audit the underlying ERA5 climate models, survey microdata, or the 137-page appendix. The verified `CONTINGENCY_MARGIN_IMPOSSIBILITY` discrepancy is localized to the single parenthetical `28%` printed for `114` of `789` cities in Indicator 2.1.3 and does not alter the headline finding that `605 (77%)` of `789` surveyed cities had completed or were undertaking climate risk assessments, nor the other Section 2 indicator totals.
