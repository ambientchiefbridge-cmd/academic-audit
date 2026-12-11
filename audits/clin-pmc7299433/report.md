# Audit Report: Respiratory Syncytial Virus Vaccination during Pregnancy and Effects in Infants.

- Work ID: `clin-pmc7299433`
- Track: `clinical-trials`
- DOI: `10.1056/nejmoa1908380`
- PMCID: `PMC7299433`
- Journal: The New England journal of medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc7299433` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7299433&retmode=xml` (SHA-256: `60b91672ed1f1d4f139938d4868db553516b05b31b99d09d82efbab251fb4b52`)
- `ctgov_nct02624947` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02624947` (SHA-256: `6a1ecab8167802b7e2c7282fb5ef76b07b76dbe278e0fdb026c89af5fdbaf6cf`)

This Phase 3 randomized, observer-blind, placebo-controlled trial (Madhi et al., 2020; NCT02624947) evaluated maternal immunization with a recombinant respiratory syncytial virus (RSV) F-protein nanoparticle vaccine across 87 sites in 11 countries. Between 03 December 2015 and 02 May 2018, 4,636 pregnant women were enrolled and randomized to vaccine or placebo (1:1 in the first season, 2:1 thereafter), yielding 4,579 live births, 4,195 infants in the per-protocol (PP) efficacy population (1,430 placebo, 2,765 vaccine), and 4,527 infants in the expanded intent-to-treat (eITT) efficacy population (1,547 placebo, 2,980 vaccine). The safety tabulations in Tables 1 and 2 cover 4,629 maternal participants (1,582 placebo, 3,047 vaccine) and 4,572 infants (1,562 placebo, 3,010 vaccine) as of a 09 July 2019 database update. ClinicalTrials.gov records show prospective registration submitted on 04 December 2015 and posted on 09 December 2015, primary completion on 28 December 2018, study completion on 12 July 2019, and posted trial results updated on 06 May 2025.

## Audited Claims & Verbatim Quotes

Two localized numerical inconsistencies and four cross-check benchmarks were anchored verbatim against the canonical JATS XML (`pmc_pmc7299433`) and ClinicalTrials.gov JSON (`ctgov_nct02624947`):

1. **LMIC 180-day eITT RSV-MS-LRTI vaccine efficacy and confidence interval (`sec3`)**:
   > "VE through 180 days was uniformly positive (95%CI >0) in the eITT analyses for RSV-MS-LRTI (42.2%; 95%CI: 16.2 to 20.1), RSV-LRTI hospitalization (53.0%; 95%CI: 31.6 to 67.8) and RSV-LRTI with severe hypoxemia"
2. **Table 2 maternal any treatment-emergent adverse events (`table-wrap[@id='t0002']`)**:
   > "Event Placebo (N = 1582) RSV F Vaccine (N = 3047) Total (N = 4629) Any treatment-emergent AEs 1204 (76.1) 2501 (82.1) 3706 (80.1) Solicited AEs (reactogenicity w/i 7 days of dose) 653 (41.3) 1738"
3. **Table 4 primary endpoint PP and eITT 0-90 days (`table-wrap[@id='t0004']` and `abstract`)**:
   > "NNV ‡ Medically-significant RSV LRTI ( see footnotes for definition) Day 0 to 90, % (n/N) 2.45 (35/1430) 1.48 (41/2765) 39.4 5.3 to 61.2 † (97.52% CI: -1.0 to 63.7) 4.01 (62/1547) 2.35 (70/2980)"
   > "met per protocol criteria for efficacy (i.e. 97.52% lower bound >30%), vaccine efficacy was 39.4% (97.52% CI: -1.0, 63.7%; p=0.0278) in infants 0-90 days age."
4. **Statistical estimation method (`sec2`) and Table 2 snapshot footnote (`table-wrap[@id='t0002']`)**:
   > "validated by an independent adjudication committee of three pediatricians before unblinding. VE estimates were based on the relative risk and its confidence interval (CI) obtained from Poisson regression with robust error variance."
   > "for infant subjects; with analyses generated from data included in a database update as of 9 July 2019. The safety database remained open as of this tabulation."

## Deterministic Forensic Verification

Running the deterministic verification kernels against `proof.json` confirms two localized arithmetic/CI contradictions while verifying the trial's core efficacy and registry data as clean:

- **`chk_lmic_mslrti_ci` (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`) -> `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`**: Converting the reported LMIC 180-day eITT RSV-MS-LRTI vaccine efficacy (`VE = 42.2%`, 95% CI: `16.2%` to `20.1%`) to relative risk (`RR = 1 - VE/100`) yields `RR = 0.578` against a reported 95% CI of `[0.799, 0.838]`. The point estimate (`0.578`) lies strictly outside the reported interval (`point_outside_ci`), with a geometric midpoint of `0.8183` (corresponding to `VE = 18.2%`) and log-scale asymmetry `z = 28.5923`.
- **`chk_table2_maternal_teae_sum` (`contingency`) -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`**: In Table 2, maternal participants with any treatment-emergent AE sum across randomized arms to `1,204 + 2,501 = 3,705` out of `N = 4,629` (`80.04%`, rounding to `80.0%`), whereas the Total column prints `3,706 (80.1%)` (`col_total_mismatch`: reported `3,706` vs actual `3,705`; complementary non-events `923` vs `924`; `percentage_mismatch` against `3,705/4,629`). All other 34 event rows in Table 2 sum identically across arms.
- **Clean Core Checks (`REPRODUCED_CLEAN`)**: Table 4 PP primary endpoint counts (`35/1,430 = 2.45%` vs `41/2,765 = 1.48%`, `N = 4,195`), the primary log-RR Wald test (`z = -2.20`, recomputed `p = 0.027807` vs reported `p = 0.0278`), Table 4 PP RR CI log-symmetry (`RR = 0.606`, 95% CI `[0.388, 0.947]`, log-midpoint `0.6062`, `asymmetry_z = 0.0014`), and ClinicalTrials.gov `NCT02624947` alignment (outcome token Jaccard `1.0`, prospective submission 3 days after study start, and exact match on PP primary/secondary counts) all reproduced cleanly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `chk_lmic_mslrti_ci`, the trial's Poisson regression model estimates `log(RR) +/- z * SE` symmetrically on the log-RR scale before transforming to `VE = 100 * (1 - RR)`. Holding the reported point estimate `VE = 42.2%` (`RR = 0.578`) and the lower VE bound `16.2%` (`RR_high = 0.838`) fixed, log-scale symmetry (`log(RR) - log(RR_low) = log(RR_high) - log(RR)`) requires `RR_low = 0.578^2 / 0.838 = 0.3987`, corresponding to an upper VE bound of `60.1%` rather than `20.1%`. Thus, printing `20.1` instead of `60.1` represents a single-digit typographical substitution (`2` for `6`) rather than an asymmetric confidence limit. Under 1-decimal reporting (`+/- 0.05` percentage points, or `+/- 0.0005` on RR), rounding tolerance cannot bridge the `22.1` percentage-point gap between `42.2%` and `20.1%` (or the `40.0` percentage-point gap to `60.1%`).

For `chk_table2_maternal_teae_sum`, conservation requires `n_placebo + n_vaccine = n_total`. At `N = 4,629`, `3,705` events yield `80.0389%` (`80.0%`), whereas `3,706` events yield `80.0605%` (`80.1%`). Reproducing `3,706 (80.1%)` requires incrementing either placebo (`1,205`, `76.2%`) or vaccine (`2,502`, `82.1%`) by 1 participant, or correcting the Total cell to `3,705 (80.0%)`.

## Falsification Checks & Alternative Explanations

- **Asymmetric CI methods and rounding (`chk_lmic_mslrti_ci`)**: Verified from `sec2` that VE confidence intervals were computed from Poisson regression with robust error variance, which produces log-symmetric bounds across all 24 rows of Table 4. No standard asymmetric CI method (exact binomial, profile likelihood, or bootstrap) can place the point estimate `42.2%` outside its own `[16.2%, 20.1%]` interval.
- **Missingness or differential denominators (`chk_table2_maternal_teae_sum`)**: Table 2 Footnote 1 notes that the safety database remained open on 09 July 2019 so counts might change in the final clinical study report, and ClinicalTrials.gov (`2025-05-06` results update) indeed reflects final safety denominators of `3,045` and `1,581`. However, within the same Table 2 snapshot, all three columns share the fixed header denominators `1,582 + 3,047 = 4,629`, and every other event row sums exactly, ruling out missingness or differential column cutoffs for the `+1` excess in `3,706`.
- **Additional prose-vs-table transpositions noted in full text**: Two non-kernel text discrepancies were observed during cross-checking: (1) the Abstract reports eITT 0-90 day RSV-MS-LRTI VE as `41.4% (95%CI: 5.3, 61.2%)`, transposing the PP 95% CI (`5.3 to 61.2`) onto the eITT estimate whose Table 4 and Results 95% CI is `18.0 to 58.1%`; and (2) Results (`sec3`) reports PP all-cause LRTI with severe hypoxemia (0-90 days) as `46.0% (95%CI: 21.8 to 64.2)`, transposing the eITT 95% CI (`21.8 to 64.2`) onto the PP estimate whose Table 4 95% CI is `18.7 to 64.1%`.

## Limitations & Scope of Verdict

This audit verified the canonical JATS XML (`pmc_pmc7299433`) and ClinicalTrials.gov APIv2 JSON (`ctgov_nct02624947`) records. The supplementary appendix (`Supplementary Table S4`, `Supplementary Table S7`, and `Supplementary Table S8`) was not included in the cached canonical bundle. Consequently, the LMIC subgroup table (`Table S7`) could not be inspected directly to confirm `60.1%` as the original tabulated upper bound for `42.2% (95%CI: 16.2 to 20.1)`, nor could `Table S4` be inspected to reconcile the prose infant pneumonia SAE rates (`2.6%` vs `5.1%`, `49.4%` reduction) against Table 2's single MedDRA term row (`64/3,010 = 2.1%` vs `70/1,562 = 4.5%`). Importantly, the confirmed findings reflect localized reporting/typographical discrepancies in one subgroup prose CI and one safety table total cell; the trial's primary and secondary efficacy tables, p-values, and ClinicalTrials.gov outcome alignment reproduced cleanly.
