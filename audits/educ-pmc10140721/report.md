# Audit Report: "Extending the Technology Acceptance Model (TAM) to Predict University Students' Intentions to Use Metaverse-Based Learning Platforms"

- Work ID: `educ-pmc10140721`
- Track: `education-policy`
- DOI: `10.1007/s10639-023-11816-3`
- PMCID: `PMC10140721`
- Journal: Education and information technologies

## Target Work & Canonical Source Anchors

This audit examines Al-Adwan et al. (2023), *"Extending the Technology Acceptance Model (TAM) to Predict University Students' Intentions to Use Metaverse-Based Learning Platforms"*, published in *Education and Information Technologies* (received 23 January 2023, accepted 13 April 2023, published online 28 April 2023; 80-day review turnaround). The study surveys higher education students across five Jordanian universities (three public, two private) between 11 June 2022 and 22 September 2022 using a 26-item, five-point Likert questionnaire covering seven latent constructs: personal innovativeness in IT (PIIT), self-efficacy (SE), perceived ease of use (PEU), perceived usefulness (PU), perceived enjoyment (PE), perceived cyber risk (PCR), and behavioral intention to use metaverse platforms (BI). Structural equations were estimated in SmartPLS 4.

The audit relies exclusively on the canonical PubMed Central JATS XML full text and its cross-referenced bibliographic metadata:

- `pmc_pmc10140721` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10140721&retmode=xml` (SHA-256: `1e78e2d1e5670a6429c62f9892c0716945f678764491cfac80e9e1a15eb38885`)
- Published erratum (`10.1007/s10639-023-11913-3`, 2 June 2023): documented inside the JATS XML `<notes>` as correcting only a coauthor surname spelling (`Albelbis` to `Albelbisi`).

## Audited Claims & Verbatim Quotes

Two primary quantitative discrepancies and three verified clean control domains were anchored verbatim in the canonical XML.

First, the Methodology section and Table 1 caption report an analyzed sample size of `N = 574`:

> "As a result, 574 valid responses out of 967 participants were obtained from three public universities and two private universities in Jordan (see Table 1)." (`.//sec[@id='Sec10']`)

> "Table 1 Participants’ profile (N = 574) Demographic Frequency % Gender Male 376 67% Female 188 33% Age (Years) < 20 145 26% 20-30 298 53% > 30 121 21% Education level Under graduate 471 84% Post graduate 93 16% University classification Public 366 65% Private 198 35% Specialty Business and economics 169 30% Information technology 87 15% Engineering 54 10% Education 34 6% Tourism 62 11% Medical Sciences 51 9% Arts and Sciences 34 6% Law others 59 10% Other 14 2%" (`.//table-wrap[@id='Tab1']`)

Second, Table 5 reports structural hypothesis testing in SmartPLS 4, including path H8 (`PCR -> BI`) alongside the remaining 12 direct paths (e.g., H2 `PIIT -> PU`):

> "H2 PIIT -> PU 0.295 0.277 0.119 2.470 [0.015, 0.491] 0.014 Yes" (`.//table-wrap[@id='Tab5']`)

> "H8 PCR -> BI -0.158 -0.171 0.080 2.032 [-0.367, -0.047] 0.030 Yes" (`.//table-wrap[@id='Tab5']`)

Third, Table 4 presents the 7x7 Fornell-Larcker latent-construct correlation matrix below the main diagonal (`BI, PCR, PE, PEU, PIIT, PU, SE`), and Table 3 reports item loadings, Cronbach's alpha, `rho_A`, composite reliability (CR), and average variance extracted (AVE):

> "Perceived enjoyment (PE) “PE1” 0.852 0.878 0.0879 0.916 0.732" (`.//table-wrap[@id='Tab3']`)

> "PU 0.741 -0.658 0.688 0.529 0.703 0.900 0.674 SE 0.602 -0.517 0.608 0.488 0.617 0.600 0.884 Fornell-Larcker criterion (below the main diagonal) and Heterotrait-Monotrait Ratio (HTMT) (above the main diagonal)." (`.//table-wrap[@id='Tab4']`)

In addition, the Results prose preceding Table 8 contains a textual contradiction regarding H8:

> "suggesting that PCR does not generate a negative direct effect on BI (see Table 5 ), but that it also adversely influences BI by decreasing PU." (`.//sec[@id='Sec14']`)

## Deterministic Forensic Verification

All five deterministic checks in `proof.json` were executed against the canonical JATS XML:

1. **Sample-size denominator conservation (`chk_table1_sample_conservation`, `supplement_conservation`, mode `denominator_conservation`)**: Comparing `main_text_n = 574` against the mutually exclusive Gender counts `[376, 188]` yields `supplement_sum = 564`, an unexplained shortfall of `10` respondents (`discrepancy_raw = -10`, `min_unexplained_gap = 10`). Across all five demographic partitions in Table 1, every total equals `564` identically (`Gender`: `376 + 188 = 564`; `Age`: `145 + 298 + 121 = 564`; `Education`: `471 + 93 = 564`; `University`: `366 + 198 = 564`; `Specialty`: `169 + 87 + 54 + 34 + 62 + 51 + 34 + 59 + 14 = 564`), and every percentage reported in Table 1 uses `564` as its denominator (`376/564 = 66.67% -> 67%`, `188/564 = 33.33% -> 33%`, `471/564 = 83.51% -> 84%`). Verdict: confirmed denominator conservation anomaly.

2. **Direct path H8 test statistic vs. p-value (`chk_table5_h8_nhst`, `nhst`)**: For `test_type = "z"`, `stat = 2.032`, `tails = 2`, the exact normal p-value is `0.042154`, yielding an absolute drift of `0.012154` relative to the reported `p = 0.030` (`p_consistent = false`, `decision_flip = false`). Using a two-tailed Student `t(573)` distribution gives `p = 0.042614` (`delta = 0.012614`). Furthermore, the ratio `|beta| / STDEV = 0.158 / 0.080 = 1.975` has a maximum 3-decimal rounding bound of `0.1585 / 0.0795 = 1.9937`, which cannot round to the reported `T = 2.032`. Verdict: minor NHST drift.

3. **Control NHST check on Table 5 H2 (`chk_table5_h2_nhst_clean`, `nhst`)**: For `PIIT -> PU` (`stat = 2.470`, `reported_p = 0.014`, `tails = 2`), the recomputed normal p-value is `0.013511`, which rounds to `0.014`. Reproducing the remaining 12 direct paths in Table 5 and all 13 indirect paths in Table 8 confirms that 25 of 26 paths match two-tailed normal inference within `<= 0.0005`. Verdict: reproduced clean.

4. **Correlation matrix positive semi-definiteness (`chk_table4_corr_psd_clean`, `correlation_matrix_forensics`, mode `psd_feasibility`)**: The 7x7 Fornell-Larcker correlation matrix in Table 4 (`decimals = 3`) has eigenvalues `[0.24811, 0.27358, 0.30742, 0.39745, 0.48379, 0.61425, 4.67539]`, a minimum eigenvalue of `0.248114 > 0`, and zero `L_inf` perturbation needed for PSD feasibility. Verdict: reproduced clean.

5. **Psychometric reliability bounds (`chk_table3_alpha_clean`, `clinical_psych_algebra`, mode `cronbach_alpha_bounds`)**: Perceived enjoyment (`k = 4`, `alpha = 0.878`) and all six other constructs (`alpha` in `[0.859, 0.921]`) satisfy Cronbach's alpha bounds, and every reported `AVE` (`0.732-0.839`) and `CR` (`0.914-0.944`) matches the Table 3 item loadings within `<= 0.001`. Verdict: reproduced clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under Table 1's reported percentages, changing the denominator from `564` to `574` alters multiple integer-rounded percentages (e.g., `376/574 = 65.5% -> 66%` instead of `67%`; `471/574 = 82.1% -> 82%` instead of `84%`), confirming that all Table 1 calculations used `N = 564` while the caption and text report `N = 574`. A `10`-respondent difference could arise if 10 questionnaires failed demographic completion or if `574` vs. `564` reflects a digit-transcription discrepancy in the profile table.

