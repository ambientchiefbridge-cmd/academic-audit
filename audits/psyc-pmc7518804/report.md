# Audit Report: Prevalence of SARS-CoV-2 antibodies in a large nationwide sample of patients on dialysis in the USA: a cross-sectional study

- Work ID: `psyc-pmc7518804`
- Track: `psych-behavior`
- DOI: `10.1016/s0140-6736(20)32009-2`
- PMCID: `PMC7518804`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

The target is the nationwide cross-sectional seroprevalence study of 28,503 adult patients receiving dialysis in the USA in July, 2020, published in The Lancet (DOI 10.1016/s0140-6736(20)32009-2). The canonical source anchor is the PubMed Central JATS full text (`pmc_pmc7518804`), recorded with its SHA-256 hash in `source_snapshot.json`. No ClinicalTrials.gov trial registration number applies to this observational cross-sectional study.

Values below are taken directly from Table 1, Table 2, Table 3, and the Summary. The JATS XML includes three tables and four figure entries. No figure image or supplementary PDF appendix was parsed for numbers, so all verification uses printed XML text and table entries.

## Audited Claims & Verbatim Quotes

Four sets of claims were verified deterministically: two contingency cross-tabulations combining Table 1 sample denominators with Table 2 seropositive counts across US census regions and age groups, and two neighbourhood-level logistic regression odds ratios from the Summary.

In Table 1, the sampled counts (`n = 28,503`) by region are "Northeast 4536 (15·9%)", "South 10 939 (38·4%)", "Midwest 3763 (13·2%)", and "West 9265 (32·5%)". In Table 2, the corresponding seropositive counts and unweighted proportions are "Northeast 1231 27·1%", "South 474 4·3%", "Midwest 265 7·0%", "West 322 3·5%", and "Overall 2292 8·0%", footnoted as significant at `α<0·0001` by the Rao-Scott χ² test. For age, Table 1 reports `3303`, `11 541`, `10 220`, and `3439`, and Table 2 reports "18-44 291 8·8%", "45-64 958 8·3%", "65-79 807 7·9%", and "≥80 236 6·9%", footnoted as significant at `α<0·05`.

From the Summary, the odds ratio locators read "Residents of non-Hispanic Black and Hispanic neighbourhoods experienced higher odds of seropositivity (odds ratio 3·9 [95% CI 3·4-4·6] and 2·3 [1·9-2·6]," and "Residents of neighbourhoods in the highest population density quintile experienced increased odds of seropositivity (10·3 [8·7-12·2])".

## Deterministic Forensic Verification

1. `chk-t2-region-seroprev` (contingency). Combining the four regions into a `4 x 2` matrix of seropositive vs seronegative counts (`[1231, 3305]`, `[474, 10465]`, `[265, 3498]`, `[322, 8943]`), row sums match `[4536, 10939, 3763, 9265]`, column sums match `[2292, 26211]` (`N = 28,503`), and all four unweighted percentages (`27.1%`, `4.3%`, `7.0%`, `3.5%`) match at 1 decimal place. Unweighted Pearson χ² `p < 0.0001` aligns with the printed `<0.0001` threshold. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-age-seroprev` (contingency). Combining the four age strata (`[291, 3012]`, `[958, 10583]`, `[807, 9413]`, `[236, 3203]`), row sums match `[3303, 11541, 10220, 3439]`, column sums match `[2292, 26211]`, and all four unweighted percentages (`8.8%`, `8.3%`, `7.9%`, `6.9%`) reproduce at 1 decimal place. Unweighted χ² `p = 0.0124` falls below `0.05`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-or-black-zcta` (table_ratio_and_subgroup, `log_ratio_ci_midpoint`). The geometric midpoint of `[3.4, 4.6]` is `3.955`. Under 1-decimal bound rounding, feasible midpoints span `3.904` to `4.005`, overlapping `[3.85, 3.95)`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-or-density-q5` (table_ratio_and_subgroup, `log_ratio_ci_midpoint`). The geometric midpoint of `[8.7, 12.2]` is `10.302`, matching `10.3` at 1 decimal place. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each contingency check tests exact integer conservation across Table 1 denominators and Table 2 numerator counts. Because unweighted percentages in Table 2 are derived from integer counts over integer strata, sensitivity to rounding is zero on the totals and bounded by `±0.05` percentage points on percentages. On the odds ratios, the `10.3` density estimate sits within `0.002` of the log-scale midpoint `10.302`, while the `3.9` Black-neighbourhood odds ratio sits `0.055` below the midpoint of `[3.4, 4.6]` (`3.955`) and remains inside the bound-rounding overlap `[3.904, 3.950)`.

## Falsification Checks & Alternative Explanations

Additional checks were run on the remaining Table 1 and Table 2 rows and on Table 3 standardisation columns. All sex, race and ethnicity, and ZCTA majority rows in Table 2 sum to `2,292` seropositive individuals, and Table 1 missingness for ZCTA (`28,501` vs `28,503`) is explicitly footnoted as two individuals missing ZIP codes. In Table 3, the US adult standardised prevalence (`9.3%`) differs slightly from the `8989` per `100,000` figure (`8.989%`) in the same row, and ZCTA race/ethnicity per-100,000 figures (`31,061` for non-Hispanic Black vs `13.9%`) reflect the footnoted total-US denominator (`n = 326,274,356` including children) versus adult post-stratification weights; these standardisation definitions are disclosed in Table 1 and Table 3 footnotes and are not treated as arithmetic contradictions.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies strictly to the four verified Table 1/Table 2 contingency checks and Summary odds ratios. Post-stratification weighting calculations, Rao-Scott variance adjustments, Spearman correlations, and county-level mobility models rely on individual-level laboratory and census records not present in the JATS XML.
