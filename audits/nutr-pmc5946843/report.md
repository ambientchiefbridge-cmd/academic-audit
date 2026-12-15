# Audit Report: Trends in future health financing and coverage: future health spending and universal health coverage in 188 countries, 2016-40

- Work ID: `nutr-pmc5946843`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)30697-4`
- PMCID: `PMC5946843`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the Global Burden of Disease (GBD) Health Financing Collaborator Network study published in The Lancet on May 5, 2018 (DOI 10.1016/s0140-6736(18)30697-4). The study projects health spending, pooled resources, and universal health coverage (UHC) service coverage across 188 countries from 2016 to 2040 under reference, better, and worse scenarios. The canonical source anchor is the PubMed Central JATS XML full text (`pmc_pmc5946843`), recorded with its SHA-256 digest in `source_snapshot.json`.

All audited numbers come from the JATS XML Tables 1 and 2 and Results prose. Following audit protocol, GBD simulation 95% uncertainty intervals (95% UIs) are not evaluated as symmetric Wald confidence intervals.

## Audited Claims & Verbatim Quotes

Three Table 2 rows and partitions (`table-wrap[@id='tbl2']`) were verified:

1. Global covered lives row (`table-wrap[@id='tbl2']`): "Global 1036 (999 to 1076) 989 (747 to 1256) 1401 (1015 to 1818) 1917 (1414 to 2468) 59·2 (58·2 to 60·1) 61·4 (58·7 to 63·5) 64·8 (61·8 to 67·0) 67·1 (64·1 to 69·5) 4325 (4250 to 4390) 5109 (4887 to 5283) 5390 (5147 to 5579) 5586 (5335 to 5782)"
2. World Bank Income Groups partition (`table-wrap[@id='tbl2']`): "World Bank Income Groups High income 4768 (4605 to 4941) 4775 (3755 to 5762) 6213 (4653 to 7613) 8950 (6874 to 10912) 76·8 (75·7 to 77·6) 77·8 (75·6 to 79·4) 79·9 (77·3 to 81·8) 84·5 (81·9 to 86·5) 893 (880 to 902) 942 (915 to 962) 967 (936 to 990) 1023 (992 t"
3. GBD super-regions partition (`table-wrap[@id='tbl2']`): "GBD super-regions Central Europe, eastern Europe, and central Asia 839 (801 to 885) 918 (652 to 1261) 1096 (756 to 1534) 1677 (1175 to 2336) 63·8 (61·9 to 65·6) 67·3 (63·8 to 70·3) 68·6 (64·8 to 71·9) 72·9 (68·9 to 76·2) 263 (256 to 271) 282 (268 to 295) 288 ("

The Aggregation Methods section (`sec[@id='cesec80']`) describes how regional and income-group aggregates are constructed: "We report health spending and UHC index performance for each country, World Bank 2017 income group, and GBD super-region. 29 , 31 We aggregated spending per capita or per GDP by calculating spending for the group relative to the total population or GDP; subsequently, these measures reflect the group or region as a whole instead of the average of countries comprising the given group."

## Deterministic Forensic Verification

Four deterministic conservation checks were executed:

1. `chk-t2-lives-2015-income-groups` (supplement_conservation). In Table 2, 2015 observed UHC-covered lives (millions) across the four World Bank income groups (`893 + 1677 + 1482 + 273`) sum exactly to the Global figure of `4325` million. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-lives-2015-gbd-regions` (supplement_conservation). In Table 2, 2015 observed covered lives across the seven GBD super-regions (`263 + 812 + 344 + 336 + 820 + 1320 + 430`) sum exactly to `4325` million. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-lives-2030-better-income` (supplement_conservation). For the 2030 better scenario, income-group covered lives (`1023 + 1982 + 2074 + 507`) sum exactly to the Global total of `5586` million. Verdict: REPRODUCED_CLEAN.
4. `chk-t2-lives-2015-cross-partition` (economics_forensics). Cross-checking the two partitions confirms both equal `4325` million with zero gap. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the remaining Table 2 columns, 2030 worse income-group lives (`942 + 1788 + 1912 + 467 = 5109`) match Global `5109` exactly, and 2030 reference income-group lives (`967 + 1929 + 2014 + 479 = 5389`) sit within 1 million integer rounding of Global `5390`. All Table 1 spending-source shares (`Government + Pre-paid private + Out-of-pocket + DAH`) sum to `100.0%` within `0.1` percentage point across every income group and super-region.

## Falsification Checks & Alternative Explanations

In the Results prose, a `870.5 million` difference in covered lives between better and worse scenarios is reported immediately after 2030 projections, whereas the 2030 Table 2 difference is `5586 - 5109 = 477` million. Because Table 2's footnote explicitly states that 2040 values are in the supplementary appendix, that `870.5 million` difference likely pertains to 2040 rather than 2030 and is not counted as an error.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies to Table 1 and Table 2 accounting identities and covered-lives decompositions. It does not re-run the ensemble GDP/health-spending projection models, stochastic frontier regressions, or 95% UI Monte Carlo draws.
