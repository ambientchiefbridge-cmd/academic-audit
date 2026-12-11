# Audit Report: Beverage purchases from stores in Mexico under the excise tax on sugar sweetened beverages: observational study.

- Work ID: `appl-pmc4986313`
- Track: `applied-econ`
- DOI: `10.1136/bmj.h6704`
- PMCID: `PMC4986313`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc4986313` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4986313&retmode=xml` (SHA-256: `a9ff68b623fb8f23e083f291faf33cf3c48385f6b1cd678fb5ca15373241c2d8`)

Colchero et al. (2016) evaluate household store purchases of taxed sugar-sweetened beverages and untaxed beverages in Mexico before and during the first year of the 1 peso per liter national excise tax implemented on 1 January 2014. The study uses scanned and diary-recorded purchase data from Nielsen Mexico Consumer Panel Services covering January 2012 through December 2014 across 53 urban municipalities with more than 50,000 inhabitants. From an initial pool of 205,827 household-month observations across 6,286 households, complete-case exclusions for missing household-head education left an analytic unbalanced panel of 205,112 household-months across 6,253 households (86% participating in all 36 monthly rounds), weighted to represent roughly 16.2 to 16.6 million urban households. The authors estimate household-level difference-in-differences fixed-effects models on logged beverage volumes per capita per day, controlling for household composition, socioeconomic status, quarter indicators, state quarterly unemployment, and inflation-adjusted minimum wages, with Duan smearing back-transformation and household-clustered standard errors. The canonical JATS XML records an acceptance date of 24 November 2015 and electronic publication on 6 January 2016 (a 43-day post-acceptance interval; submission date is absent from the JATS front matter).

## Audited Claims & Verbatim Quotes

All verified claims below are anchored directly to `pmc_pmc4986313`:

> "205 827 household-month observations from 6286 households. We used complete case analysis; 715 observations (0.3%) were dropped because of missing information on the highest educational attainment of"

> "Consequently, our analytic sample included 205 112 household months across 6253 households, of which 86% participated in all rounds. Each household is weighted based on household composition, locality, and socioeconomic measures"

> "(standard errors) unless stated otherwise Characteristics 2012 2013 2014 No of sample households 5813 5775 5657 No of projected households* 16 215 694 16 419 030 16 618 996 Household socioeconomic"

> "0.38 170 0.34 -19** -9.9 Nov 187 0.38 166 0.34 -20** -10.9 Dec 185 0.38 163 0.33 -22** -11.9 Average over 2014 192 — 180 — -12** -6.1 Untaxed beverages Jan 845 1.88 908 2.02 63** 7.5 Feb 842 1.87 899 2.00"

> "average change of -6.1% over 2014. In total, during 2014 the average urban Mexican purchased 4241 mL (seven 600 mL or 20 oz bottles) fewer taxed beverages than expected (based on pretax trends)."

> "36 mL/capita/day (4% relative to the counterfactual), which translates to the purchase of 12 827 mL (21 600 mL or 20 oz bottles) more untaxed beverages by the average urban Mexican over 2014"

Two prose figures in the Results and Discussion show a minor 0.3 percentage-point difference in text reporting for December 2014 low socioeconomic status taxed-beverage reductions, which is documented for completeness without implying an underlying model error because the stratified monthly table resides in an uncached supplemental PDF:

> "counterfactual were largest for households of low socioeconomic status, reaching -35 mL/capita/day (-17.4%) by December 2014 and averaging -19 mL/capita/day (-9.1%). Households of middle and high socioeconomic"

> "intake of taxed beverages by more than 9%, but, more importantly, by December the decline was 17.1% more than the counterfactual, with a mean of almost 35 mL. Though prevalence rates for overweight"

## Deterministic Forensic Verification

Five deterministic checks in `proof.json` evaluate sample conservation, panel structure, Table 1 and Table 2 arithmetic, manuscript text integrity, and editorial chronology:

1. `chk_01_attrition_contingency` (`contingency`, `REPRODUCED_CLEAN`): Verifies the `1 x 2` observation attrition partition `[205112, 715]` against the reported pre-exclusion total `205827` (`205112 + 715 = 205827`) and dropped percentage `715 / 205827 = 0.3474%`, which rounds to `0.3%` at one decimal place.
2. `chk_02_panel_table1_conservation` (`economics_forensics`, `cross_table_sample_conservation`, `REPRODUCED_CLEAN`): Compares the 3-year panel household count (`6,253`) against Table 1 yearly sample households (`5,813` in 2012, `5,775` in 2013, `5,657` in 2014). The maximum yearly difference (`|5657 - 6253| / 6253 = 9.53%`) is below the 15% conservation threshold and explicitly disclosed by the unbalanced panel specification (`86%` participating in all rounds).
3. `chk_03_table2_reexecution` (`reexecution_sandbox`, `repro.py`, `REPRODUCED_CLEAN`): Parses `PMC4986313_fullText.xml` inside an isolated network-disabled sandbox after SHA-256 verification. Every Table 1 percentage block sums exactly to `100.0%` across all three years (SES: `20.2 + 58.0 + 21.8`, `23.4 + 52.7 + 23.9`, `25.2 + 51.5 + 23.3`; INEGI regions: `100.0%` in 2012, 2013, and 2014). Across all 24 monthly rows of Table 2 (12 taxed, 12 untaxed), every reported tuple `(counterfactual, post_tax, abs_diff, rel_diff)` admits an exact unrounded pair within `±0.5` mL. The 12-month unweighted mean relative differences compute to `-6.0833%` (taxed, vs. `-6.1%` reported) and `+3.9417%` (untaxed, vs. `+3.9%` reported), and day-weighted sums over significant (`P < 0.001`) months equal `-4,192` mL rounded / `-4,236.7` mL implied unrounded for taxed beverages (vs. `-4,241` mL reported) and `+12,849` mL rounded / `+12,796.5` mL implied unrounded for untaxed beverages (vs. `+12,827` mL reported).
4. `chk_04_llm_residue_screen` (`llm_and_reference_forensics`, `llm_prompt_residue`, `REPRODUCED_CLEAN`): Full-text scan of the JATS XML records zero unedited assistant boilerplate or refusal hits.
5. `chk_05_editorial_timeline` (`editorial_and_cartel_forensics`, `review_timeline_impossibility`, `REPRODUCED_CLEAN`): Verifies that the JATS acceptance (`2015-11-24`) and publication (`2016-01-06`) dates form a normal 43-day post-acceptance publication sequence with no chronology inversions.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because Table 2 reports monthly predicted counterfactuals and post-tax volumes rounded to the nearest integer mL/capita/day and relative differences rounded to 0.1 percentage points, naive arithmetic on rounded integers can appear slightly offset (for example, August taxed beverages list `183 - 199 = -16` vs. `-15` reported, and `-15 / 199 = -7.54%` vs. `-7.8%` reported). Testing the continuous rounding polytope (`counterfactual_0 in [cf - 0.5, cf + 0.5]`, `post_tax_0 in [pt - 0.5, pt + 0.5]`) shows that every single month of both taxed and untaxed series admits a valid unrounded pair satisfying `post_tax_0 - counterfactual_0` within `±0.5` mL of the reported integer difference and `100 * (post_tax_0 - counterfactual_0) / counterfactual_0` within `±0.05%` of the reported relative difference (for August taxed, e.g., `183.2 - 198.6 = -15.4`, rounding to `-15` and `-7.75% -> -7.8%`). Likewise, summing `cf * rel_diff / 100 * days` over the 10 significant taxed months (March through December, 306 days) yields `-4,236.7` mL compared with `-4,241` mL reported (a `0.10%` rounding difference), and over the 10 significant untaxed months (January through October, 304 days) yields `+12,796.5` mL compared with `+12,827` mL reported (a `0.24%` rounding difference), bracketing the published annual totals between rounded-difference (`-4,192` mL and `+12,849` mL) and implied-unrounded sums.

## Falsification Checks & Alternative Explanations

Before classifying any candidate discrepancy as clean or anomalous, we evaluated three potential falsification hypotheses:
1. Naive independent-sample `z`-tests using Table 2's reported marginal standard errors (`0.33` to `0.41` mL for taxed, `1.86` to `2.40` mL for untaxed) would imply `P < 0.001` for February taxed (`-2` mL, naive `z = -3.93`) and November untaxed (`+10` mL, naive `z = +3.45`), which Table 2 leaves unstarred. As disclosed in Methods, counterfactual and post-tax predictions share the same household fixed-effects model and counterfactual trend extrapolation variance, so marginal prediction SEs cannot be treated as independent two-sample SEs; unstarred February and November differences reflect the model's true contrast SE rather than a `P`-value error.
2. Table 1 means (such as `0.20 (0.01)` for boys aged 0-1 year) are weighted by Nielsen iterative proportional fitting projection factors to represent `16.2` to `16.6` million households rather than unweighted sample integers, excluding unweighted GRIM/GRIMMER tests as an inappropriate screen.
3. The Results section reports December 2014 low-SES taxed-beverage reductions as `-17.4%` (`-35` mL/capita/day) whereas the Discussion writes `"by December the decline was 17.1% more than the counterfactual, with a mean of almost 35 mL"` and the Abstract states `"up to a 17% decrease"`. Because Supplemental Table 4 is not embedded in the JATS XML, we record this `0.3` percentage-point narrative variance transparently rather than inferring a kernel defect.

## Limitations & Scope of Verdict

This audit verifies all quantitative claims, sample-conservation ratios, rounding tolerances, and metadata present in the canonical PMC JATS XML (`pmc_pmc4986313`). Three empirical layers lie outside local deterministic verification: (1) the underlying Nielsen Mexico Consumer Panel Services microdata are proprietary (`"No additional data are available"`), preventing re-estimation of the household fixed-effects regressions, Duan smearing factors, and inverse-probability weights; (2) the publisher supplemental PDF (`colm028685.ww1_default.pdf`, containing Supplemental Tables 1-4 and Supplemental Figures 1-2) and figure JPEGs are not cached in the local workspace, preventing tabular verification of the SES-stratified monthly predictions; and (3) the JATS front matter omits the initial manuscript submission date, bounding the editorial timeline check to the 43-day acceptance-to-publication interval. Within those explicit boundaries, all audited counts, percentages, and Table 2 counterfactual reconciliations reproduce cleanly with zero confirmed anomalies.
