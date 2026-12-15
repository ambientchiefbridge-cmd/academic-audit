# Audit Report: Variation in the COVID-19 infection–fatality ratio by age, time, and geography during the pre-vaccine era: a systematic analysis

- Work ID: `nutr-pmc8871594`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)02867-1`
- PMCID: `PMC8871594`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the pre-vaccine COVID-19 infection–fatality ratio (IFR) systematic analysis published in The Lancet in 2022 (DOI `10.1016/s0140-6736(21)02867-1`, PMCID `PMC8871594`). The canonical anchor is the NCBI PMC JATS XML full text (`pmc_pmc8871594`), recorded with its SHA-256 digest in `source_snapshot.json`. Note that the PMC XML carries the post-correction tag (`corrected version first appeared at thelancet.com on April 14, 2022`).

The study synthesizes age-specific mortality data from 213 locations and seroprevalence surveys (`2,073` all-age surveys from `53` countries and `718` age-specific surveys from `36` countries) using Bayesian spline and cascade meta-regression models to estimate single-year age-specific IFRs (Table 1) and time-varying all-age and age-standardised IFRs across `190` countries and territories (Table 2).

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to exact XML XPaths in `proof.json`. First, Results prose (`cesec80`) states: `Among 190 countries and territories, the age-standardised IFR varied from 0·173% (95% UI 0·058–0·676) to 1·159% (0·728–2·013) on April 15, 2020, and from 0·117% (0·036–0·417) to 0·771% (0·036–0·417) on Jan 1, 2021 (table 2).` Second, Table 2 (`tbl2`) states `for 190 countries and territories` in its caption, yet lists `Uganda` twice: once under Eastern sub-Saharan Africa (`Uganda 0·131% (0·056-0·263) 0·103% (0·047-0·198 0·090%...`) and identically under Western sub-Saharan Africa (`Uganda 0·131% (0·056-0·263) 0·103% (0·047-0·198)...`). Third, Table 2 for Peru on Jan 1, 2021 prints `0·771% (0·478–1·279)`. Fourth, Table 1 (`tbl1`) prints single-year IFR estimates from age 1 year through 100 years (`42·7856% (32·2380–53·8466)`).

## Deterministic Forensic Verification

Two checks confirmed localized reporting and typesetting defects, and two checks reproduced cleanly:

1. `chk-results-jan2021-asifr-ui-containment` (`regression_consistency` -> `REGRESSION_CI_STAT_IMPOSSIBILITY`): In Results, `0·771% (0·036–0·417)` places the point estimate `0.771` strictly outside the printed 95% UI `[0.036, 0.417]` (`0.771 > 0.417`). Table 2 shows that `0.036–0.417` is the 95% UI for Russia (`0.117%`), whereas Peru (`0.771%`) has 95% UI `0.478–1.279`.
2. `chk-t2-country-row-duplication` (`supplement_conservation`, `denominator_conservation` -> `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`): Table 2's caption and Results specify `190` countries and territories, yet summing country rows across the seven GBD super-regions (`29 + 35 + 33 + 21 + 5 + 21 + 47`) gives `191` rows (`+1` discrepancy) because `Uganda` is printed under both Eastern sub-Saharan Africa and Western sub-Saharan Africa.
3. `chk-t2-peru-jan2021-asifr-clean` (`regression_consistency` -> `REPRODUCED_CLEAN`): Table 2's Peru row (`0.771%`, 95% UI `0.478–1.279`) satisfies interval containment.
4. `chk-t1-age100-ifr-clean` (`regression_consistency` -> `REPRODUCED_CLEAN`): All 100 single-year rows of Table 1 satisfy 95% UI containment.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Scanning all 191 rows (1,528 cells) of Table 2 confirms that every point estimate in Table 2 itself lies inside its printed 95% UI, proving the `0·771% (0·036–0·417)` impossibility occurred when transcribing the Jan 1, 2021 range into the Results prose by copying Russia's UI (`0.036–0.417`) onto Peru's point estimate (`0.771%`). For the Table 2 row-count discrepancy, removing the duplicate `Uganda` row in Western sub-Saharan Africa leaves exactly `190` unique countries and shifts the April 15, 2020 all-age median from `0.465%` (`191` rows) to `0.466%` (`190` unique countries), matching the printed Results median of `0.466%`. This confirms the underlying modeling dataset contained `190` countries and the duplicate row was introduced during table typesetting.

## Falsification Checks & Alternative Explanations

We checked Table 2 footnotes and Methods to verify whether any country was intentionally split into two entries or whether `190` excluded a territory. Neither the Methods nor Table 2 footnotes explain a second Uganda entry, and the Eastern sub-Saharan Africa entry lacks two closing parentheses (`0·103% (0·047–0·198` and `0·349% (0·158–0·671`), whereas the Western sub-Saharan Africa entry at the bottom of the table contains the identical numbers with closing parentheses restored. For the `0·771% (0·036–0·417)` defect, asymmetric Bayesian credible intervals cannot place a posterior mean/median estimate outside its own 2.5th–97.5th percentile interval when the underlying Table 2 entry is `0·771% (0·478–1·279)`.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict applies strictly to the Results prose UI transcription error (`0·771% [0·036–0·417]`) and the duplicated `Uganda` row in Table 2. As stated in `what_still_stands`, the underlying Table 1 and Table 2 model estimates, the J-shaped age pattern of IFR, and the roughly 33% median IFR decline between April 2020 and January 2021 remain intact. This audit did not re-execute the external GitHub R/Python pipeline or inspect `appendix 1`–`appendix 3`.
