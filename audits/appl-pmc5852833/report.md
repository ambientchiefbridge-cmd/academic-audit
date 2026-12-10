# Audit Report: appl-pmc5852833

## Target Work & Canonical Source Anchors

This audit examines Dunford et al. (2018), "Non-Nutritive Sweeteners in the Packaged Food Supply: An Assessment across 4 Countries," published in Nutrients (2018; 10(2):257; DOI: 10.3390/nu10020257; PMID: 29495259; PMCID: PMC5852833; OpenAlex: W2793601891). Canonical verification relies exclusively on the Europe PMC / NCBI JATS full-text XML (`pmc_pmc5852833`, SHA-256 `2896749c0a26e1ca3a023b9668af931aedd1d33d058c2eaa9531a9288827e9f1`, retrieved 2026-12-10T13:59:59Z / 2026-12-10T07:59:59 CST). Crossref metadata and PubMed summary records (`esummary` for PMID 29495259) record zero errata, corrections, or retraction notices, and OpenAlex confirms `is_retracted: false`. All six contributors carry `contrib-type="author"` in the JATS XML, with zero handling editors identified in the XML front matter. No prior confirmed or clean audits exist in `priority_profile.json` among the eight cluster-linked works (`confirmed_links: []`, `clean_links: []`).

## Audited Claims & Verbatim Quotes

Five claims across Tables 1, 3, and 4 of `PMC5852833` were anchored directly to JATS XML XPaths and evaluated against deterministic base-branch kernels:

1. Table 4, Panel 4a (`Soft Drinks/Soda`, `N = 7,880`), row `Mexico: Contains NNS 2`, xpath `/pmc-articleset/article/floats-group/table-wrap[4]/table/tbody/tr[7]`: coefficient `1.48`, standard error `(4.44)`, flagged with three significance asterisks (`p < 0.001`). Table 4 footnotes map three asterisks to `p < 0.001`, two asterisks to `p < 0.01`, and one asterisk to `p < 0.05`, and Section 3 summarizes Panel 4a by stating that `"Compared to US 'Soft drinks/sodas' that contain NNS, these beverages in Australia, Mexico and New Zealand had higher sugar densities"`.

2. Table 4, Panel 4b (`Yogurt & Yogurt Drinks`), sample size row, xpath `/pmc-articleset/article/floats-group/table-wrap[4]/table/tbody/tr[20]`: `"N 7880 8273 3408 5408 1857 8453 24,158"`. By comparison, Table 1, row 11 (`/pmc-articleset/article/floats-group/table-wrap[1]/table/tbody/tr[11]`) states the complete 4-country catalog size `"Yogurt and yogurt drinks 345 326 380 4272 5323"` (`5,323` products total), and Table 4, Panel 4a (`tr[9]`) reports `N = 5,048` (`94.83%` of `5,323`).

3. Table 1, TOTAL row (`/pmc-articleset/article/floats-group/table-wrap[1]/table/tbody/tr[27]`): `"TOTAL 13,576 18,057 13,930 286,839 332,402 0.86 11.08 1.44 4.37 4.47"`, evaluated alongside Section 3's report of `14,865` NNS-containing products across the `332,402` database items (`REPRODUCED_CLEAN` control check).

4. Table 3, Model 1 Beverages (`/pmc-articleset/article/floats-group/table-wrap[3]/table/tbody/tr[4]`): `US: Contains NNS (as only added sweetener) 1` coefficient `-8.70` with three asterisks (`p < 0.001`) and SE `(0.39)` (`N = 37,583`, `REPRODUCED_CLEAN` control check).

5. Table 4, Panel 4a Soft Drinks/Soda (`/pmc-articleset/article/floats-group/table-wrap[4]/table/tbody/tr[5]`): `US: Contains NNS (as only added sweetener) 1` coefficient `-8.00` with three asterisks (`p < 0.001`) and SE `(0.15)` (`N = 7,880`, `REPRODUCED_CLEAN` control check).

