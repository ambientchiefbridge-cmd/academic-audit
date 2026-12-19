# Audit Report: The association between cigarette affordability and consumption: An update (PMC6281249)

## Target Work & Canonical Source Anchors

This audit examines "The association between cigarette affordability and consumption: An update." by Yanyun He (ORCID `0000-0001-6279-6102`), Ce Shang (ORCID `0000-0002-8838-4250`), and Frank J. Chaloupka, published in PLoS ONE on 2018-12-05 (DOI `10.1371/journal.pone.0200665`, PMCID `PMC6281249`). The JATS XML lists handling editor Muhammad Jami Husain (`contrib-type="editor"`, `role="Editor"`, Centers for Disease Control and Prevention) in `contrib-group[2]`. Timeline dates record receipt on 2018-06-22, acceptance on 2018-11-01, and publication on 2018-12-05 (132 days from receipt to acceptance). Affiliations list the Department of Economics and the Institute for Health Research and Policy at the University of Illinois at Chicago. The funding statement states that the authors received no specific funding, and competing interests state none exist.

All automated checks anchor to SHA-256-verified public open-access sources retrieved from NCBI E-utilities and the PMC Open Access S3 archive:

- JATS XML (`pmc_pmc6281249`): 84,534 bytes, SHA-256 `57cfdce44e7d3769ae8b7b8ce6c902463a7088145fdabe6aa6291f1b5a6eef6b`
- S1 Appendix (`pone.0200665.s001.docx`, sandbox alias `blob_supp_s001_docx.docx`): 13,773 bytes, SHA-256 `84b76ad8d68316e2ee94b004cc54a7386d412f50d67537c42fad1b35dfb8d652`
- S2 Appendix (`pone.0200665.s002.docx`, sandbox alias `blob_supp_s002_docx.docx`): 13,019 bytes, SHA-256 `a292aa05c4ec184232611d8f43f7c680a386e222d87af755d298c48cc8996463`

Visual inspection also checked Fig. 2 (`pone.0200665.g002.jpg`, 142,297 bytes, SHA-256 `bba78a880b39933c156c81a04e7978778f3bdb339708b171ba1e178c2951f522`) and the linked bioRxiv preprint `10.1101/361287` (`2018-07-03`, `biorxiv_361287.xml`, 59,663 bytes, SHA-256 `80d56f598da1605212609c7a97fcf4aed6edb348f778b0398419b06389482d47`, plus `T3.medium.gif`, 28,988 bytes). None of those binary assets are committed to git. All 11 PMID-indexed references checked clean via PubMed E-utilities with zero retractions or errata. Web search found no retraction, correction, erratum, or PubPeer note for `10.1371/journal.pone.0200665`.

