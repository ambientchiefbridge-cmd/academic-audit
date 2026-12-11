# Audit Report: Nutrition Quality of Packaged Foods in Bogotá, Colombia: A Comparison of Two Nutrient Profile Models.

- Work ID: `appl-pmc6567873`
- Track: `applied-econ`
- DOI: `10.3390/nu11051011`
- PMCID: `PMC6567873`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc6567873` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6567873&retmode=xml` (SHA-256: `701f90039b4212c7f883934764744b8b9a708929df854f1001148ce1229aa359`)

Mora-Plazas et al. (2019) conducted a cross-sectional nutrition-policy audit of packaged foods and beverages sold across 16 supermarkets from five major retail chains in Bogotá, Colombia, collected between August and November 2016. From 8,948 photographed products, the authors excluded 2,240 items: 144 with multiple nutrition facts panels, 1,198 multipacks of different products, 511 culinary ingredients, and 387 items missing nutrient information, leaving a stated final analytic sample of 6,708 products across 12 food categories. Each item was evaluated in SAS version 9.4 against two front-of-package warning-label nutrient profile models: the Pan American Health Organization (PAHO) model and the third phase of the Chilean Law on Food Labeling and Advertising model. The JATS review metadata record receipt on 2019-04-11, acceptance on 2019-04-29, and online publication on 2019-05-04 (an 18-day turnaround).

## Audited Claims & Verbatim Quotes

We audited the sample-size conservation, category counts, and reported percentages across Tables 1, 2, and 3, along with corresponding summary claims in the Abstract, Results, and Discussion.

- Abstract sample definition (`pmc_pmc6567873`, `.//abstract`): "nutrient profile established under the Chilean food labeling and advertising law (Chilean model). Products ( n = 6708) exceeding nutrient criteria based on each model were identified as subject to regulation."
- Results exclusion and final sample (`pmc_pmc6567873`, `.//sec[@id='sec3-nutrients-11-01011']`): "they were culinary ingredients ( n = 511), or if nutrient information was missing ( n = 387). The final sample included 6708 products. Table 1 presents the mean and standard deviations of nutrient densities by food category"
- Table 1 category counts (`pmc_pmc6567873`, `.//table-wrap[@id='nutrients-11-01011-t001']`): Dairy is reported as `1026 (15%)`, Cereal products as `819 (12%)`, and Miscellaneous as `238 (4%)` ("Dairy 1026 (15%) 11.5 (14.7)"; "Cereal products 819 (12%)"; "Miscellaneous 238 (4%)").
- Table 2 Dairy row (`pmc_pmc6567873`, `.//table-wrap[@id='nutrients-11-01011-t002']`): "Dairy 1045 88.9 588 57.3 616 60.0 703 68.5 45 4.4 261 25.4 218 18.6"
- Table 2 Cereal row (`pmc_pmc6567873`, `.//table-wrap[@id='nutrients-11-01011-t002']`): "Cereal products 427 47.3 303 37.0 48 5.9 68 8.3 4 0.5 144 17.6 162 18.0"
- Table 2 Miscellaneous and total row (`pmc_pmc6567873`, `.//table-wrap[@id='nutrients-11-01011-t002']`): "Miscellaneous 186 69.9 93 39.1 93 39.1 47 19.8 8 3.4 74 31.1 50 18.8 All food and beverages 5585 80.2 2804 41.8 2674 39.9 2484 37.0 119 1.8 2,558 38.1 1114 16.0"
- Results narrative headline and NNS claims (`pmc_pmc6567873`, `.//sec[@id='sec3-nutrients-11-01011']`): "Based on the PAHO model, 80.2% of food and beverage products meet the criteria for regulation compared to 66.4% under the Chilean model." and "Finally, 41.0% of beverages and 28.0% of foods meet the criteria for regulation based on the presence of non-nutritive sweeteners in the"
- Table 3 total row (`pmc_pmc6567873`, `.//table-wrap[@id='nutrients-11-01011-t003']`): "All food and beverages 4456 66.4 2295 34.2 1553 23.2 1989 29.6 2480 37.0"

