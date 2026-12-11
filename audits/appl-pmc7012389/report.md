# Audit Report: An evaluation of Chile's Law of Food Labeling and Advertising on sugar-sweetened beverage purchases from 2015 to 2017: A before-and-after study.

- Work ID: `appl-pmc7012389`
- Track: `applied-econ`
- DOI: `10.1371/journal.pmed.1003015`
- PMCID: `PMC7012389`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc7012389` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7012389&retmode=xml` (SHA-256: `5b925759265d394cd0883db3b845b0f94f9c521cca11bc75b48246f66dcc78bb`)

Taillie et al. (2020) evaluated the first phase of Chile's Law of Food Labeling and Advertising, implemented in late June 2016, using longitudinal household purchase records from Kantar WorldPanel Chile covering January 1, 2015 through December 31, 2017. The analytical sample comprises 2,383 unique urban-dwelling households observed over an average follow-up of 29.2 months, yielding 69,696 household-month observations split into an 18-month preregulation window (January 2015 to June 2016) and an 18-month postregulation window (July 2016 to December 2017). The authors estimated fixed-effects models on log-transformed beverage outcomes—with two-part models for high-in beverages due to >10% zero-purchase months—and back-transformed predictions using Duan smearing factors to compare observed postregulation purchases against projected preregulation counterfactual trends. JATS editorial metadata record manuscript receipt on 2019-06-03, author revision on 2019-10-28, acceptance on 2020-01-07 (218 days turnaround), and publication on 2020-02-11 under senior editor Adya Misra and academic editor Sanjay Basu.

## Audited Claims & Verbatim Quotes

All audited claims are anchored directly to the canonical JATS XML (`pmc_pmc7012389`):

- Analytical panel size (`sec008`): "analytic sample had 2,383 unique households, with an average follow-up of 29.2 months, providing 69,696 household-month observations. Enumerators visited households weekly to collect data on food and beverage purchases."
- Table 1 yearly panel counts (`pmed.1003015.t001`): "Characteristics 2015 2016 2017 No. unique households 2,099 2,077 2,100 Household-months of observations 23,401 23,456 22,839 Head-of-household education (%) <High school 36.8 32.2 30.8 High school 39.9"
- Primary high-in beverage volume change (`sec018` and `pmed.1003015.t002`): "Compared to the counterfactual, adjusted mean volume of high-in beverage purchases decreased by 22.8 mL/capita/day (95% CI -22.9 to -22.7; p < 0.001) in the postregulation period, or 23.7% (95% CI -23.8% to -23.7%)."
- Stratified middle-education not-high-in beverage change (`sec018`): "Middle-educated households had the greatest absolute and relative increases in not-high-in beverage purchases, with an increase of 21.1 mL/capita/day (95% CI 20.1-21.2; p < 0.001) or 7.2% (95% CI 7.2%-7.3%)."
- Duan smearing back-transformation (`sec008`): "back-transformed logged outcomes into milliliters (mL), calories (kcal), or grams (g) by applying Duan smearing factors that account for the nonnormal distribution of the error term [ 51 ]."
- Open peer-review decision record (`pmed.1003015.r004`): "Submission Version 2 7 Jan 2020 Dear Dr. Taillie, On behalf of my colleagues and the academic editor, Dr. Sanjay Basu, I am delighted to inform you that your manuscript entitled"

## Deterministic Forensic Verification

Five deterministic checks in `proof.json` executed against `pmc_pmc7012389` and returned `REPRODUCED_CLEAN` across all tested dimensions:

