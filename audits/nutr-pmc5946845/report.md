# Audit Report: Spending on health and HIV/AIDS: domestic health spending and development assistance in 188 countries, 1995-2015

- Work ID: `nutr-pmc5946845`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)30698-6`
- PMCID: `PMC5946845`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the Global Burden of Disease (GBD) Health Financing Collaborator Network study published in The Lancet on May 5, 2018 (DOI 10.1016/s0140-6736(18)30698-6). The study estimates domestic health spending (1995-2015), development assistance for health (1990-2017), and HIV/AIDS spending by source and function (2000-2015) across 188 countries. The sole canonical source anchor is the PubMed Central JATS XML full text (`pmc_pmc5946845`), recorded with its SHA-256 hash in `source_snapshot.json`.

All numerical figures analyzed come from the JATS XML Results text and Tables 1 and 2. Consistent with audit rules, GBD 95% uncertainty intervals (95% UIs) are not tested as symmetric Wald confidence intervals.

## Audited Claims & Verbatim Quotes

Four claims were verified:

1. Country coverage in Table 1 (`table-wrap[@id='tbl1']`) and Table 2 (`table-wrap[@id='tbl2']`), both spanning 188 countries ("Country Afghanistan 168 (160 to 174) 10·2% (9·7 to 10·6) 5·6% (5·5 to 5·9) 0·7% (0·5 to 1·0) 76·6% (75·3 to 77·5) 17·1% (16·4 to 17·9) 2·5% (0·9 to 3·7) Albania 848").
2. Table 2 2015 HIV/AIDS spending totals by World Bank income group (`table-wrap[@id='tbl2']`): "Global Total 48 863·9 (45 218·0 to 54 197·3) 1374·8 (1272·2 to 1524·8) 61·0% (55·1 to 65·1) 2·8% (0·9 to 6·9) 6·5% (3·5 to 10·5) 29·7% (26·7 to 32·0) 55·8% (53·3 to 57·9) 19·0% (17·6 to 20·6) World Bank income group High-income countries 16"
3. Results prose income-group shares of global HIV/AIDS spending (`sec[@id='cesec120']`): "High-income countries account for 33·3% (95% UI 30·9–35·8) of total global HIV/AIDS spending but comprise 1·3% of the burden, as measured by disability-adjusted life-years, and 9·4% of the people living with HIV globally ( figure 7 ). In low-income countries, where 32·8% of HIV/AIDS burden occurs and 29·2% of HIV-positive people live, spending on HIV/AIDS constitutes 16·4% (15·4–17·5) of global spending ("
4. Full-text XML integrity screened against the Methods section (`sec[@id='cesec70']`): "We reported health spending for each country, income group, and geographical region. We used 2017 World Bank income groups and GBD Study 2016 regions to categorise all years of data. 21 , 22 We aggregated rates by calculating total spending for the income group or region relative to the total income, number of prevalent cases, or health spending for the group or region. These measures reflect the income group or region as a whole, rather than reflecting the average of the nations that make up the group or region."

## Deterministic Forensic Verification

Four checks were executed with the repository's forensic kernels:

1. `chk-t1-t2-country-conservation` (economics_forensics). Table 1 and Table 2 each contain exactly 188 country rows, matching the 188-country study scope with zero discrepancy. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-hiv-spending-conservation` (supplement_conservation). Representing Table 2's 2015 HIV/AIDS spending in exact `$0.1 million` integer units, the four World Bank income groups (`162 913 + 147 058 + 98 413 + 80 255`) sum exactly to the Global Total `488 639` (`$48 863.9` million). Verdict: REPRODUCED_CLEAN.
3. `chk-t2-hiv-spending-shares` (contingency). Using those Table 2 totals, high-income HIV/AIDS spending is `16 291.3 / 48 863.9 = 33.340%` (`33.3%`) and low-income spending is `8025.5 / 48 863.9 = 16.424%` (`16.4%`), matching both figures printed in Results (`sec[@id='cesec120']`). Verdict: REPRODUCED_CLEAN.
4. `chk-xml-llm-prompt-residue` (llm_and_reference_forensics). Scanning the full JATS XML detected zero LLM prompt or refusal residue. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across Table 2's seven GBD super-regions, 2015 HIV/AIDS spending (`2514.1 + 16 131.5 + 5171.9 + 1120.3 + 2219.9 + 3730.1 + 17 976.0 = 48 863.8` million) agrees with Global `48 863.9` million within `0.1` million rounding across seven terms. The Results text ratios of development assistance for health to government spending (`32.3% / 21.6% = 1.50` in low-income and `3.1% / 31.9% = 0.097 -> 0.1` in lower-middle-income countries; `85.0% / 11.0% = 7.73 -> 7.7` and `60.1% / 31.6% = 1.90 -> 1.9` for HIV/AIDS) also match Table 1 and Table 2.

## Falsification Checks & Alternative Explanations

In Table 1, Cote d'Ivoire's four financing shares sum to `99.3%` (`34.2 + 3.2 + 47.5 + 14.4`) and Czech Republic's to `99.6%` (`72.7 + 2.6 + 24.3 + 0.0`), while in Table 2 Greece prints `0 0.0%` (leading stray `0` before `0.0%`) in the DAH column (`95.3 + 0.1 + 4.5 + 0.0 = 99.9%`). Small sub-1% share gaps in GBD output tables can arise from reporting posterior draw medians/means with independent rounding and are not flagged as errors.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict verifies internal conservation across Table 1, Table 2, and Results prose. It does not re-estimate spatiotemporal Gaussian process regression models or verify raw National Health Accounts and National AIDS Spending Assessments data points.
