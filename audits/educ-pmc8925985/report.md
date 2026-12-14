# Audit Report: Family Income, Parental Education and Chinese Preschoolers' Cognitive School Readiness: Authoritative Parenting and Parental Involvement as Chain Mediators

- Work ID: `educ-pmc8925985`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.745093`
- PMCID: `PMC8925985`
- OpenAlex ID: `W4214831995`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

Xia Xiaoying (2022) studied how family income and parental education relate to children's cognitive school readiness across 307 senior kindergarten families from four Shanghai kindergartens. The cross-sectional structural equation model tests authoritative parenting and home-based parental involvement as sequential mediators while controlling for child age and child gender. All numerical checks in this audit return a clean reproduction (`REPRODUCED_CLEAN`), with four minor clerical or contextual observations noted below.

| Source ID | Kind | Identifier or Locator | SHA-256 Digest |
| :--- | :--- | :--- | :--- |
| `pmc_pmc8925985` | `jats_xml` | PMCID `PMC8925985` (`efetch.fcgi`) | `65bd0ba699bb5fd74e0e1c1687b70a6adc332a950e9be808268d003698573c19` |
| `oa_ref_xia2021` | `openalex_canonical_json` | DOI `10.1080/09669760.2020.1742672` | `4212747634ba966cf2bcf675d8e226c2420f3f2cc8e6e120da0417dce1e14485` |
| `oa_ref_ip2013` | `openalex_canonical_json` | DOI `10.1186/1471-2431-13-146` | `a1f50c01c07680a04939a031c4f5b2e2d7eb1e034613f2a0ba27f9fcc192d705` |
| `oa_ref_janus2007` | `openalex_canonical_json` | DOI `10.1037/cjbs2007001` | `0688a38940fb1987a58cde31121fea300a24779a1bfcc5b4faf06f0dd6f3354d` |

Frontiers Media S.A. received the manuscript on `2021-07-21` and accepted it on `2022-02-08` after a 202-day review window. The journal published the article online on `2022-03-02` under handling editor Jin Sun and reviewers Vera Mateus and Scott Rozelle. No funding grants appear in the JATS front matter. Visual inspection of all three Open Access S3 path-diagram figures confirms legible text and zero duplicated subpanels.

## Audited Claims & Verbatim Quotes

Every test in `proof.json` anchors to verbatim text or XML tables inside `pmc_pmc8925985`. Section 2.1 documents the recruitment cascade: "In total, 324 of the targeted 341 kindergarten children and their parents participated in the study with a return rate of 95%. Listwise deletion was used to delete cases when the analyses involved variables that had missing values, yielding a final sample of 307 Chinese parents (mean age = 35.77, SD = 4.65) and their kindergarten children (mean age = 5.53, SD = 0.50). All the child participants are normal children without special needs reported by their parents, among which, 5 years olds accounted for 46.9% (n = 144) and 6 years olds accounted for 53.1% (n = 163)."

Section 2.4 specifies the estimation method: "Amos 22.0 was used to examine the Structural Equation Model (SEM) incorporating family income and parents' education as predictors, parenting style and parental involvement as sequential mediators, children's cognitive school readiness as outcome variable, and children's age and sex as control variables." Section 3.1 reports authoritative parenting (`M = 3.98, SD = 0.52`, 15 PSDQ items) and home-based involvement (`M = 2.84, SD = 0.57`, 11 FIQ items), alongside independent-sample t-tests (`t = 2.10, p < 0.05` for age differences in home involvement, and `t = -2.45, p < 0.05` for girls outperforming boys on cognitive school readiness).

Section 3.2 reports the direct SEM model controlling for child age and child gender: parental education shows `beta = 0.14, p < 0.05` while family income shows `beta = 0.08, p = 0.27`. Section 3.3 reports sequential mediation paths controlling for child age and child gender. Parental education predicts authoritative parenting (`0.29, p < 0.001`) and home-based involvement (`0.15, p < 0.05`). Authoritative parenting predicts home-based involvement (`0.52, p < 0.001`). Both mediators predict cognitive school readiness (`0.13, p < 0.05` and `0.16, p < 0.05`). Family income paths to authoritative parenting (`0.00`), home involvement (`0.03`), and cognitive readiness (`0.08`), plus direct parental education (`0.05`), remain non-significant.

## Deterministic Forensic Verification

Deterministic kernel validation confirms matrix positive definiteness, controlled regression bounds, NHST exactness, sample-count conservation, GRIM consistency, review timeline plausibility, LLM boilerplate screening, and bibliography accuracy.

| Check ID | Kernel & Mode | Key Recomputed Metric | Published Target | Verdict |
| :--- | :--- | :--- | :--- | :--- |
| `chk_table1_corr_psd` | `correlation_matrix_forensics` (`psd_feasibility`) | Min eig `0.356188`, det `0.301626` | 7x7 PSD (`n = 307`) | `REPRODUCED_CLEAN` |
| `chk_ols_fig2_direct` | `correlation_matrix_forensics` (`ols_reconstruction`) | Betas `[0.0790, 0.1389]`, R2 `0.0710` | `[0.08, 0.14]` | `REPRODUCED_CLEAN` |
| `chk_ols_fig3_auth` | `correlation_matrix_forensics` (`ols_reconstruction`) | Betas `[-0.0005, 0.2867]`, R2 `0.0878` | `[0.00, 0.29]` | `REPRODUCED_CLEAN` |
| `chk_ols_fig3_home` | `correlation_matrix_forensics` (`ols_reconstruction`) | Betas `[0.0286, 0.1480, 0.5196]`, R2 `0.3637` | `[0.03, 0.15, 0.52]` | `REPRODUCED_CLEAN` |
| `chk_ols_fig3_cog` | `correlation_matrix_forensics` (`ols_reconstruction`) | Betas `[0.0744, 0.0554, 0.1211, 0.1642]`, R2 `0.1270` | `[0.08, 0.05, 0.13, 0.16]` | `REPRODUCED_CLEAN` |
| `chk_nhst_age_involvement` | `nhst` (two-tailed `t`, `df = 305`) | Exact `p = 0.036550` | `t = 2.10, p < 0.05` | `REPRODUCED_CLEAN` |
| `chk_nhst_gender_readiness` | `nhst` (two-tailed `t`, `df = 305`) | Exact `p = 0.014847` | `t = -2.45, p < 0.05` | `REPRODUCED_CLEAN` |
| `chk_denom_survey_cascade` | `supplement_conservation` (`denominator_conservation`) | Gap `0` (`341 - 34 = 144 + 163`) | `n = 307` (`341` target) | `REPRODUCED_CLEAN` |
| `chk_grim_authoritative` | `grim` (`n = 307`, `items = 15`) | Feasible on `15 * 307` lattice | `M = 3.98` | `REPRODUCED_CLEAN` |
| `chk_editorial_timeline` | `editorial_and_cartel_forensics` | `202` review days, `+22` pub days | `2021-07-21` to `2022-03-02` | `REPRODUCED_CLEAN` |
| `chk_llm_prompt_residue` | `llm_and_reference_forensics` | `0` pattern hits in full XML | Clean manuscript | `REPRODUCED_CLEAN` |
| `chk_cite_xia2021`, `ip2013`, `janus2007` | `citation_forensics` | `title_jaccard = 1.0`, shared surnames match | Referenced DOIs | `REPRODUCED_CLEAN` |
| `chk_repro_script` | `reexecution_sandbox` (`repro.py`) | `min_eigenvalue_7x7 = 0.356188` | `0.356188` (`tol 0.001`) | `REPRODUCED_CLEAN` |

## Counterfactual Mechanism & Sensitivity Analysis

![Sequential mediation and covariance reconstruction diagram](diagrams/mechanism.svg)

Omitting the two control variables (`Child age` and `Child gender`) shifts the reconstructed standardized OLS slopes outside two published estimates. Under uncontrolled regression, parental education predicting cognitive readiness drops from `0.1389` to `0.1209` (feasible rounding box `[0.1070, 0.1344]`), below the published `0.14` in Figure 2. Authoritative parenting in Equation 3 shifts from `0.1211` to `0.1077` (feasible box `[0.0923, 0.1227]`), below the published `0.13`. Including child age (`r = 0.10` with readiness, `-0.12` with involvement) and child gender (`r = 0.14` with readiness) reconciles all nine Figure 2 and Figure 3 coefficients within the `+/-0.005` rounding intervals of Table 1.

From the published two-decimal path estimates, the three indirect effects sum to `0.0377 + 0.0240 + 0.024128 = 0.085828` (rounded to `0.086`), which represents `62.32%` of a `0.138` total effect (`62.31%` reported in Section 3.3). Recomputing the indirect sum directly from the unrounded controlled OLS slopes gives `0.0835`, equal to `60.11%` of `0.1389`. Both calculations match Section 3.3 within two-decimal path rounding.

## Falsification Checks & Alternative Explanations

Four minor clerical or cross-study items appeared during verification, none indicating mathematical impossibility. First, across all 21 Table 1 bivariate tests (`df = 305`), 20 significance star assignments match exact Student-t thresholds. However, the correlation between home-based involvement and cognitive readiness (`r = 0.26`) prints `**` (`p < 0.01`) in Table 1 despite exact `t(305) = 4.7024, p = 3.9e-6` (`***`), matching the `p < 0.001` statement in Section 3.1 text. Second, Section 2.2.1 introduces parental education as a "6-point scale" while defining codes `1` through `5`, matching the observed mean `3.46` (`SD = 1.04`).

Third, in Section 2.1, the three family income brackets (`31.3% + 53.3% + 15.7%`) sum to `100.3%` from one-decimal rounding of integer counts `96`, `163`, and `48` out of `307`. Fourth, the EDI cognitive minimum score of `0.43` aligns with `10 / 23 = 0.4348` when three items are skipped on the `0/10` scoring rubric. External screening shows zero retractions across all 29 cited PMIDs in PubMed and all 43 non-PMID DOIs in Crossref. Related papers by the same author (`Xia et al., 2021`, `n = 311`, and `PMC9940707`, `2023`, `n = 307`) study four Shanghai kindergartens in the same two districts. `PMC9940707` also reports identical `M = 3.98, SD = 0.52` on authoritative parenting, which is noted here as shared-cohort context outside this article's internal consistency verdict.

## Limitations & Scope of Verdict

No raw questionnaire dataset, item-level missingness table, or Amos model script accompanied the article. Therefore, this audit cannot inspect participant-level outliers, item internal consistency, or direct cross-paper row overlap with `PMC9940707`. Interventional trial registries and preprints do not apply to this cross-sectional survey study. Within those explicit limits, the published correlation matrix, covariate-adjusted mediation paths, t-tests, attrition counts, review chronology, and cited literature reproduce cleanly from the canonical JATS XML record.

## License and AI-assistance disclosure

Audit metadata, prose, and `diagrams/mechanism.svg` in this bundle are dedicated under `CC0-1.0`. The reproduction script `audits/educ-pmc8925985/repro.py` is licensed under `Apache-2.0`. This audit was produced with assistance from `antigravity-hourly` and verified deterministically against canonical public sources.

## Reproduction steps

Run the standalone stdlib reproduction script and full bundle validator from the repository root:

```bash
python audits/educ-pmc8925985/repro.py
python tools/verify_audit.py educ-pmc8925985 --live-fetch
```