For Table 5 H8 (`PCR -> BI`), holding `T = 2.032` fixed requires `p = 0.042` (not `0.030`); conversely, obtaining `p = 0.030` under two-tailed normal inference requires `T = 2.170`. Under `|beta| / STDEV = 1.975`, the implied two-tailed p-value is `0.0483`, which remains below `0.05` but approaches the decision boundary.

To test whether Table 2 (VIFs), Table 4 (correlations), Table 5 (betas), Table 6 (`R^2`), and Table 7 (`f^2`) are mutually consistent, we reconstructed the structural equations from Table 4. Unattenuated OLS on Table 4 reproduces Table 2 inner VIFs (`PIIT -> BI`: `2.8674` vs. `2.868`; `PU -> BI`: `2.6344` vs. `2.635`), whereas disattenuating Table 4 correlations by `rho_A` (Consistent PLS-SEM / PLSc, correcting `PE rho_A = 0.0879` to `0.879`) reproduces Table 5 path coefficients (`PIIT -> SE`: `0.6932` vs. `0.694`; `PEU -> PE`: `0.6045` vs. `0.604`), Table 6 `R^2` values (`BI`: `0.7516` vs. `0.753`; `PU`: `0.6693` vs. `0.671`), and Table 7 `f^2` effect sizes (`PIIT -> SE`: `0.9251` vs. `0.928`). Using the literal `PE rho_A = 0.0879` in PLSc would yield an impossible disattenuated correlation of `1.912`, proving `0.0879` is an isolated decimal-shift typographical error for `0.879`.

## Falsification Checks & Alternative Explanations

Several benign explanations were tested and ruled in or out:

1. **Missing demographic data or published correction**: Full-text XML searches for `564`, `missing`, `incomplete`, `excluded`, and `dropped` returned zero hits. The June 2023 correction (`10.1007/s10639-023-11913-3`) addressed only a coauthor surname spelling. No explanation for the `574` vs. `564` discrepancy appears in the source record.
2. **One-tailed testing, `t` degrees of freedom, or multiplicity adjustment for H8**: One-tailed normal inference for `T = 2.032` gives `p = 0.0211`, two-tailed normal gives `p = 0.0422`, and two-tailed `t(573)` gives `p = 0.0426` (smaller `df` yields even larger p-values). Multiple-testing adjustments increase p-values and cannot lower `0.0422` to `0.030`. Moreover, 25 of 26 paths across Tables 5 and 8 match two-tailed normal inference within `<= 0.0005`.
3. **Asymmetric confidence intervals in Table 5**: Several rows (including H2 `[0.015, 0.491]`, H7 `[-0.584, -0.155]`, and H8 `[-0.367, -0.047]`) have CIs not centered on `beta`, shifting in the same direction as the bootstrap `Mean` (`0.277`, `-0.333`, `-0.171`). Because SmartPLS 4 supports bias-corrected and accelerated (BCa) bootstrap CIs, CI asymmetry is expected under skewed bootstrap distributions and was not flagged as a defect.
4. **PLS vs. PLSc discrepancy between Table 2 and Tables 5-7**: SmartPLS 4 reports inner VIFs from unattenuated construct scores even when structural paths are disattenuated under PLSc. Because disattenuating by `rho_A` reconciles Tables 4, 5, 6, and 7 to within `~0.002`, this pattern reflects standard PLSc software behavior rather than numerical inconsistency.

## Limitations & Scope of Verdict

No raw participant-level microdata, SmartPLS project files, or supplementary spreadsheets were publicly deposited (`Data Availability` states data are available upon reasonable request). Consequently, this audit cannot inspect raw item means, standard deviations, HTMT item-pair correlations, or bootstrap draws, and cannot determine whether the SEM estimation itself used `N = 574` or `N = 564` cases. All findings are strictly confined to arithmetic, algebraic, and textual verification of the published JATS XML record: the Table 1 `574` vs. `564` sample-size gap (`10` unaccounted participants), the minor p-value and `T`-ratio drift on Table 5 H8 (`p = 0.030` vs. `0.0422`, without altering significance at `alpha = 0.05`), the localized prose contradiction regarding H8 above Table 8, and the isolated decimal typo in Table 3 (`PE rho_A = 0.0879`).
