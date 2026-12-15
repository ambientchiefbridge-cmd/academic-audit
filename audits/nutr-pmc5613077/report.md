# Audit Report: Population health and regional variations of disease burden in Japan, 1990-2015: a systematic subnational analysis for the Global Burden of Disease Study 2015

- Work ID: `nutr-pmc5613077`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)31544-1`
- PMCID: `PMC5613077`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the Global Burden of Disease Study 2015 subnational analysis of mortality, disability-adjusted life-years (DALYs), life expectancy, healthy life expectancy (HALE), and attributable risks across Japan's 47 prefectures from 1990 to 2015, published in The Lancet (DOI `10.1016/s0140-6736(17)31544-1`, PMCID `PMC5613077`). The canonical source anchor is the JATS XML full text (`pmc_pmc5613077`), whose SHA-256 digest is stored in `source_snapshot.json` and matches live NCBI E-utilities retrieval.

All printed figures reported below come from the JATS XML full text, which contains zero inline XML tables and six figures. For falsification and sensitivity checks, the supplementary appendix (`mmc1.pdf`, Web Tables 2A and 4) was also inspected outside the canonical snapshot.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to two passages in the Results section (`sec[@id='cesec90']`) alongside methodological definitions in `sec[@id='cesec30']` and `sec[@id='cesec70']`:

1. Risk-attributable 2015 DALY shares: "Nationally, behavioural risk factors made a greater contribution to DALYs in 2015 (25·2% of total DALYs [22·9–27·7]) than metabolic risks (16·4% [15·2–17·6]) or environmental and occupational risks (4·4% [3·9–4·1])."
2. Prefecture-level correlations with age-standardised death rates: "Their Pearson's correlation coefficients were all very small (0·12, 0·10, 0·02, and −0·05, respectively), indicating very weak correlations, and there were no statistically significant relationship between them with small regression coefficient of 0·01, −0·05, 0·00, and −0·08, respectively."
3. Uncertainty interval definition (`sec[@id='cesec30']`): "Our estimates for each measure (eg, deaths, DALYs, life expectancy) depend on the Bayesian approach and, unless noted otherwise, 95% uncertainty intervals (UIs)—also known as credible intervals—are presented along with them."

## Deterministic Forensic Verification

One check confirmed a mathematical containment error (`FINDING_CONFIRMED`, code `REGRESSION_CI_STAT_IMPOSSIBILITY`), while four sibling checks returned `REPRODUCED_CLEAN`:

1. `chk-daly-env-risks-ui-containment` (`regression_consistency`, `REGRESSION_CI_STAT_IMPOSSIBILITY`): The reported environmental and occupational risk share of 2015 total DALYs is 4.4%, whereas its printed 95% uncertainty interval is `[3.9, 4.1]`. The point estimate exceeds the upper bound of its own uncertainty interval by 0.3 percentage points (implied interval midpoint 4.0%, derived).
2. `chk-daly-behav-risks-ui` (`regression_consistency`, `REPRODUCED_CLEAN`): The behavioural risk factor DALY share (25.2%) lies strictly inside its 95% UI `[22.9, 27.7]` (midpoint 25.3%, derived).
3. `chk-daly-metab-risks-ui` (`regression_consistency`, `REPRODUCED_CLEAN`): The metabolic risk factor DALY share (16.4%) lies at the exact midpoint of its 95% UI `[15.2, 17.6]`.
4. `chk-nhst-expenditure-r` (`nhst`, `REPRODUCED_CLEAN`): Across Japan's 47 prefectures (`df = 45`), Pearson `r = 0.12` for per-capita health expenditure yields two-sided `p = 0.4217` (derived), consistent with non-significance (`p >= 0.05`).
5. `chk-nhst-phn-r` (`nhst`, `REPRODUCED_CLEAN`): Across 47 prefectures (`df = 45`), Pearson `r = -0.05` for public health nurses yields two-sided `p = 0.7385` (derived), consistent with non-significance (`p >= 0.05`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under standard one-decimal rounding, any true upper bound that prints as `4.1` lies in `[4.05, 4.15)`, and any true point estimate that prints as `4.4` lies in `[4.35, 4.45)`. Even at the extreme opposing edges of those rounding intervals, `4.35 - 4.15 = 0.20` percentage points remains strictly positive, so rounding cannot reconcile `4.4% [3.9–4.1]`. In the Discussion (`sec[@id='cesec100']`), the authors repeat `4.4%` for environmental and occupational DALYs (`environmental and occupational risks (DALYs 4·4%; mortality 6·7%)`), suggesting that `4.1` in `[3·9–4·1]` is most plausibly a transcription or typographical error for a higher upper bound (such as `4.9` or `5.1`), or else `4.4%` was misprinted.

## Falsification Checks & Alternative Explanations

We checked whether posterior skewness in Bayesian GBD draws could place a posterior mean above the 97.5th percentile. For 97.5% of draws near `[3.9, 4.1]` (mean ~4.0%) to shift the overall mean to 4.4%, the top 2.5% tail would need an average exceeding 20%, which is incompatible with the corresponding environmental/occupational mortality share of 6.7% (95% UI 5.4–8.2). Moreover, `cesec30` notes that GBD 2015 estimates depend on 1000 posterior draws (`2.5th to 97.5th percentiles`), and all other risk-factor shares in `cesec90` sit centrally within their UIs.

Two further discrepancies were observed in the prose and supplementary tables and are recorded without being counted as separate kernel findings:
- In `sec[@id='cesec90']`, physician density has a printed Pearson correlation of `r = 0.10` alongside a printed univariate linear regression slope of `-0.05`. In univariate OLS (`b = r * SD_y / SD_x`), `r` and `b` must share the same sign. Recomputation from the supplementary appendix (`Web Table 2A` 2015 mortality and `Web Table 4` 2014 workforce across all 47 prefectures) reproduces the paper's printed means and SDs (`US$2246 [SD 311]`, `237 [39]`, `957 [178]`, `47 [12]`), but yields Pearson correlations of `0.0018`, `-0.1616`, `-0.0638`, and `-0.1401` and univariate slopes of `0.0001`, `-0.1045`, `-0.0091`, and `-0.2965` (all still non-significant, `p = 0.28` to `0.99`).
- In `sec[@id='cesec100']`, the Discussion writes that gaps in life expectancy and HALE widened "from 2·5 to 3·1 years in 1990 and from 2·3 to 2·7 years in 2015", inverting the pairing reported in Results (`2.5` to `3.1` years for life expectancy from 1990 to 2015; `2.3` to `2.7` years for HALE from 1990 to 2015).

## Limitations & Scope of Verdict

This audit establishes one localized interval-containment error (`4.4% [3.9–4.1]`) and notes an internal correlation/slope sign mismatch (`r = 0.10` vs `b = -0.05`) alongside supplementary table differences. As stated in `what_still_stands`, these localized discrepancies do not overturn the paper's headline findings on Japan's 4.2-year life expectancy gain, widening prefectural variation, or the predominance of behavioural and metabolic risk factors. The JATS XML records that the online version was corrected on Sept 21, 2017, but both anomalies remain present in the archived PMC XML.
