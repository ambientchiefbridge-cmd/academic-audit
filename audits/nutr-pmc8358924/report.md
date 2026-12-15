# Audit Report: Measuring routine childhood vaccination coverage in 204 countries and territories, 1980–2019: a systematic analysis for the Global Burden of Disease Study 2020, Release 1

- Work ID: `nutr-pmc8358924`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00984-3`
- PMCID: `PMC8358924`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the Global Burden of Disease Study (GBD) 2020 Release 1 systematic analysis of routine childhood vaccination coverage across 204 countries and territories from 1980 to 2019, published in The Lancet in 2021 (DOI 10.1016/s0140-6736(21)00984-3, 261 citations in catalog metadata). The canonical source anchor is the full-text JATS XML retrieved from PMC (`pmc_pmc8358924`, SHA-256 recorded in `source_snapshot.json`).

The article contains zero inline `<table-wrap>` elements, five figures (`fig1` to `fig5`), and one Research in Context panel. No figure image was digitized, and all verified quantities come directly from the prose Results and Methods sections. The paper reports 55 326 input observations modeled via spatiotemporal Gaussian process regression (ST-GPR) with 95% uncertainty intervals (95% UIs). No clinical trial registration numbers appear in the text, and external reference lookup via OpenAlex returned HTTP 429 rate-limit responses, so reference-level citation checks were omitted.

## Audited Claims & Verbatim Quotes

Five sets of printed country counts and percentages were audited against deterministic contingency conservation.

1. Pre-2015 PCV3 and RotaC scale-up (`cesec130`): "of the 125 countries that introduced PCV into their routine immunisation schedules before 2015, 104 (83·2%) reached PCV3 coverage within five percentage points of DTP3 coverage by 2019; 57 (45·6%) of 79 achieved the equivalent for RotaC coverage."
2. Decadal DTP3 gains below 60% baseline (`cesec120`): "of 123 countries with DTP3 coverage lower than 60% in 1980, 106 (86·2%) had more than a ten-percentage-point gain by 1989. Similar patterns occurred in the next two decades, with 19 (48·7%) of 39 countries with DTP3 coverage lower than 60% increasing by at least ten percentage points from 1990 to 1999, as did 26 (76·5%) of 34 countries from 2000 to 2009."
3. GVAP 90% DTP3 attainment in 2010 and 2019 (`cesec140`): "In 2010, 121 (59·3%) of 204 countries and territories reached at least 90% mean coverage for DTP3 ... by contrast, in 2019, 109 (53·4%) of 204 countries and territories reached at least 90% mean coverage for DTP3".
4. GVAP 90% MCV1 and Pol3 attainment in 2010 and 2019 (`cesec140`): "as did 120 (58·8%) of 204 countries and territories for MCV1, and 117 (57·4%) of 204 countries and territories for Pol3 ... as did 124 (60·8%) of 204 countries and territories for MCV1, and 109 (53·4%) of 204 countries and territories for Pol3."
5. Sub-Saharan Africa any-vaccine target attainment in 2019 (`cesec140`): "with 19 (41·3%) of 46 locations meeting this mean target for any vaccine."

## Deterministic Forensic Verification

Five deterministic `contingency` checks were executed against the canonical XML.

1. `chk-rotac-pcv-pct` (contingency): Using the printed counts 104/125 for PCV3 and 57/79 for RotaC (`[[104, 21], [57, 22]]`), the PCV3 percentage 104/125 = 83.20% matches the printed 83.2% exactly. For RotaC, 57/79 equals 72.15% (72.2% at one decimal place), whereas the paper prints 45.6%, a 26.55-percentage-point gap. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-dtp3-decade-gains` (contingency): Counts 106/123 (86.2%), 19/39 (48.7%), and 26/34 (76.5%) all reproduce at one decimal place (exact 86.18%, 48.72%, and 76.47%). Verdict: `REPRODUCED_CLEAN`.
3. `chk-gvap-2010-2019-dtp3` (contingency): Counts 121/204 (59.3%) and 109/204 (53.4%) reproduce at one decimal place. Verdict: `REPRODUCED_CLEAN`.
4. `chk-gvap-2010-2019-mcv1-pol3` (contingency): Counts 120/204 (58.8%), 117/204 (57.4%), 124/204 (60.8%), and 109/204 (53.4%) all reproduce at one decimal place. Verdict: `REPRODUCED_CLEAN`.
5. `chk-ssa-any-vaccine` (contingency): Count 19/46 (41.30%) reproduces the printed 41.3% at one decimal place. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for the RotaC mismatch is direct denominator carryover across the two clauses of the same sentence. The first clause computes 104 / 125 = 83.20% using the PCV denominator of 125 countries. In the second clause, 57 / 125 equals 45.600% to three decimal places, matching the printed 45.6% exactly, whereas dividing 57 by the stated RotaC denominator of 79 countries produces 72.15% (72.2%). No rounding perturbation of integer numerator 57 or integer denominator 79 can yield 45.6%.

## Falsification Checks & Alternative Explanations

We checked whether an alternative denominator or missing-data subset could reconcile 57 and 45.6% under the stated 79-country group. The sentence states 79 countries as the denominator ("57 (45·6%) of 79"), and no subset of 79 yields 45.6% with numerator 57. Conversely, 125 is the exact integer denominator of the immediately preceding PCV clause, and 57 / 125 = 45.6% without rounding error. We also verified that the paper's 95% UIs derive from ST-GPR posterior draws rather than frequentist Wald intervals and therefore excluded modeled coverage UIs from symmetry testing.

## Limitations & Scope of Verdict

This audit verified five printed country-count and percentage sets in the main JATS XML text; supplementary tables (`table S7`, `figures S14–S31`) and figure graphics were not part of the verified source snapshot, and reference DOIs were not checked due to OpenAlex HTTP 429 limits. What still stands: the core ST-GPR vaccine coverage trends from 1980 to 2019, the zero-dose child counts (56.8 million in 1980 to 14.5 million in 2019), and all audited GVAP 90% target-attainment counts across 204 locations remain intact, as the confirmed arithmetic mismatch affects only the single printed percentage for RotaC catch-up among 79 countries.