## Deterministic Forensic Verification

Two defects are confirmed by base-branch verification kernels (`stat_consistency.py`), while three control checks reproduce cleanly:

```
check_id                            kernel       verdict                         detail
chk-softdrinks-mexico-nns-nhst      nhst         DECISION_P_MISMATCH             |t|=1.48/4.44=0.3333, df=7865, p=0.7389 vs p<0.001 (3-star)
chk-yogurt-model2-n-exceeds-table1  contingency  CONTINGENCY_MARGIN_IMPOSSIBILITY reported N=5408 > Table 1 total N=5323 (ratio=1.016)
chk-table1-totals-and-nns-share     contingency  REPRODUCED_CLEAN                13576+18057+13930+286839=332402; 14865/332402=4.47%
chk-table3-us-beverages-nhst-clean  nhst         REPRODUCED_CLEAN                |t|=8.70/0.39=22.3077, df=37568, p<0.001
chk-table4a-us-softdrinks-nhst-clean nhst        REPRODUCED_CLEAN                |t|=8.00/0.15=53.3333, df=7865, p<0.001
```

In `chk-softdrinks-mexico-nns-nhst`, the published OLS coefficient estimate (`1.48`) divided by the published standard error (`4.44`) gives `t = 0.333333`. With `df = 7,865`, the exact two-sided `p`-value is `0.738892` (`0.7389`), which diverges from the reported three-asterisk tier (`p < 0.001`) by `0.7379` and fails both the `p < 0.001` threshold and `alpha = 0.05`. In `chk-yogurt-model2-n-exceeds-table1`, Panel 4b reports `N = 5,408` for Yogurt & Yogurt Drinks, exceeding the full 4-country Yogurt and yogurt drinks inventory of `5,323` (`345 + 326 + 380 + 4,272`) by `85` products (`inflation_ratio = 1.016`).

Three additional table anomalies fall outside the `nhst` and `contingency` kernel schemas but are documented directly from the XML: (a) Table 3, Model 1 Beverages prints an impossible negative standard error identically matching the point estimate for `Australia: does not contain NNS 1` (`-3.36` with three asterisks and SE `-3.36`), and an identical coefficient and standard error for `Mexico: does not contain NNS 1` (`0.88 (0.88)`); (b) Table 4 Panel 4a is titled `4a. Model 2 Covariates` even though Section 3 states Panel 4a presents Model 1 and Panel 4b presents Model 2; and (c) Section 3 text summarizes `14,865` NNS products as `"Five percent"` whereas `14,865 / 332,402 = 4.472%` rounds to `4%`.

