# Audit Report: Cost-Benefit Analysis versus Cost-Effectiveness Analysis from a Societal Perspective in Healthcare.

- Work ID: `appl-pmc10001534`
- Track: `applied-econ`
- DOI: `10.3390/ijerph20054637`
- PMCID: `PMC10001534`
- Journal: International Journal of Environmental Research and Public Health (2023)

## Target Work & Canonical Source Anchors

- `pmc_pmc10001534` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10001534&retmode=xml` (cached JATS XML used for every quotation in this bundle)

The article is a methods paper. It argues that cost-benefit analysis (CBA) is the more relevant economic evaluation when the perspective is societal, and it illustrates this with five dementia interventions evaluated in the National Alzheimer's Coordinating Center (NACC) panel. Its numerical content is five tables of costs, effects, ratios and net benefits, plus arithmetic in the text. Supplementary files and the cited source studies are not in the cached source and were not retrieved, so the inputs taken from those sources are outside this audit.

## Audited Claims & Verbatim Quotes

The audited claims are the cost-effectiveness ratios in Table 1, the cost-utility ratios in Table 2, the net-benefit columns in Tables 4 and 5, and the figures given in the text for nursing-home effects and budget totals.

Table 1 prints the nursing-home row as "Avoiding Nursing Homes 3.2367 USD 54,545 * USD 16,892 *". The text states: "Table 1 informs the decision-maker that residing in a nursing home actually increases dementia symptoms by 3.3267 points." Section 2 also states: "the cumulative sum totals $8705. For a budget of $20,000, hearing aids would be added (making the total $17,2037)."

Table 1 prints costs of USD 1400 (education), USD 765 (corrective lenses), USD 6540 (Medicare eligibility) and USD 8498 (hearing aids). Those four costs are the inputs to the budget total.

## Deterministic Forensic Verification

One claim was sealed. It is a claim_consistency matched check, and it fails.

The first compares the nursing-home symptom effect in the text (3.3267 points) with Table 1 (3.2367 points). The text attributes the value to Table 1 and describes the same contrast as the table's avoidance row. The difference is 0.0900 points (derived). At four decimals, a match allows a difference of no more than 0.0001 points, so this is a failure by a factor of 900. The two values differ by swapping the first two decimal digits (2 and 3), which is a transposition. This check is chk-nh-symptom-effect-text-vs-table1.

The budget total was not sealed. The four Table 1 costs sum to 1400 + 765 + 6540 + 8498 = 17203 (derived), and the text prints 17,2037, which has one extra digit. The kernel's flow mode requires exhaustive disjoint stages of one unit, and four different interventions' costs are not stages of a single flow, so no kernel mode tests this sum. The mismatch is reported as an observation with no sealed check.

Rows run and sealed: 1 sealed check, which fails. Rows recomputed by hand but not sealed: 4 Table 1 ratios outside the nursing-home row (education, corrective lenses, Medicare eligibility, hearing aids), 3 Table 2 cost-utility ratios, 1 footnote conversion check (two QALY conversions), 1 per-capita footnote conversion, 4 Table 4 net-benefit subtractions, 1 Table 4 text figure, 7 Table 5 net-benefit subtractions, and 1 text tax-adjustment figure. All of these reproduce to the printed precision, except the nursing-home ratio below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the text-table difference, the derived difference is 0.0900 points. The two printed values cannot both be right for the same contrast, and the gap is a transposition of adjacent decimal digits rather than a rounding difference. The text reports the value as an increase for residing in a nursing home, and Table 1 reports the same magnitude as a reduction for avoiding one. Under the paper's own framing the magnitudes should be identical. The printed cost-effectiveness ratio for the same row does not settle the question: 54,545 / 3.2367 gives 16,852.0 (derived), not the printed 16,892, and 54,545 / 3.3267 gives 16,396.1 (derived).

For the budget total, which is not sealed, the four printed costs sum to 17,203 (derived), and the same paragraph gives a later total of $71,748 that equals 17,203 + 54,545 (derived). Both values therefore support 17,203 as the intended cumulative cost, and the printed 17,2037 is an extra digit.

No alternative denominator, scale or adjustment is stated for either value. No printed subset of the Table 1 costs reaches 172,037, because all five printed costs together total 71,748 (derived).

## Falsification Checks & Alternative Explanations

For each sealed check, the matched context and alternative explanations were recorded. For the nursing-home effect, the text and Table 1 both describe the same contrast, and no other printed table or footnote gives 3.3267 or 3.2367 for it. The paper states no time horizon, adjustment or population for either value, so no benign alternative can be tested from the cached source. For the budget total, the sentence refers to the four interventions listed in Table 1, and no subset of the printed costs gives 172,037.

The nursing-home cost-effectiveness ratio was not sealed. No kernel mode checks cost-effectiveness arithmetic, so the row is reported as unsealed. Its discrepancy is one digit, in the third significant place of the ratio (16,892 printed, 16,852.0 derived). The inputs of that ratio, the cost of USD 54,545 and the effect of 3.2367, are both printed and both reproduce the cost footnote (0.06 trillion / 1.1 million = 54,545.45, derived).

Table 1 says the nursing-home row is the least cost-effective of the five interventions. That ranking depends on the ratio, so the ranking is not tested here for the nursing-home row beyond the one-digit discrepancy.

Table 5 prints the nursing-home benefit as "1700,000". The subtraction with the negative cost sign reproduces (1,700,000 + 54,545 = 1,754,545, derived), so the stray comma is a formatting error with no arithmetic effect.

## Limitations & Scope of Verdict

The verdict covers one sealed claim_consistency check and the arithmetic that was recomputed by hand. The paper's benefit figures in Table 4 depend on QALY estimates from another study, and the league table in Table 3 depends on a 1990 UK source and conversion factors that the paper does not print. Those inputs were not retrieved and were not tested. The paper's main argument does not depend on the two sealed figures, and the headline impact of both is recorded as does_not_affect_headline. That judgment rests on the paper's own description of how the figures are used and does not evaluate the argument itself.
