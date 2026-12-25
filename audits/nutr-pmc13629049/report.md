# Forensic Audit: nutr-pmc13629049 (FINDING_CONFIRMED)

## Target Work & Canonical Source Anchors

- Title: Inequitable nutritional impact of India's first COVID-19 lockdown: a national cross-sectional analysis
- Authors: Anushka Reddy Marri (corresponding; ORCID 0000-0003-4158-7576), Madolyn R. Dauphinais, Leonardo Martinez (ORCID 0000-0003-0954-8489), Meagan Karoly, Finn McQuaid (ORCID 0000-0001-6199-0931), Pranay Sinha (ORCID 0000-0002-4233-0871)
- Institutions: Boston University (ROR 05qwgg493) and London School of Hygiene and Tropical Medicine (ROR 00a0jsq62)
- Venue: BMC Global and Public Health (ISSN 2731-913X), published 2026-10-01
- Editorial timeline: received 2025-10-30, accepted 2026-09-07, published 2026-10-01 (312-day turnaround)
- Canonical identifiers: DOI 10.1186/s44263-026-00326-2, PMCID PMC13629049, PMID 42823748
- Track and stratum: nutrition-epi, stratified_random
- Canonical JATS XML URL: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13629049&retmode=xml`
- JATS XML SHA-256: `712189db5cca37bdea39882f48e266b7f527e73c6f3351355f972aad9467c43a`
- Pinned archived R script: `anrmarri/india-lockdown-nutrition-nfhs5-marri` at commit `7c5e8e2cbd0c6964d8aaedd52e967fcac33a72bc` (archived as Zenodo v3.0, `https://doi.org/10.5281/zenodo.21798750`), file `women_nfhs5_aug2026.R` (27,477 bytes, SHA-256 `2d8229d5eac0f6efdf6992dcfd19dc5975c650d7aca6a84da6581e80d3d83b11`)
- Handling editors in JATS metadata: none recorded (`work_meta.editors` is empty). Co-author Finn McQuaid carries `contrib-type="author"` and discloses editorial board membership at BMC Global and Public Health inside the Competing interests note; he is not recorded as a handling editor.

Adaptive priority metadata (`priority_profile.json`) linked this work via `same_funder` (`NIAID NIH HHS`) to two prior confirmed findings (`appl-pmc5358512`, `NUCLEOTIDE_REAGENT_MISMATCH`; `psyc-pmc8939766`, `UNDECLARED_SUBSET_DEPENDENCE`) and one clean audit (`appl-pmc13766613`). NIAID is a broad federal agency, and both linked audits involve disjoint author teams and unrelated biomedical topics (TAM receptors in microglia and SARS-CoV-2 vaccine neutralization). Neither prior discrepancy class recurs in this article.

## Audited Claims & Verbatim Quotes

This cross-sectional study analyzes India's fifth National Family Health Survey (NFHS-5, 2019-2021) to compare adult underweight, child wasting, and anemia prevalence before (June 2019 to March 2020) and after (June 2020 to April 2021) India's first nationwide COVID-19 lockdown. Two deterministic checks are sealed in `proof.json`:

1. Matched claim consistency check (`chk-claim-women-q1-ci-lower`) comparing the published Results prose against the authors' archived Zenodo v3.0 R script for adult women in wealth quintile Q1:
   - PMC13629049 JATS XML (Results): "Among adult women, the odds of underweight status were unchanged in the poorest quintiles [Q1 aOR 1.01, 95% CI: 0.95–1.05], and declined significantly in the third through fifth quintiles [Q5 aOR 0.78, 95% CI: 0.73–0.83] and overall [aOR: 0.90, 95% CI: 0.88–0.92]."
   - Pinned `women_nfhs5_aug2026.R` (lines 617-622, commit `7c5e8e2cbd0c6964d8aaedd52e967fcac33a72bc`): `undernutrition_women <- data.frame(Group = c("Q1", "Q2", "Q3", "Q4", "Q5", "Overall"), aOR = c(1.01, 0.97, 0.93, 0.81, 0.78, 0.90), Lower_CI = c(0.97, 0.93, 0.89, 0.77, 0.73, 0.88), Upper_CI = c(1.05, 1.01, 0.97, 0.85, 0.83, 0.92))`