![Counterfactual forensic verification diagram for appl-pmc5852833](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Mechanism 1 (Table 4a `Mexico: Contains NNS` Soft Drinks `p`-value flip) exhibits extreme insensitivity to model degrees of freedom. Evaluating `|t| = 1.48 / 4.44 = 0.333333` across residual `df` from `10` to `7,872` yields two-sided `p`-values between `0.7458` and `0.7389` (and one-sided `p >= 0.3694`), never approaching significance. Notice that across countries in Table 1 Soft Drinks, Mexico contributes `682` NNS beverages (`50.82%` of `1,342`), whereas Australia contributes only `5` (`1.81%` of `277`, `SE = 2.40`) and New Zealand contributes `20` (`5.28%` of `379`, `SE = 1.23`). Because Mexico has by far the largest NNS Soft Drinks sample, its true OLS standard error should be smaller than those of Australia and New Zealand (in Panel 4b Model 2, Mexico's SE is `0.31`, and if Model 1's SE were `0.44` or `0.444`, then `1.48 / 0.44 = 3.364` would give `p = 0.00077 < 0.001`). Whether `4.44` reflects a tenfold decimal shift or an entry from another specification, the published `(1.48, 4.44)` tuple fails its three-asterisk `p < 0.001` claim.

Mechanism 2 (Table 4b `N = 5,408` vs `5,323`) arises from comparing Panel 4a (`Model 1`) and Panel 4b (`Model 2`). Across six of the seven sub-models (`Soft Drinks`, `Juices`, `Waters`, `Dairy Desserts`, `Ice Cream`, `Confectionery`), Panel 4a and Panel 4b report identical complete-case counts (`7,880`, `8,273`, `3,408`, `1,857`, `8,453`, `24,158`) strictly below Table 1 category totals (`8,485`, `8,692`, `4,778`, `2,089`, `8,857`, `26,969`) due to missing nutrition fields. Only Yogurt & Yogurt Drinks shifts from `N = 5,048` (`94.83%` of `5,323`) in Panel 4a to `N = 5,408` (`101.60%` of `5,323`) in Panel 4b, matching an adjacent-digit transposition of `04` and `40`.

## Falsification Checks & Alternative Explanations

All taxonomy-mandated falsification checks were tested:

1. Category hierarchy accounting in Table 1: Summing the 12 top-level categories (`Beverages`, `Bread`, `Cereal`, `Confectionery`, `Convenience`, `Dairy`, `Fruit/Vegetables`, `Meat`, `Sauces`, `Seafood`, `Snack`, `Sugar`) yields `13,576 + 18,057 + 13,930 + 286,839 = 332,402` exactly. Within Dairy, adding the four indented rows (`Cheese`, `Cream`, `Dairy desserts`, `Ice cream`) plus `Milk drinks` (`6,465`) and `Yogurt and yogurt drinks` (`5,323`) equals `37,928` (`Dairy non-beverage` exact total across all four countries). Thus `Yogurt and yogurt drinks` (`N = 5,323`) is an unambiguous finite population ceiling.

2. One-tailed vs two-tailed hypothesis tests and covariate count sensitivity: Neither one-sided (`p = 0.3694`) nor two-sided (`p = 0.7389`) tests nor arbitrary covariate counts (`df = 10` through `7,872`) reconcile `beta = 1.48, SE = 4.44` with `p < 0.001` or `alpha = 0.05`. Elsewhere in Tables 3 and 4, two estimates (`Mexico: does not contain NNS` in Table 3 Model 2 Beverages, `2.07` with SE `0.60`, `p = 0.00056`; and `New Zealand: Contains NNS` in Table 4a Soft Drinks, `4.12` with SE `1.23`, `p = 0.00081`) show conservative two-asterisk (`p < 0.01`) markers where exact `p < 0.001`; these are valid under `p < 0.01` and are not flagged as defects.

3. COI and comparator check: All four funding disclosures (`NIH`, `Carolina Population Center`, `Health Research Council of New Zealand`, `Bloomberg Philanthropies`) are public or philanthropic research sponsors with no commercial sweetener conflicts identified.

## Limitations & Scope of Verdict

This audit does not re-execute the underlying FoodSwitch, INSP, Nutritrack, or Label Insight microdata because those raw proprietary country extracts and SAS 9.4 scripts are not deposited publicly in the article or supplements. Consequently, the audit establishes internal algebraic and sample-conservation contradictions within the published regression and summary tables without adjudicating whether underlying data-preparation scripts introduced additional discrepancies. Both confirmed defects (`DECISION_P_MISMATCH` and `CONTINGENCY_MARGIN_IMPOSSIBILITY`) reflect objective inconsistencies in the published tables; typographical or transcription causes (`4.44` vs `0.44`, and `5408` vs `5048`) remain plausible mechanisms alongside `Table 3`'s negative standard error `-3.36` entry and `Table 4a`'s panel label mismatch.

## License & AI-Assistance Disclosure

Audit records, structured proof JSON, and verification diagrams are dedicated to the public domain under CC0-1.0. Any reusable verification logic or reproduction scripts are licensed under Apache-2.0. This audit was conducted with AI assistance (`antigravity-hourly`), with all JATS XML anchors, mathematical recomputations, and falsification checks verified deterministically against the base-branch forensic kernel.
