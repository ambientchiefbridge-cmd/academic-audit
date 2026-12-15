# Audit Report: Age-stratified and blood-pressure-stratified effects of blood-pressure-lowering pharmacotherapy for the prevention of cardiovascular disease and death: an individual participant-level data meta-analysis

- Work ID: `nutr-pmc8473559`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)01921-8`
- PMCID: `PMC8473559`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2021 Blood Pressure Lowering Treatment Trialists' Collaboration (BPLTTC) individual participant-level data (IPD) meta-analysis published in The Lancet (DOI `10.1016/s0140-6736(21)01921-8`, PMCID `PMC8473559`, 400 citations in catalog metadata). The canonical anchor is the full-text JATS XML (`pmc_pmc8473559`), hashed in `source_snapshot.json`.

All values cited in this report are printed in the XML unless explicitly noted as derived. The analysis pools 358 707 participants without baseline heart failure across 51 randomised controlled trials stratified into five baseline age groups (`<55`, `55–64`, `65–74`, `75–84`, and `>=85` years). The XML contains one baseline characteristics table (`tbl1`) and four figures. No figure images were read; all checks rely on printed prose and XML table cells. In the Discussion, `ISRCTN17647940` is cited solely as a planned future study (ATEMPT) rather than a registration of this IPD meta-analysis.

## Audited Claims & Verbatim Quotes

Six claims from Table 1, Abstract, and Results were audited:

1. Table 1 age-by-sex counts (`tbl1`): `"<55 years (n=42960) 55-64 years (n=128 437) 65-74 years (n=128 506) 75-84 years (n=54 016) >=85 years (n=4788) Sex Female 14 957 (34·8%) 49 785 (38·8%) 53 696 (41·8%) 27 835 (51·5%) 2938 (61·4%)"`, alongside male counts (`28 003`, `78 652`, `74 810`, `26 181`, `1850`) and age-group shares (`12.0%`, `35.8%`, `35.8%`, `15.1%`, `1.3%`).
2. Table 1 systolic blood pressure category counts (`tbl1`): `"Categories of systolic blood pressure (mm Hg) <120 2384 (5·6%) 7151 (5·6%) 5415 (4·2%) 1646 (3·1%) 121 (2·5%)"` through `>=170`.
3. Primary MACE hazard ratio for `<55 years` (`cesec70`): `"HR 0·82 [95% CI 0·76-0·88]"`.
4. Primary MACE hazard ratio for `55–64 years` (`abstract`): `"0·91 (0·88-0·95)"`.
5. Primary MACE hazard ratio for `75–84 years` (`abstract`): `"0·91 (0·87-0·96)"`.
6. Primary MACE hazard ratio for `>=85 years` (`abstract`): `"0·99 (0·87-1·12)"`.

## Deterministic Forensic Verification

Six deterministic checks were run via the repository's forensic kernel:

1. `chk-t1-age-sex-distribution` (`contingency`): Verified the 5x2 age-by-sex count matrix (`[[14957, 28003], [49785, 78652], [53696, 74810], [27835, 26181], [2938, 1850]]`). Each row sums exactly to its printed age-group total (`42 960`, `128 437`, `128 506`, `54 016`, `4788`), the five columns sum to `358 707`, and all 15 sex and age-group percentages match exact ratios at one decimal place. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-sbp-categories` (`contingency`): Verified the 5x7 systolic blood pressure count matrix across the five age strata against non-missing row sums (`42 484`, `127 525`, `127 949`, `53 963`, `4788`; total `356 709 <= 358 707`). All audited percentages reproduce at one decimal place. Verdict: `REPRODUCED_CLEAN`.
3. `chk-hr-age-lt55` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Verified `HR 0.82 (0.76–0.88)`. Derived geometric midpoint is `0.8178`, matching `0.82` at two decimal places. Verdict: `REPRODUCED_CLEAN`.
4. `chk-hr-age-55-64` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Verified `HR 0.91 (0.88–0.95)`. Derived geometric midpoint is `0.9143`, matching `0.91` at two decimal places. Verdict: `REPRODUCED_CLEAN`.
5. `chk-hr-age-75-84` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Verified `HR 0.91 (0.87–0.96)`. Derived geometric midpoint is `0.9139`, matching `0.91` at two decimal places. Verdict: `REPRODUCED_CLEAN`.
6. `chk-hr-age-ge85` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Verified `HR 0.99 (0.87–1.12)`. Derived geometric midpoint is `0.9871`, matching `0.99` at two decimal places. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the verification path for Table 1 baseline counts, missingness-adjusted BP category percentages, and the age-stratified Cox hazard ratios. All five age strata conserve the `358 707` sample size, and all five systolic-blood-pressure-standardised hazard ratios (including `65–74 years`, `0.91 [0.88–0.95]`, identical in printed digits to `55–64 years`) sit within `0.0043` of their log-scale CI midpoints. Across the 51 included trials, missing-outcome exclusions reported in Results (`6/51 = 11.8% -> 12%`, `5/51 = 9.8% -> 10%`, `1/51 = 2.0% -> 2%`) also match exact percentages.

## Falsification Checks & Alternative Explanations

Two potential false-positive patterns were screened and cleared. First, Table 1 systolic and diastolic blood pressure category counts sum to slightly less than the full age-group denominators (`476`, `912`, `557`, `53`, and `0` missing systolic BP values across the five age groups), and printed percentages are calculated over available non-missing participants rather than full column totals. Second, Table 1 footnote labels continuous rows as `mean (SD)`, while the Results prose refers to follow-up duration as `median follow-up time ... (4.5 years [IQR 3.1])`; this is a prose-vs-footnote labelling difference rather than an arithmetic inconsistency.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict is limited to the six audited baseline table and primary hazard-ratio checks on the printed XML text. Individual participant-level trial records from the BPLTTC repository, Cox proportional hazards stratification models, and appendix sensitivity tables were not re-estimated from raw participant data.
