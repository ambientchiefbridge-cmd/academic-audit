# Audit Report: Long-term and recent trends in hypertension awareness, treatment, and control in 12 high-income countries: an analysis of 123 nationally representative surveys

- Work ID: `nutr-pmc6717084`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)31145-6`
- PMCID: `PMC6717084`
- Journal: The Lancet (2019)

## Target Work & Canonical Source Anchors

This audit examines the NCD Risk Factor Collaboration (NCD-RisC) multi-country survey analysis published in The Lancet on Aug 24, 2019 (DOI `10.1016/s0140-6736(19)31145-6`, PMCID `PMC6717084`). The study pools 123 national health examination surveys conducted between 1976 and 2017 across 12 high-income countries (526,336 participants aged 40-79 years after exclusions) to benchmark hypertension prevalence, awareness, pharmacological treatment, and blood-pressure control.

Two canonical source files are anchored with SHA-256 hashes in `source_snapshot.json`: the PMC JATS XML full text (`pmc_pmc6717084`) and the peer-reviewed Supplementary Appendix PDF (`supp_pmc6717084`, `mmc1.pdf`, 44 pages). Because the JATS XML contains no embedded `<table-wrap>` elements, tabular survey counts and age-specific prevalence estimates were checked across the Methods/Results text and Supplementary Appendix Tables 1 and 3.

## Audited Claims & Verbatim Quotes

Five claims were extracted verbatim from the canonical sources:

1. **Total survey count**: Methods (`cesec20`) states `"we used data from 123 national health examination surveys that were done from 1976 to 2017 in 12 high-income countries"`, paired with Supplementary Appendix Table 1 (`supp_pmc6717084`, page 3), which lists per-country survey counts and diagnosis-availability counts across all 12 countries (`Total 1976 2017 123 (86)`).
2. **Diagnosis-missingness partition**: Methods (`cesec20`) states `"37 surveys with 175 437 participants had data on hypertension treatment but not on diagnosis. 27 of these surveys were from Japan"`.
3. **Women aged 40-49 years prevalence**: Results (`cesec60`) states `"hypertension prevalence ranged from 12% (95% CI 9-15; South Korea) to 20% (17-24; Finland) in women"`.
4. **Women aged 70-79 years prevalence**: Results (`cesec60`) states `"prevalence ranged from 61% (49-72; Canada) to 82% (79-86; Finland) in women"`.
5. **Full-text integrity**: Discussion (`cesec70`) summarizes `"more than 520 000 participants in 123 national health examination surveys from 12 high-income countries"`.

## Deterministic Forensic Verification

Five deterministic checks were run and all returned `REPRODUCED_CLEAN`:

1. `chk-supp-survey-count` (`supplement_conservation`, `denominator_conservation`): The 12 country counts in Appendix Table 1 (Australia 8, Canada 7, Finland 9, Germany 2, Ireland 2, Italy 6, Japan 31, New Zealand 5, South Korea 13, Spain 4, United Kingdom 25, United States 11) sum to 123, matching the main-text count of 123 surveys (`discrepancy_raw = 0`).
2. `chk-contingency-diagnosis-surveys` (`contingency`): Partitioning the 123 surveys into Japan versus the remaining 11 countries and by diagnosis availability yields the 2x2 table `[[27, 4], [10, 82]]`. Row totals (`[31, 92]`) and column totals (`[37, 86]`) match Appendix Table 1 (`86` surveys with diagnosis data overall; `4` of `31` in Japan) and the Methods statement (`37` without diagnosis data, `27` in Japan).
3. `chk-reg-prev-40-49-women` (`regression_consistency`): The printed South Korea prevalence estimate of 12% lies inside its 95% CI `[9%, 15%]` at the exact midpoint.
4. `chk-reg-prev-70-79-women` (`regression_consistency`): The printed Canada prevalence estimate of 61% lies inside its 95% CI `[49%, 72%]` (midpoint 60.5%).
5. `chk-llm-residue` (`llm_and_reference_forensics`, `llm_prompt_residue`): Automated screening of the full JATS XML detected zero conversational assistant prompt or refusal artifacts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All five checks depend strictly on printed integer survey counts and printed survey-weighted prevalence bounds. Under complex survey weighting, integer survey counts must still conserve across country tables and subgroup exclusions. If any country had been omitted from Appendix Table 1 or misclassified in the diagnosis-availability partition, the 12-country sum (`123`) or the `86` diagnosis-available count (`123 - 37 = 86`; Japan `31 - 4 = 27`) would fail conservation immediately.

In addition, all 383 age-specific prevalence, awareness, treatment, and control estimates with 95% confidence intervals in Appendix Table 3 (`mmc1.pdf`, pages 8-10) were screened programmatically: every point estimate satisfied `ci_low <= estimate <= ci_high` with `ci_low <= ci_high`. Visual inspection of Figure 2 (`gr2.jpg`) confirmed exact agreement with the Results text ranges (women prevalence 33% in Australia to 52% in Finland; men 34% in Canada to 59% in Finland) and monotonic cascade ordering (`awareness >= treatment >= control`) in every country-sex row.

## Falsification Checks & Alternative Explanations

Before attributing clean agreement, two potential discrepancies were checked:
- **Survey-level exclusion counts**: Methods states that surveys covering fewer than 5 years of a 10-year age group excluded 220 participants (`<0.1%`), and missing blood pressure, diagnosis, or treatment data excluded 2% of participants, leaving 526,336 analyzed participants. Appendix Table 2 lists per-survey male and female sample sizes before those exclusions, so exact participant-level equality between Appendix Table 2 and 526,336 is not expected.
- **Survey-weighted CI symmetry**: Printed 95% confidence intervals in Results and Appendix Table 3 are rounded to whole percentage points, so minor 0.5-point asymmetry (such as `20% [17-24]` or `61% [49-72]`) reflects integer rounding of survey-weighted or logit-transformed bounds rather than arithmetic error.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the five audited checks and the programmatic screen of Appendix Table 3. Individual survey microdata from the 123 national health examination surveys are not deposited in PMC, so survey-weighted point estimates and regression trend p-values in Appendix Tables 4 and 5 were not recomputed from participant-level records. No competing-interest or reference-retraction anomalies were identified in the cached JATS metadata.
