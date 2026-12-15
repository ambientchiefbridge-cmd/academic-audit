# Audit Report: Mapping diphtheria-pertussis-tetanus vaccine coverage in Africa, 2000-2016: a spatial and temporal modelling study

- Work ID: `nutr-pmc6497987`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)30226-0`
- PMCID: `PMC6497987`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a continent-wide Bayesian model-based geostatistical analysis estimating annual first-dose (DPT1), third-dose (DPT3), and relative dropout (DPT1-3) coverage at `5 x 5 km` and second-administrative-unit resolution across 52 African countries from 2000 to 2016, published in *The Lancet* (Mosser et al., 2019; DOI `10.1016/s0140-6736(19)30226-0`). The canonical source anchor recorded in `source_snapshot.json` is the PMC JATS XML (`pmc_pmc6497987`), pinned by SHA-256 hash.

The study uses 183 household surveys covering 881 268 children aged 12-59 months across 49 countries, stacked ensemble covariates, and integrated nested Laplace approximation (INLA) in R, calibrated at the national level to GBD 2017 estimates. No ClinicalTrials.gov registration applies because this is a secondary observational spatial modelling study.

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to verbatim passages in the canonical JATS XML:

1. Country-level survey coverage conservation (`cesec20`): "Vaccination status, age, and geographical location were extracted for 881 268 children in 183 surveys done in 49 countries across Africa." paired with "In three countries (South Africa, Libya, and Cape Verde), no surveys that included cluster-level information on both DPT vaccination coverage and subnational geographical information were identified."
2. Administrative over-reporting proportions (`cesec10`): "In 2016, 46 countries in Africa reported subnational administrative DPT3 coverage to WHO and UNICEF. In these, 38 countries reported at least one subnational administrative unit with more than 100% coverage, and more than half (24 of 46) reported coverage higher than 100% for more than a quarter of administrative units."
3. Global Vaccine Action Plan (GVAP) district-level target attainment (`cesec100`): "Of the 52 countries in this analysis, two (Morocco and Rwanda) were estimated to have already met the GVAP threshold of 80% DPT3 coverage or higher in all second-level administrative units in 2016 with high" posterior probability (>95%).
4. Full-text language and prompt-residue screen (`cesec20`): anchored to "This analysis combined survey data and a suite of spatial covariates in a two-step Bayesian model-based geostatistical framework".

## Deterministic Forensic Verification

All four deterministic checks returned `REPRODUCED_CLEAN`:

1. `chk-country-coverage-conservation` (`supplement_conservation`): The 49 countries with subnational survey data plus the 3 explicitly listed countries without subnational survey cluster data (South Africa, Libya, and Cape Verde) sum exactly to the 52 African countries modeled (`49 + 3 = 52`, unexplained gap = 0).
2. `chk-admin-reporting-contingency` (`contingency`): Out of 46 reporting countries in 2016, `24 / 46 = 52.17%` (strictly greater than half, as stated) reported coverage exceeding 100% in more than a quarter of administrative units, with `24 + 22 = 46`.
3. `chk-gvap-attainment-contingency` (`contingency`): Two countries (Morocco and Rwanda) achieving the >=80% district-level GVAP threshold and 50 countries not achieving it with high certainty sum to `52`, conserving the study's country denominator.
4. `chk-llm-residue` (`llm_and_reference_forensics`): Full-text screening of the JATS XML confirmed zero unquoted conversational AI assistant prompt or refusal patterns.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All country-level partitions and proportional statements in the JATS XML conserve their respective denominators (`52` modeled countries, `46` administrative-reporting countries). Complementary continental percentage splits reported in Results also sum to `100.0%`: second-level administrative units with increased versus decreased DPT3 coverage sum to `72.3% + 27.7% = 100.0%`, and units with increased versus decreased DPT1 coverage sum to `69.5% + 30.5% = 100.0%`. Note that `cesec40` defines absolute dropout algebraically as `DPT3 - DPT1` and relative dropout as `(DPT3 - DPT1)/DPT1`, whereas Figure 6 defines it as "first dose minus third dose; DPT1-3" and reports positive dropout percentages (`8.8%` to `61.9%`); this is a sign-convention wording difference in Methods rather than a numerical error in reported estimates.

## Falsification Checks & Alternative Explanations

We verified three potential false-positive traps: (a) Lancet spacing in `881 268 children` represents a space thousands separator (`881,268`), not two separate integers; (b) Lancet middle dots (`72·3%`, `95% UI 64·6–80·3`) represent decimal points; and (c) all reported uncertainty ranges are Bayesian `95% UI` credible intervals derived from 1000 posterior INLA draws, which are naturally asymmetric on the probability scale and were appropriately excluded from parametric log-normal ratio symmetry checks.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers country-level data-coverage conservation, 2016 administrative reporting proportions, GVAP target-attainment counts, complementary continental percentage totals, and AI text screening. Because the main article contains six map/box-plot figures and zero `<table-wrap>` XML tables, pixel-level `5 x 5 km` posterior means, UIs, and district-level estimates were not recomputed from underlying DHS/MICS microdata or INLA model code.
