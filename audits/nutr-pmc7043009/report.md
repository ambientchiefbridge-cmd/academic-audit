# Audit Report: Impact of HPV vaccination and cervical screening on cervical cancer elimination: a comparative modelling analysis in 78 low-income and lower-middle-income countries

- Work ID: `nutr-pmc7043009`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30068-4`
- PMCID: `PMC7043009`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2020 comparative modelling analysis by Brisson and colleagues in *The Lancet* (DOI `10.1016/s0140-6736(20)30068-4`), projecting cervical cancer incidence reductions and elimination timing across 78 low-income and lower-middle-income countries (LMICs) using three transmission-dynamic models. The canonical source anchor is the PMC JATS full-text XML (`pmc_pmc7043009`), hashed in `source_snapshot.json`.

A trial identifier (`NCT02328872`, paired with `ACTRN12613001207707`) appears only in the conflict-of-interest disclosure referencing the Compass trial in Australia, not as a registration for this modelling study. The JATS file contains one table (`tbl1`) and five figure captions. No figure image was digitized, so all audited values derive strictly from the printed Table 1 and article text.

## Audited Claims & Verbatim Quotes

Four deterministic checks examined the country-count partitions and country-level elimination percentages reported in Table 1. The overall cohort comprises 78 LMICs (`All low-income and lower-middle-income countries (n=78)`), subdivided into two World Bank income strata (`Low-income countries (n=34)` and `n=44`) and six World Bank regions (`East Asia and Pacific (n=12)`, `Europe and central Asia (n=6)`, `Latin America and Caribbean (n=5)`, `North Africa and Middle East (n=7)`, `South Asia (n=7)`, and `Sub-Saharan Africa (n=41)`).

Under the girls-only vaccination scenario (`Vaccination only`), Table 1 prints overall elimination percentages across 78 countries of "60·3 (57·7–65·4)" for the base-case threshold (four or fewer cases per 100 000 women-years), "98·7 (88·5–100·0)" for ten or fewer cases per 100 000, and "87·2 (37·2–98·7)" for an 85% or greater reduction. For the base-case threshold, Table 1 prints "44·1" for `n=34` and "72·7" for `n=44`.

## Deterministic Forensic Verification

1. `chk-region-country-conservation` (supplement_conservation). The six regional country counts (12, 6, 5, 7, 7, and 41) sum exactly to 78, matching the stated 78 LMICs with zero unaccounted countries. Verdict: REPRODUCED_CLEAN.
2. `chk-income-country-conservation` (supplement_conservation). The two World Bank income-level strata (34 and 44) sum exactly to 78 countries. Verdict: REPRODUCED_CLEAN.
3. `chk-t1-all-lmic-vax-only-pcts` (contingency). For `n=78`, integer counts of 47, 77, and 68 countries yield exact percentages of 60.26%, 98.72%, and 87.18%, reproducing the printed 60.3%, 98.7%, and 87.2% at one decimal place. Verdict: REPRODUCED_CLEAN.
4. `chk-t1-income-strata-elim4` (contingency). For the base-case threshold under vaccination only, 15/34 (44.12% -> 44.1%) and 32/44 (72.73% -> 72.7%) reproduce at one decimal place, and 15 plus 32 equals 47, reconciling exactly to the 47/78 (60.3%) overall count. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because every `Countries (%)` cell in Table 1 represents an integer number of countries divided by a fixed group size (`n`), rounding to one decimal place is tightly constrained: at `n=78`, each single country shifts the percentage by 1.28 percentage points, leaving a unique integer numerator for every printed percentage. Extending this check across all 57 non-zero and non-100% regional and income-level percentages printed in Table 1 confirms that every one matches a unique integer numerator without remainder.

## Falsification Checks & Alternative Explanations

Discrepancies seen but not counted: in Table 1 under `World Bank income levels`, the second stratum (`n=44`) is printed with the label "Low-income and lower-middle-income countries (n=44)" instead of "Lower-middle-income countries (n=44)". Because the first stratum is `Low-income countries (n=34)`, the two sum to 78 (`34 + 44`), and the 2020 incidence in the `n=44` row (17.8 per 100 000) is lower than both the low-income row (32.7) and the combined all-LMIC row (19.8), this is a typographical label slip rather than a numeric discrepancy. No trial-registry check was applied because the paper is a comparative modelling study.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the Table 1 country partitions and elimination percentages checked above. It does not validate the internal transmission dynamics or calibration parameters of the three underlying models (Policy1-Cervix, Harvard, and HPV-ADVISE), nor does it evaluate the supplementary appendix tables. The precheck reference lookup returned HTTP 429, so external citation verification was not performed.
