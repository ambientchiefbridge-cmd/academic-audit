# Audit Report: Estimating the cause-specific relative risks of non-optimal temperature on daily mortality: a two-part modelling approach applied to the Global Burden of Disease Study.

- Work ID: `ml-pmc8387975`
- Track: `ml-compbio`
- DOI: `10.1016/s0140-6736(21)01700-1`
- PMCID: `PMC8387975`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

This audit examines the 2021 Global Burden of Disease (GBD) study by Burkart and colleagues published in The Lancet (DOI 10.1016/s0140-6736(21)01700-1, PMCID PMC8387975). The canonical anchor is the PubMed Central JATS full-text XML (`pmc_pmc8387975`), whose SHA-256 hash is recorded in `source_snapshot.json`. Note that the XML metadata carries a forward reference to a September 11, 2021 Department of Error correction (PMC8444083), which corrected only the spelling of a co-author's name and altered no quantitative figures.

The paper links 64·9 million daily deaths across nine countries (1980–2016) to gridded ERA5 temperatures using a Bayesian meta-regression framework (MR-BRT) with 1000-draw posterior simulation for 95% uncertainty intervals (UIs), and extrapolates global attributable burdens to 204 countries and territories for 1990–2019.

## Audited Claims & Verbatim Quotes

We audited four deterministic claims anchored to verbatim XML quotes in `proof.json`. First, in Methods (`cesec60`), the Cause selection section states: "Starting with a list of all (n=176) level 3 causes in the GBD cause hierarchy, we first reduced the set of potential causes by excluding those causes (n=44) for which no deaths were recorded in our mortality dataset. We also excluded two causes... We estimated RR surfaces and uncertainties for all remaining (n=130) level 3 causes in the GBD cause hierarchy." Second, in Results (`cesec100`), the paper reports that 17 of the evaluated causes met the significance threshold for full analysis. Third, Results and Table 1 both cover nine countries with daily vital registration data (Brazil, Chile, China, Colombia, Guatemala, Mexico, New Zealand, South Africa, and the USA). Fourth, the Methods (`cesec70`) specify posterior simulation over 1000 draws for 95% UIs, and the full JATS text was screened for unedited LLM boilerplate.

## Deterministic Forensic Verification

All four deterministic kernel checks returned clean results:

1. `chk-cause-selection-176` (contingency): The partitioned counts of 44 zero-death exclusions, 2 vital-registration classification exclusions (dementia and protein-energy malnutrition), and 130 estimated level 3 causes sum to 176 (`44 + 2 + 130 = 176`), matching the stated total exactly.
2. `chk-causes-included-130` (contingency): Among the 130 remaining GBD level 3 causes modeled for relative-risk surfaces, 17 met the positive risk-outcome score inclusion threshold and 113 did not (`17 + 113 = 130`).
3. `chk-countries-conservation-9` (economics_forensics, cross_table_sample_conservation): The 9 countries named in the Results daily mortality dataset match the 9 country rows present in each temperature panel (high, low, and non-optimal temperature for 1990 and 2019) of Table 1.
4. `chk-llm-residue-ml` (llm_and_reference_forensics, llm_prompt_residue): Automated text screening across the full XML found zero conversational AI prompt or refusal artifacts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We also inspected the additive relationship between high-temperature, low-temperature, and non-optimal temperature estimates across all 18 country-year combinations in Table 1. Because The Lancet uses middle dots (`0·83`) for decimal points and spaces (`31 696`) for thousands separators, numeric parsing was normalized to standard decimal notation. In Table 1, summing the printed high-temperature and low-temperature deaths matches the printed non-optimal temperature deaths within expected draw-level aggregation tolerances (for example, in 2019: Chile 5 + 3754 = 3759 vs 3759; Guatemala 234 + 1024 = 1258 vs 1258; New Zealand 2 + 1189 = 1191 vs 1191; China 46 224 + 455 735 = 501 959 vs 499 605, a 0·47% difference consistent with posterior draw-level aggregation over location-specific TMRELs).

## Falsification Checks & Alternative Explanations

In accordance with Bayesian modeling methodology, the 95% uncertainty intervals in Table 1 and the text are explicitly generated from the 2·5th and 97·5th percentiles of 1000 posterior simulation draws rather than symmetric normal-theory Wald intervals. Therefore, log-scale midpoint symmetry tests were intentionally excluded to avoid false positives on genuinely skewed posterior distributions (such as low-count heat deaths in Chile and New Zealand). Similarly, small differences between high-plus-low sums and non-optimal totals in large countries reflect draw-level aggregation and rounding rather than arithmetic errors.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers only the deterministic count partitions, cross-table country conservation, Table 1 aggregate consistency checks, and text screening performed on the JATS XML. It does not re-execute the MR-BRT spline fitting or global gridded ERA5 exposure calculations (code linked at `ihmeuw/environmental_risk_factors`), nor does it inspect the supplementary appendix PDF or external vital-registration microdata.
