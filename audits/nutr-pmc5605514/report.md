# Audit Report: Global, regional, and national under-5 mortality, adult mortality, age-specific mortality, and life expectancy, 1970-2016

- Work ID: `nutr-pmc5605514`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)31833-0`
- PMCID: `PMC5605514`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the GBD 2016 all-cause mortality and life-expectancy systematic analysis (1970–2016 across 195 countries and territories) published in The Lancet (DOI `10.1016/s0140-6736(17)31833-0`, PMCID `PMC5605514`). The canonical source anchor is the full-text JATS XML (`pmc_pmc5605514`), hashed in `source_snapshot.json`.

The XML contains two large geographic tables (`tbl1` and `tbl2`) and nine figure entries. Table 1 presents 2016 stillbirth rates, neonatal, post-neonatal, child (1–4 years), and under-5 mortality rates per 1000 livebirths alongside total stillbirths, total under-5 deaths, and annualised rates of change. Table 2 presents 2016 male and female life expectancy at birth and at age 65 years, age-standardised death rates, and total deaths.

## Audited Claims & Verbatim Quotes

Four statistical claims were anchored verbatim to Methods (`cesec130`) and Discussion (`cesec260`, `cesec330`):

1. Methods (`cesec130`): `"Alternative approaches to equal weighting, such as principal components analysis, yielded results that were correlated (Pearson correlation 0·994, p<0·0001"`
2. Methods (`cesec130`): `"The correlation between the SDI computed for GBD 2016 with these updated methods and that calculated for GBD 2015 was 0·977 (p<0·0001)."`
3. Discussion (`cesec330`): `"the most recent estimates from IGME are strongly correlated (Pearson correlation 0·982, p<0·0001) with those of GBD 2016"`
4. Discussion (`cesec260`): `"mortality rates in men aged 25–49 years increased in 32 (16%) of 195 countries; for women in this age range, mortality rates increased in 18 (9%) countries."`

## Deterministic Forensic Verification

1. `chk-nhst-sdi-pca-corr` (`nhst`): Testing `r = 0.994` at `df1 = 193` (`N = 195`) yields `t = 126.26` and exact two-sided `p < 1e-100`, matching `p < 0.0001`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-nhst-sdi-gbd2015-corr` (`nhst`): Testing `r = 0.977` at `df1 = 193` yields `t = 63.67` and exact two-sided `p < 1e-100`, matching `p < 0.0001`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-nhst-igme-corr` (`nhst`): Testing `r = 0.982` at `df1 = 193` yields `t = 72.23` and exact two-sided `p < 1e-100`, matching `p < 0.0001`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-adult-mortality-increase-pct` (`contingency`): Evaluating `32/195` (`16.41% -> 16%`) and `18/195` (`9.23% -> 9%`) confirms zero-decimal percentage rounding and exact 195-country margin conservation. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We also checked regional aggregation across the seven GBD super-regions in Tables 1 and 2. In Table 1, stillbirths across the five SDI groups sum exactly to the global total (`36.7 + 145.3 + 276.8 + 847.9 + 409.5 = 1716.2` thousand), and under-5 deaths across the seven super-regions (`62.8 + 77.6 + 185.2 + 422.4 + 357.1 + 1240.5 + 2654.3 = 4999.9` thousand) agree within 0.1 thousand of the printed global total `4999.8` thousand. In Table 2, male total deaths across the seven super-regions sum to `30 003.1` thousand versus `30 003.0` thousand global, and female total deaths sum to `24 710.4` thousand versus `24 710.4` thousand global (exact to 0.1 thousand).

If the SDI or IGME correlations in Methods and Discussion had included subnational locations rather than only the 195 national units (`df = 193`), the degrees of freedom would increase, making `p < 0.0001` even stronger; `p < 0.0001` holds conservatively at `N = 195`.

## Falsification Checks & Alternative Explanations

In Table 1, the printed under-5 mortality rate (`38.4` per 1000 livebirths globally) is slightly smaller than the arithmetic sum of neonatal (`16.7`), post-neonatal (`11.7`), and child (`10.5`) rates (`38.9`). That difference is expected from demographic probability composition (`1 - (1 - q_nn)(1 - q_pn)(1 - q_ch)`) across conditional survival intervals rather than simple addition, and is not flagged as an error.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the three Pearson correlation NHST claims, the `32/195` and `18/195` adult-mortality country counts, and the observed global-versus-super-region death sums in Tables 1 and 2. It does not independently recompute GBD model life tables, spatiotemporal Gaussian process regressions, or Bayesian 95% uncertainty intervals.