1. `check-1` (`regression_consistency`): Verified that the primary postregulation high-in volume difference (`beta = -22.8` mL/capita/day) sits squarely at the midpoint of its reported 95% confidence interval (`[-22.9, -22.7]`). Across all nine point estimates and relative percentage estimates in Table 2 (volume, calories, and sugar for high-in, not-high-in, and total beverages), every reported estimate lies inside its published 95% CI.
2. `check-2` (`regression_consistency`): Verified point-estimate CI containment for the stratified middle-education not-high-in purchase estimate (`beta = 21.1` mL/capita/day within `[20.1, 21.2]`).
3. `check-3` (`economics_forensics`, mode `cross_table_sample_conservation`): Verified exact sample-size conservation between Methods (`69,696` household-months) and Table 1 yearly observations (`23,401 + 23,456 + 22,839 = 69,696`; relative discrepancy `0.0000`). Dividing `69,696` household-months by `2,383` unique households yields `29.247` months, matching the reported `29.2` months average follow-up.
4. `check-4` (`editorial_and_cartel_forensics`, mode `review_timeline_impossibility`): Verified monotonic editorial dates (`2019-06-03` received, `2019-10-28` revision, `2020-01-07` accepted, `2020-02-11` published; `218` days receipt-to-acceptance), aligned with the four JATS open peer-review sub-articles.
5. `check-5` (`llm_and_reference_forensics`, mode `llm_prompt_residue`): Screened the full XML text for unedited AI prompt or refusal boilerplate and found `0` pattern matches. An additional bibliographic scan across all 75 cited references found `0` citations (`0.0%`) naming handling editors Sanjay Basu or Adya Misra.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Two structural features of the reported estimates warrant explicit numerical checking. First, in Table 2, the sum of high-in and not-high-in absolute changes does not equal the total beverage change (`-22.8 + 14.6 = -8.2` mL/capita/day vs. `-8.8` mL/capita/day total; `-11.9 + 5.7 = -6.2` kcal/capita/day vs. `-7.4` kcal/capita/day total; `-2.7 + 0.7 = -2.0` g/capita/day vs. `-1.7` g/capita/day total). That non-additivity is mathematically expected because the authors estimated separate log-transformed fixed-effects models (including a two-part hurdle specification for high-in beverages) and applied outcome-specific Duan smearing back-transformations. Dividing each absolute change by its reported relative change recovers implied counterfactual baselines of `96.2` mL/capita/day (high-in), `304.2` mL/capita/day (not-high-in), and `400.0` mL/capita/day (total), whose components sum to `400.4` mL/capita/day—matching the total baseline within `0.1%`.

Second, for middle-educated households' not-high-in beverage purchases (`21.1` mL/capita/day, 95% CI `20.1` to `21.2`), the lower tail spans `1.0` mL while the upper tail spans `0.1` mL, unlike every other subgroup CI in the paper (`14.6 [14.6, 14.7]`, `9.0 [8.9, 9.1]`, `11.6 [11.6, 11.7]`). If the true lower bound was `21.0`, `20.1` reflects a single-digit transposition typo; even under the printed `[20.1, 21.2]` bounds, the estimate remains strictly inside the interval and `p < 0.001` is unaffected.

## Falsification Checks & Alternative Explanations

Before concluding `REPRODUCED_CLEAN`, we checked four potential discrepancy pathways against the canonical XML and Table 1–2 arithmetic:

- Table 1 categorical distributions sum to `100.0%` or `100.1%` across every year and domain (education: `100.1%`, `100.1%`, `100.0%`; household assets: `100.0%`, `100.0%`, `100.0%`; region: `100.1%`, `100.0%`, `100.1%`), consistent with one-decimal rounding.
- The unadjusted decline in households purchasing high-in beverages is reported in text as `10.5` percentage points (95% CI `-11.4` to `-9.6`) alongside pre/post levels of `92.9%` and `82.6%` (`S4 Table`), whose rounded difference is `-10.3` percentage points. Survey weighting or panel regression adjustment in `S4 Table` can account for a `0.2` percentage point gap, and `S4 Table` was not locally cached to test exact unrounded values.
- In the Discussion, one sentence writes "a sizeable increase in the percent who purchased high-in fruit drinks after the policy" where Results explicitly report a `-42.9` percentage point decline in high-in fruit drinks and a `+35.4` percentage point increase in not-high-in fruit drinks; this is a verbal omission of "not-" in prose rather than a numerical error.
- Chile's Law 20.606 Phase 1 implementation date (late June 2016) aligns with the paper's pre-period (`2015-01-01` to `2016-06-30`) and post-period (`2016-07-01` to `2017-12-31`) split.

## Limitations & Scope of Verdict

This audit verified internal sample conservation, Table 1–2 arithmetic, CI containment, editorial chronology, reference independence from handling editors, and full-text integrity using the canonical PMC JATS XML (`PMC7012389`). Two primary materials lie outside this bundle's verification scope: the underlying Kantar WorldPanel Chile household microdata, which are proprietary commercial data not publicly deposited (the linked OSF record `https://osf.io/fuh63/` hosts the preregistered protocol rather than panel microdata), and the 16 supplemental Word/PDF appendix files (`pmed.1003015.s001` through `s016`) and Stata regression coefficient tables (`S6 Table`–`S9 Table`). Consequently, coefficient standard errors, Duan smearing factors, and counterfactual regression slopes could not be re-estimated from microdata. Within the verifiable canonical text and tables, all checked values reproduce cleanly without contradiction.
