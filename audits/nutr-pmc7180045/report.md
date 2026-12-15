# Audit Report: Health sector spending and spending on HIV/AIDS, tuberculosis, and malaria, and development assistance for health: progress towards Sustainable Development Goal 3

- Work ID: `nutr-pmc7180045`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30608-5`
- PMCID: `PMC7180045`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the Global Burden of Disease Health Financing Collaborator Network analysis of domestic health spending, disease-specific spending on HIV/AIDS, tuberculosis, and malaria, and development assistance for health (DAH) in relation to Sustainable Development Goal 3 (SDG3), published in The Lancet (DOI `10.1016/s0140-6736(20)30608-5`) and catalogued under the `nutrition-epi` track. The canonical source anchor is the PMC JATS XML full text (`pmc_pmc7180045`), verified by SHA-256 hash in `source_snapshot.json`.

All numerical figures reported below are printed values from the JATS XML unless labelled as derived. The manuscript estimates health spending for 195 countries and territories (1995–2017, projected to 2030), HIV/AIDS and tuberculosis spending for 135 low-income and middle-income countries (LMICs; 2000–17), and malaria spending for 106 malaria-endemic countries (2000–17). The JATS file includes two tables (`tbl1` and `tbl2`) and six figure entries. No figure image was digitized, and no supplementary appendix file was audited.

## Audited Claims & Verbatim Quotes

Three country-count and percentage statements in the Results section (`.//sec[@id='cesec120']`) were anchored verbatim in `proof.json`. First, for tuberculosis across 135 LMICs: "122 (90%) of 135 low-income and middle-income countries saw decreases in tuberculosis incidence between 2000 and 2017... We saw substantial variation in spending patterns over time, with 113 (84%) of 135 countries increasing spending and 22 (16%) countries decreasing tuberculosis spending per capita." Second, for malaria across 106 malaria-endemic countries: "102 (96%) of 106 countries are low-income or middle-income countries" and "spending in 63 (59%) of 106 countries increased ( figure 3 )." Third, for universal health coverage (UHC) across 195 countries and territories: "Since 2015, spending increased in 166 (85%) of 195 countries and universal health service coverage increased in 188 (96%) countries (data not shown)."

## Deterministic Forensic Verification

Three checks were executed with the repository's deterministic `contingency` kernel.

1. `chk-tb-135-lmics`. Both reported rows (`122` vs `13` for incidence change; `113` vs `22` for spending change) sum to `135` LMICs, and all three printed integer percentages (`122/135 = 90.37% -> 90%`, `113/135 = 83.70% -> 84%`, `22/135 = 16.30% -> 16%`) reproduce exactly at zero decimals. Verdict: `REPRODUCED_CLEAN`.
2. `chk-malaria-106-countries`. Both rows (`102` vs `4` LMIC status; `63` vs `43` spending increase since 2015) sum to `106` countries, and both printed integer percentages (`102/106 = 96.23% -> 96%`, `63/106 = 59.43% -> 59%`) reproduce exactly at zero decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-uhc-195-countries`. Both rows (`166` vs `29` spending increase; `188` vs `7` UHC service coverage increase) sum to `195` countries and territories, and both printed integer percentages (`166/195 = 85.13% -> 85%`, `188/195 = 96.41% -> 96%`) reproduce exactly at zero decimals. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All three verified checks test exact integer count conservation and zero-decimal percentage rounding against the stated country denominators (`135`, `106`, and `195`). Across all seven checked percentages (`90%`, `84%`, `16%`, `96%`, `59%`, `85%`, `96%`), the exact ratio falls within `0.41` percentage points of the printed integer, consistent with standard rounding to the nearest whole percent.

## Falsification Checks & Alternative Explanations

Two uncertainty-interval printing errors were observed outside the deterministic kernel's check types and are recorded here as uncounted observations:

1. Table 2 (`tbl2`), Bermuda 2030 health spending share of GDP: For Bermuda in 2030 under `Total health spending per GDP, %`, Table 2 prints `25·3% (5·0–18·6)`, where the point estimate `25.3%` exceeds the upper 95% UI bound `18.6%`. By comparison, Bermuda's 2017 GDP share is printed as `6·4% (4·7–9·4)` and per-capita spending increases modestly from `$7027` (`5973–8208`) in 2017 to `$8358` (`6986–9870`) in 2030, suggesting a typographical transposition or misprint in the 2030 GDP percentage or its UI.
2. Results prose, malaria annualised spending growth (`2000–17`): Results state that "Spending on malaria increased annually by 7·96% (95% UI 8·20–7·74) from $1·4 billion (1·3–1·5) in 2000 to $5·1 billion (4·9–5·4) in 2017", where the 95% UI bounds (`8.20–7.74`) are printed in descending rather than ascending order (`7.74–8.20`); the compound annualised growth implied by `$1.4` billion to `$5.1` billion over 17 years is `7.90%`, consistent with `7.96%`.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies strictly to the three country-count and percentage checks in `proof.json`. It does not audit the underlying IHME spatiotemporal Gaussian process regression spending models, purchasing-power-parity conversions, or 2030 projections across all 195 territories in Table 2. Because the repository kernel does not validate uncertainty-interval containment or bound ordering, the Bermuda Table 2 discrepancy and the inverted malaria UI bounds are reported here as uncounted observations.