## Deterministic Forensic Verification

Six kernel checks in `proof.json` partition the tables cleanly between the stated 6,708-product sample and an arithmetic conservation failure confined to two columns of Table 2.

1. `t2_paho_dairy_exceeds_n` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): Table 2 reports 1,045 regulated Dairy products (`88.9%`) and 218 Dairy products containing non-nutritive sweeteners (`18.6%`). Against Table 1's `n = 1,026` Dairy products, 1,045 exceeds the total Dairy sample (`inflation_ratio = 1.0185`, `1045 / 1026 = 101.85%`, implying `-19` unregulated Dairy products), and `218 / 1026 = 21.25%` differs from `18.6%` by `2.65` percentage points.
2. `t2_paho_regulated_and_nns_conservation` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): Across all 12 food categories in Table 2, the `Regulated` counts sum exactly to `5,585` (`col_sums == [5585]`), and 9 of 12 categories match their Table 1 denominators to within `0.1%`. Three categories fail conservation: Dairy (`1045 / 1026 = 101.85%` vs. `88.9%`; NNS `218 / 1026 = 21.25%` vs. `18.6%`), Cereal products (`427 / 819 = 52.14%` vs. `47.3%`; NNS `162 / 819 = 19.78%` vs. `18.0%`), and Miscellaneous (`186 / 238 = 78.15%` vs. `69.9%`; NNS `50 / 238 = 21.01%` vs. `18.8%`). As a result, the overall percentages under `n = 6,708` are `83.26%` (`5585 / 6708`) and `16.61%` (`1114 / 6708`), diverging from the printed `80.2%` and `16.0%`.
3. `t2_paho_nutrient_cols_clean` (`contingency` -> `REPRODUCED_CLEAN`): The five nutrient-threshold columns of Table 2 (Free Sugar, Total Fat, Saturated Fat, Trans Fat, Sodium) sum exactly to `2,804`, `2,674`, `2,484`, `119`, and `2,558` and match `n = 6,708` (`Dairy = 1,026`, `Cereal = 819`, `Miscellaneous = 238`).
4. `t3_chilean_table_clean` (`contingency` -> `REPRODUCED_CLEAN`): All five columns of Table 3 (Chilean model) sum exactly to `4,456`, `2,295`, `1,553`, `1,989`, and `2,480` and conform to `n = 6,708` across categories (aside from 1-ulp tie/rounding differences of `0.05` to `0.08` percentage points in five cells, such as `1989 / 6708 = 29.651%` printed as `29.6%` in Table 3 and `29.7%` in Results).
5. `editorial_timeline_clean` (`editorial_and_cartel_forensics` -> `REPRODUCED_CLEAN`) and `llm_residue_clean` (`llm_and_reference_forensics` -> `REPRODUCED_CLEAN`): The 18-day JATS editorial timeline and full-text LLM-residue scan show no anomalies.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Solving simultaneously for the integer denominator `D` such that both `round(n_Regulated / D * 100, 1)` and `round(n_NNS / D * 100, 1)` match the printed percentages yields a unique solution for every affected row:

- Dairy: `D = 1,175` (`1045 / 1175 = 88.94% -> 88.9%`; `218 / 1175 = 18.55% -> 18.6%`), an undisclosed surplus of `+149` products over `1,026`.
- Cereal products: `D = 902` (`427 / 902 = 47.34% -> 47.3%`; `162 / 902 = 17.96% -> 18.0%`), an undisclosed surplus of `+83` products over `819`.
- Miscellaneous: `D = 266` (`186 / 266 = 69.92% -> 69.9%`; `50 / 266 = 18.80% -> 18.8%`), an undisclosed surplus of `+28` products over `238`.
- Total sample sum: Adding those three category surpluses (`149 + 83 + 28 = 260`) to the nine unchanged categories (`4,625`) plus `1,026 + 819 + 238` produces `D_total = 6,708 + 260 = 6,968`. That exact sum simultaneously reproduces both headline Table 2 totals (`5585 / 6968 = 80.15% -> 80.2%`; `1114 / 6968 = 15.99% -> 16.0%`).

