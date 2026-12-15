# Audit Report: Assessing COVID-19 pandemic policies and behaviours and their economic and educational trade-offs across US states from Jan 1, 2020, to July 31, 2022: an observational analysis

- Work ID: `nutr-pmc10036128`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(23)00461-0`
- PMCID: `PMC10036128`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is an observational ecological regression analysis across 50 US states and Washington, DC, evaluating COVID-19 outcomes, policies, behaviours, and economic and educational trade-offs from January 1, 2020, to July 31, 2022, published in The Lancet in 2023 (DOI 10.1016/s0140-6736(23)00461-0, 187 citations in catalog metadata). The canonical source anchor is the full-text JATS XML (`pmc_pmc10036128`, SHA-256 recorded in `source_snapshot.json`).

The XML contains eight figures (`fig1` to `fig8`), one Research in Context panel, and zero inline `<table-wrap>` elements. Effect estimates are paired with 95% uncertainty intervals (95% UIs) derived from 10 000 simulation draws combining 100 IHME COVID-19 outcome draws with 100 regression variance-covariance draws. The Methods link to the IHME GitHub organization rather than a pinned repository commit, and OpenAlex reference lookups returned HTTP 429 rate limits and were omitted.

## Audited Claims & Verbatim Quotes

Five deterministic checks were audited from Results (`cesec100`) and Methods (`cesec70`):

1. Poverty rate association (`cesec100`): "An increase of one SD (2·6%) from the mean US poverty rate (12·3%) was associated with a 23·3% (95% UI 14·8–32·5) increase in the cumulative death rate."
2. Income inequality association (`cesec100`): "The same analysis for income inequality found an increase of one SD (0·02) from the mean (0·5) to be associated with an 11·6% (2·7–21·3) increase in the cumulative death rate."
3. Healthcare Access and Quality (HAQ) Index association (`cesec100`): "an increase of one SD (3·3 points) from the mean of the HAQ Index (86·9 points) was associated with an 18·6% (12·4–24·6) reduction in the cumulative death rate."
4. Uninsured population association (`cesec100`): "Increases in the proportion of people without health insurance were also associated with an increase in the cumulative death rate (16·7% [8·5–25·8] for a one SD [0·03] increase over the mean [0·08])."
5. Full-text assistant-boilerplate screen (`cesec70` anchor).

## Deterministic Forensic Verification

All five deterministic checks returned clean verdicts:

1. `chk-reg-poverty` (regression_consistency): Point estimate 23.3% sits inside [14.8%, 32.5%]. Verdict: `REPRODUCED_CLEAN`.
2. `chk-reg-inequality` (regression_consistency): Point estimate 11.6% sits inside [2.7%, 21.3%]. Verdict: `REPRODUCED_CLEAN`.
3. `chk-reg-haq` (regression_consistency): Point estimate 18.6% reduction sits inside [12.4%, 24.6%]. Verdict: `REPRODUCED_CLEAN`.
4. `chk-reg-uninsured` (regression_consistency): Point estimate 16.7% sits inside [8.5%, 25.8%]. Verdict: `REPRODUCED_CLEAN`.
5. `chk-llm-residue` (llm_and_reference_forensics, `llm_prompt_residue`): Full JATS XML text scan found zero conversational assistant prompt or refusal artifacts. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because the Methods construct each 95% UI from the 2.5th and 97.5th percentiles of 10 000 draws combining non-linear log-outcome draws with parameter draws, point estimates and upper/lower bounds are not expected to satisfy additive linear-scale symmetry. Consequently, deterministic verification tested strict interval containment of each printed effect estimate inside its printed 95% UI and avoided imposing symmetric Wald SE assumptions.

## Falsification Checks & Alternative Explanations

Continuous US state-level predictor means and SDs (such as mean poverty 12.3% with SD 2.6%, or mean education 12.7 years with SD 0.3) are continuous ecological averages and were excluded from integer GRIM/GRIMMER testing.

Discrepancy seen in prose but not counted as a kernel failure: in `cesec100`, the paper states that "the highest standardised cumulative death rate (in Arizona) was still 399·6% (279·6–477·6) higher than the lowest standardised cumulative death rate (in Hawaii)" while reporting standardised rates of 581 per 100 000 (509–672) for Arizona and 147 per 100 000 (127–196) for Hawaii. The ratio 581 / 147 equals 3.952 (matching the Discussion's phrasing "nearly four-fold differences"), which corresponds to a 295.2% relative excess (`(581 - 147) / 147`), whereas 399.6% reflects the rate ratio minus zero rather than minus one (`~400%` of Hawaii vs `~300%` higher than Hawaii). Utah's and West Virginia's percentage comparisons in the immediately preceding sentences use standard `(A - B) / B` relative percent change (+112.8% and -44.0%).

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict is limited to interval containment across the four audited mortality regression estimates and full-text assistant-residue screening. Supplementary appendix regression tables (pp 67–77), GHDx data files, and unpinned GitHub scripts were not part of the verified snapshot.