2. Competing interests disclosure check (`chk-coi-xml-disclosure`):
   - PMC13629049 JATS XML (Declarations): "FM is an editorial board member of BMC Global and Public Health. The remaining authors declare no competing interests."
   - Funding anchor: "This study received no specific funding. PS is supported by NIH/NIAID grant K01AI167733 and a Department of Medicine Career Investment Award from the Boston University Chobanian and Avedisian School of Medicine."

## Deterministic Forensic Verification

One deterministic kernel check confirmed a reporting inconsistency (`CLAIM_CONSISTENCY_MISMATCH`), and one competing-interests check reproduced cleanly (`REPRODUCED_CLEAN`), yielding an overall verdict of `FINDING_CONFIRMED` with severity `tier2_table_arithmetic` and headline impact `does_not_affect_headline`.

| Check ID | Check Type | Comparison | Kernel Verdict |
| --- | --- | --- | --- |
| `chk-claim-women-q1-ci-lower` | `claim_consistency` (`matched`) | Left: 1.01 (0.95 to 1.05) vs. Right: 1.01 (0.97 to 1.05) | `CLAIM_CONSISTENCY_MISMATCH` (`differences: ["lower"]`) |
| `chk-coi-xml-disclosure` | `funding_coi` (`intra_xml_industry_funder_omission`) | JATS funding group vs. Competing interests statement | `REPRODUCED_CLEAN` |

Precheck screening scanned 0 inline NHST tuples (`t`, `F`, or `chi2` with explicit `p`), 0 clinical trial NCT identifiers, and 0 spinbot phrases. No industry FundRef identifiers appear in `<funding-group>`, which lists only NIH/NIAID grant K01AI167733 and a Boston University Department of Medicine Career Investment Award. Cross-checks of recent Europe PMC XML records linked to the authors' ORCIDs (PMC13799322, PMC12959690, PMC13396190, PMC12925595, PMC13141030) identified public and philanthropic funding (Gates Foundation, NIH, Warren Alpert Foundation, Burroughs Wellcome Fund/ASTMH, CRDF Global) with no undisclosed industry conflict.

## Counterfactual Mechanism & Sensitivity Analysis

Figure `diagrams/mechanism.svg` compares the confirmed prose-versus-code confidence interval mismatch alongside auxiliary inspection of PMC Figure 3.

![Two-panel comparison of log-scale CI symmetry for women Q1 underweight and child wasting concentration index values across article sources](diagrams/mechanism.svg)

For adult women Q1 underweight, the Results prose lower bound (`0.95`) differs from both `women_nfhs5_aug2026.R` (`0.97`) and PMC Figure 2 (`1.01 (0.97-1.05)`) by `0.02`, exceeding the combined two-decimal rounding tolerance of `0.01`. On the log-odds scale used by R's `svyglm` and `confint`, `ln(1.01) - ln(0.95) = 0.0612` while `ln(1.05) - ln(1.01) = 0.0388`. The geometric mean of the prose interval is `0.9987`, and allowing full two-decimal rounding on all three values implies a point estimate in `[0.9937, 1.0038]`, disjoint from `[1.0050, 1.0150]`. By contrast, the script and Figure 2 interval (`0.97` to `1.05`) has `d_lo = 0.0404`, `d_hi = 0.0388`, and geometric mean `1.0092`, matching symmetric Wald bounds centered at `1.01`. Both intervals span `1.00`, so the null finding for Q1 women underweight is unaffected.

Auxiliary visual and arithmetic review identified three further non-sealed documentation observations:

- In PMC Figure 3 Panel 1 (men underweight), the printed text label reads `Pre-lockdown: -0.14`, `Post-lockdown: -0.16`, whereas Results prose states `-0.13 to -0.16`. In Panel 3 (children under five wasting), the printed text label reads `Pre-lockdown: -0.022`, `Post-lockdown: -0.028`, whereas Results prose states `-0.06 to -0.10`. An equal-quintile approximation from Table 3 yields `-0.049` (pre) and `-0.088` (post), and direct pixel integration of the plotted red post-lockdown curve yields approximately `-0.098`. The printed `-0.022` equals the Results prose value for children's anemia pre-lockdown concentration index. Separately, the Figure 3 caption states that curves lying "further below the line of equity" indicate greater concentration among poorer quintiles, whereas the plotted curves sit above the 45-degree diagonal, matching Methods ("Concave curves indicate concentration among poorer populations").
- The Discussion states that anemia "Improvements were particularly limited among poorer children," whereas Table 3 reports percentage-point declines in children's anemia of `-6.3 pp` (Q1), `-6.0 pp` (Q2), `-6.6 pp` (Q3), `-7.0 pp` (Q4), and `-2.5 pp` (Q5), and the Conclusions state that "anemia improved across all groups and more substantially among poorer quintiles."
- In all three primary R scripts, `make_ci_curve` filters only `!is.na(.data[[q]])` when summing `w_pop`, leaving rows with missing outcomes in the denominator of cumulative population share `x` while `na.rm = TRUE` drops them from `w_cases`. The `rineq::ci` calls used to compute the printed concentration indices run separately.