Cross-audit context in `priority_profile.json` lists one confirmed link via `same_journal` (`PloS one`) to `educ-pmc9387834` (2022, unrelated authors, institution, and subfield). That prior audit recorded `CLAIM_CONSISTENCY_MISMATCH`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`, and `MINOR_NHST_DRIFT`. Only the broad mega-journal venue is shared.

## Audited Claims & Verbatim Quotes

Primary discrepancy anchor (Results `id=sec015`):

> summary statistics of the variables used in specification (1) and (2). For the 2001-2014 sample, 64 out of 78 countries were included in the regression because 14 countries had missing values on other

Economy-tier breakdown (Methods `id=sec006`):

> low-income, lower middle-income, upper middle-income, and high-income economies consisted of 16, 19, 13, and 30 countries, respectively. The detailed country list of each category was shown in S1 Appendix

Real-price country count (Results `id=sec013`):

> included in the analysis. This results in 78 countries in the analysis of nominal price and 72 countries in the analysis of real price (See S1 Appendix ). Six countries were excluded from the real

Table 4 sample-size row (`pone.0200665.t004`):

> total labor force .040 * (.015) .035 † (.018) .045 ** (.014) Year fixed effects Y Y Y N 887 565 322 Note: Standard errors are clustered at country level. Significance level: * p<0.05, ** p<0.01,

S2 Appendix reference (Results `id=sec015`):

> cigarette affordability on per capita all consumption, which included illicit trade, were shown in S2 Appendix . A smaller affordability elasticity of demand was observed when illicit sales of cigarettes

Fig. 2 country-count statement (`id=sec013`):

> years, which resulted being excluded from Fig 1 . Cigarettes have become more affordable in 12 countries, -4 low-income countries (Azerbaijan, Cambodia, Nigeria, and Uzbekistan), 6 lower middle-income

> countries (Azerbaijan, Cambodia, Nigeria, and Uzbekistan), 6 lower middle-income countries (Algeria, China, Colombia, Morocco, Paraguay, Peru, and Tunisia), and 2 high-income countries (Hong Kong, China and

## Deterministic Forensic Verification

Five formal kernel checks ran against `pmc_pmc6281249` and the SHA-256-verified S1/S2 Appendix `.docx` supplements via the pure-stdlib witness script `audits/appl-pmc6281249/repro.py` (`zipfile`, `xml.etree.ElementTree`, `hashlib`, `json`) and `claim_consistency`. One sandbox check confirms a discrepancy and four controls pass cleanly.

![Supplement exclusion mismatch, Fig. 2 country count discrepancy, and Table 3 duplicated row in PMC6281249](diagrams/mechanism.svg)

1. `chk_s1_country_count_mismatch` (`reexecution_sandbox`, token `UNDECLARED_SUBSET_DEPENDENCE`): parsing `pone.0200665.s001.docx` (`word/document.xml`) finds `16 + 19 + 13 + 30 = 78` total countries. Footnote `*` states `"* denotes countries that were excluded from regression analysis due to the missing of consumption data."` Exactly 17 countries carry `*`: 7 low-income (Bangladesh, Cambodia, Cote d'Ivoire, Nepal, Nigeria, Papua New Guinea, Senegal), 2 lower middle-income (Paraguay, Sri Lanka), 2 upper middle-income (Oman, Panama), and 6 high-income (Australia, Bahrain, Iceland, Kuwait, Luxembourg, New Zealand). Removing those 17 leaves 61 countries (37 low/middle-income and 24 high-income), contradicting the 64 included and 14 excluded stated in Results `sec015` and Table 2 note 1. Over the 14-year panel (2001 to 2014), 61 countries yield at most 854 country-year observations, fewer than the 887 observations in Tables 2, 3, and 4. Likewise, 37 LMICs yield at most 518 observations, fewer than the 565 LMIC observations in Table 4 (which requires at least 41 LMICs).
2. `chk_s1_fig4_cpi_clean` (`reexecution_sandbox`, `REPRODUCED_CLEAN`): S1 Appendix marks 6 countries with dagger (`Azerbaijan`, `Uzbekistan`, `China`, `Argentina`, `Chile`, `United Arab Emirates`), leaving exactly `78 - 6 = 72` countries for Fig. 4 real-price trends, matching `sec013`.
3. `chk_s2_spec2_rows_distinct` (`reexecution_sandbox`, `REPRODUCED_CLEAN`): parsing `pone.0200665.s002.docx` confirms that for all-cigarette consumption in Specification (2), `Population aged 15-64, % of total` (`.107*** (.014)` / `.106*** (.015)`) differs from `Population female, % of total` (`.102*** (.014)` / `.100*** (.015)`) by `0.005` in the Year FE = N column.
4. `chk_ctrl_table4_n_sum` (`claim_consistency`, `REPRODUCED_CLEAN`): Table 4 stratified counts satisfy `565 + 322 = 887` (`LMICs + HICs = Overall`).
5. `chk_ctrl_s1_economy_sum` (`claim_consistency`, `REPRODUCED_CLEAN`): Methods `sec006` tier counts satisfy `16 + 19 + 13 + 30 = 78`.

Two additional reporting discrepancies were verified directly from the XML, images, and preprint, and recorded as `untested` in `examination_inventory` because no kernel check fits cleanly without misusing an unrelated check type:

- Fig. 2 prose miscount (`id=sec013`): the sentence claims cigarettes became more affordable in `12` countries, comprising `4` low-income, `6` lower middle-income, and `2` high-income countries, yet lists seven lower middle-income countries (Algeria, China, Colombia, Morocco, Paraguay, Peru, and Tunisia). That yields `4 + 7 + 2 = 13` countries. Visual inspection of `pone.0200665.g002.jpg` confirms exactly 13 negative bars (4 low-income, 7 lower middle-income, 0 upper middle-income, 2 high-income: Hong Kong, China and Qatar). The same `12` / `6` text appears verbatim in bioRxiv preprint `10.1101/361287`.
- Table 3 Specification (2) duplicated covariate rows (`pone.0200665.t003`): both `Population aged 15-64, % of total` and `Population female, % of total` print identical estimates, standard errors, and stars across both columns (`.113*** (.015)` with Year FE = N, `.112*** (.016)` with Year FE = Y). Inspection of `T3.medium.gif` from bioRxiv preprint `10.1101/361287` (2018-07-03) shows the same identical rows appeared prior to PLoS ONE typesetting. In S2 Appendix (`ALL consumption`), those two covariates have distinct coefficients (`.107` / `.106` vs. `.102` / `.100`).

## Counterfactual Mechanism & Sensitivity Analysis

Under the literal S1 Appendix `*` exclusion list, the regression sample contains 61 countries and cannot reach `N = 887` (`61 * 14 = 854`, deficit of 33 country-year rows) or LMIC `N = 565` (`37 * 14 = 518`, deficit of 47 rows). The counterfactual branch in `repro.py` models the main-text count (`64` countries, `14` excluded), which gives a 14-year ceiling of `896 >= 887` (`9` missing country-years). The Table 4 split (`565` LMIC, `322 = 23 * 14` HIC) is consistent with `41` LMICs and `23` HICs (`41 + 23 = 64`), whereas S1 Appendix leaves `37` LMICs and `24` HICs. That points to a mislabeled `*` exclusion list in S1 Appendix (at least 4 LMICs over-marked or Libya omitted, plus 1 HIC difference), rather than an impossible regression sample. This audit uses the repository schema token `UNDECLARED_SUBSET_DEPENDENCE` because the sandbox check confirms a 3-country discrepancy between the pinned supplement list and the reported regression sample.

Other headline numbers remain unaffected by these three errors. Every Table 1 percentage change from 2001 to 2014 (`-3.16%`, `-32.79%`, `+138.84%`, `+63.15%`) lies within three-decimal rounding bounds of Table 1's displayed values. All 29 `(coefficient, SE, stars)` entries across Tables 3, 4, and 5 are consistent with country-clustered t-distributions (`df = 63` for Spec 1, `74` for Spec 2, `40` for LMICs, `23` for HICs). Table 4's HIC-minus-LMIC elasticity difference (`-0.957 - (-0.142) = -0.815`, SE `0.2188`, `z = -3.72, p = 0.0002`) matches the direction and significance of Table 5's interaction term (`-0.706***`, SE `0.172`).

## Falsification Checks & Alternative Explanations

1. Could `Libya` alone reconcile the 3-country gap between S1 Appendix (61) and the main text (64)? No. Adding Libya yields 62 countries (`62 * 14 = 868 < 887`), still 19 country-year rows short. Note also that Results `sec013` states Libya had missing intermediate years.
2. Could Specification (2) explain the S1 Appendix `*` markers? No. Table 2 note 2 states Specification (2) (2007 to 2014, 8 years) contains 75 countries (`N = 519`), so 61 countries (`61 * 8 = 488 < 519`) cannot produce Specification (2) either.
3. Could `Hong Kong, China` be counted as two economies in the Fig. 2 prose? No. S1 Appendix lists `Hong Kong SAR, China` as a single high-income economy, and `sec013` states `2 high-income countries (Hong Kong, China and Qatar)`. The extra country sits in the lower middle-income clause, which writes `6` before naming seven countries.
4. Could Table 3's identical `Population aged 15-64` and `Population female` values in Specification (2) arise coincidentally from rounding? Unlikely. Matching all four three-decimal numbers (`.113`, `.015`, `.112`, `.016`) across two distinct demographic shares in two models contrasts with Specification (1) (`.087/.020` vs. `.079/.018`) and with S2 Appendix (`.107/.014` vs. `.102/.014`).
5. Preprint funding and COI check: `biorxiv_361287.xml` lists no funding or grant statements, consistent with the PLoS ONE disclosure of no specific funding.

## Limitations & Scope of Verdict

The verdict `FINDING_CONFIRMED` carries severity tier `tier2_table_arithmetic` and headline impact `does_not_affect_headline`. The underlying Euromonitor International and Economist Intelligence Unit commercial panel datasets are not publicly deposited, so this audit did not re-estimate Tables 2 through 5 or resolve which specific countries differ between S1 Appendix and the 64-country regression sample. Table 5's slight shift relative to Table 4 (`-0.148` vs. `-0.142`, `-0.706` vs. `-0.815`) is consistent with year fixed effects not being interacted with the high-income indicator, though the exact regression command is unavailable. This report was prepared by `antigravity-hourly` under `CC0-1.0` (proof bundle and data) and `Apache-2.0` (repository tooling) and records observable file contents and arithmetic checks only.