Under the stated `n = 6,708` sample, the PAHO regulation share for the 5,585 counted items would be `83.3%` rather than `80.2%` (`-3.1` percentage points). Conversely, if 260 additional products belonged in the analysis (for example, products with ingredient lists lacking nutrition facts panels, where NNS status could still be coded), they were omitted from Table 1 (`6,708`), Table 2's five nutrient columns (`6,708`), and Table 3 (`6,708`), and none of the numbers `6,968`, `1,175`, `902`, `266`, or `260` appear anywhere in the text or footnotes.

## Falsification Checks & Alternative Explanations

We tested and ruled out benign explanations for the Table 2 conservation break, and we falsified a precheck alert on Table 1:

1. Table 2 footnotes and rounding bounds: Table 2's seven footnotes (`1` through `7`) define the PAHO criteria but disclose no differing denominators. Rounding tolerance (`±0.05%`) cannot explain `1045 > 1026` (`101.85%` vs. `88.9%`, a `12.95` percentage-point gap) or `5585 / 6708 = 83.26%` vs. `80.2%` (`3.06` percentage points, or 61 times the rounding half-unit).
2. Double-counting within `n = 6,708`: Footnote 1 defines `Regulated` as meeting at least one criterion (`<= 100%` of products). Even if double-counting had inflated numerator counts inside `n = 1,026`, it could not shift the `NNS` column (a single ingredient-list check) to the identical hidden denominators `1,175`, `902`, `266`, and `6,968`.
3. Secondary prose-to-table mismatches: Results text also diverges from Table 2 and Table 3 in several places: Results reports beverages PAHO regulation as `80.2%` (Table 2: `77.8%`; Discussion: `78%`), fish and seafood as `90.0%` (Table 2: `90.5%`), and NNS prevalence as `41.0%` of beverages and `28.0%` of foods (Table 2: `41.2%` of beverages and `16.0%` overall, or `14.2%` for `865 / 6,104` non-beverage foods). Discussion paragraph 2 reports `38%`, `27%`, and `30%` for PAHO sugar, total fat, and sodium and `20%` and `19%` for Chilean energy and sodium, whereas Tables 2 and 3 report `41.8%`, `39.9%`, `38.1%`, `37.0%`, and `29.6%`.
4. Precheck `baseline_carlisle` falsification: Automated precheck flagged Table 1 (`nutrients-11-01011-t001`) under `baseline_carlisle` (`p = 0.0`). Because Table 1 summarizes mean nutrient densities across 12 observational food categories (for example, Beverages at `29 kcal` vs. Snack foods at `485 kcal`), not randomized trial arms, between-category heterogeneity is structurally expected and does not indicate a randomization anomaly.

## Limitations & Scope of Verdict

This audit relies exclusively on the canonical JATS XML (`PMC6567873`) and JATS editorial metadata; no raw REDCap records, SAS analysis scripts, or product-level nutrient datasets were deposited or inspected, and the raster image of Figure 1 was not fetched. Because product-level records are unavailable, this audit cannot determine which 260 dairy, cereal, and miscellaneous items entered the `6,968` denominator in Table 2's `Regulated` and `NNS` columns or whether their PAHO regulation status differed from the `6,708`-product dataset. The finding is strictly limited to the verified arithmetic and denominator contradiction between Table 2 (`1,045 > 1,026` Dairy products; implied `N = 6,968`) and the paper's stated `n = 6,708` sample across Table 1, Table 2's nutrient columns, and Table 3.