## Falsification Checks & Alternative Explanations

Alternative explanations were evaluated before confirming `CLAIM_CONSISTENCY_MISMATCH`:

- Context matching: both `pmc_pmc13629049` and `gh_women_r` describe the exact same estimand (survey-weighted logistic regression adjusted odds ratio comparing post-lockdown versus pre-lockdown underweight, BMI < 18.5 kg/m2, among women aged 15-49 in wealth quintile Q1, adjusted for age, caste, and religion).
- Rounding tolerance: the `0.02` difference between `0.95` and `0.97` exceeds twice the maximum two-decimal rounding bound (`0.01`). Among all 14 aOR and 95% CI pairs in Results prose, only this single entry failed two-decimal log-scale Wald rounding feasibility; the other 13 pairs (including men Q2 `1.25 [1.12-1.40]`, women Q5 `0.78 [0.73-0.83]`, women overall `0.90 [0.88-0.92]`, and child Q5 `0.66 [0.57-0.76]`) are log-scale feasible.
- Table 2 percentages were not subjected to a naive integer `n/N` contingency check because the Table 2 legend states that prevalences are adjusted for age, caste, and religion using marginal standardization.
- Table 1 and Table 2 totals differ for men (`101,839` vs. `101,010`) and children (`224,218` vs. `222,233`) because Table 1 lists unweighted analytical sample sizes while Table 2 lists survey-weighted totals.
- Table 3 pre-to-post percentage-point changes match every difference quoted in the Results prose exactly (`+1.0%`, `+3.0%`, `-1.3%`, `-1.4%` for men underweight; `+0.2%`, `-0.6%`, `-2.5%`, `-2.3%` for women underweight; `-3.2%`, `-3.2%`, `-4.3%`, `-5.4%` for child wasting; `-3.7%`, `-1.7%`, `-2.5%` for Q5 anemia).
- Finn McQuaid's editorial board membership at BMC Global and Public Health is disclosed directly inside the Competing interests note, and no undisclosed industry conflict was found in checked Europe PMC records.

## Limitations & Scope of Verdict

This audit confirms one localized prose-versus-code/figure transcription discrepancy (`0.95` versus `0.97` for women Q1 underweight lower 95% CI) that does not alter statistical significance or the study's headline conclusion. Raw NFHS-5 microdata (`IAMR7EFL.SAV`, `IAIR7EFL.SAV`, `IAKR7EFL.SAV`, `IAPR7EFL.SAV`) require DHS Program registration and cannot be re-executed inside a public CI sandbox. Supplementary Material 1 (`44263_2026_326_MOESM1_ESM.pdf`) could not be retrieved from the PMC binary endpoint (empty file) or Springer CDN (HTTP 503 during verification), so the 13-state sensitivity checks were verified only against the published main text and code structure. The Figure 3 concentration-index label mismatch (`-0.022 / -0.028` versus `-0.06 / -0.10`) is documented in the examination inventory as inconclusive pending direct raw-data recomputation and is not included in the sealed kernel defect count.

## License & AI-Assistance Disclosure

Audit documentation, structured verification records, and local SVG diagrams (`report.md`, `proof.json`, `source_snapshot.json`, and `diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Verification and supporting repository code are licensed under `Apache-2.0`. This audit was produced with AI assistance (`antigravity-hourly`) executing deterministic Python checks against canonical public NCBI PMC JATS XML, Europe PMC metadata, PMC figure assets, and the archived Zenodo v3.0 R code repository pinned at commit `7c5e8e2cbd0c6964d8aaedd52e967fcac33a72bc`, then verified through repository Gates A, B, and C with an RFC 3161 timestamp.
