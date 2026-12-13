# Audit Report: How peer relationships affect academic achievement among junior high school students: The chain mediating roles of learning motivation and learning engagement

- Work ID: `educ-pmc11100061`
- Track: `education-policy`
- DOI: `10.1186/s40359-024-01780-z`
- PMCID: `PMC11100061`
- Journal: BMC psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc11100061` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11100061&retmode=xml` (SHA-256: `9fcf211a9b17b709ffbc45fb71005c06704373288c1647bb05829f37c904fd7d`)

This cross-sectional survey study (Shao, Kang, Lu, Zhang, and Li, *BMC Psychology*, May 2024) examines 717 junior high school students (Grades 7 and 8, aged 13–14 years, mean age 13.49 years, SD 0.5, response rate 89.6%) sampled from two middle schools in Jiangsu province, eastern China, in January 2024. The authors model how peer relationships (20-item 5-point scale) relate to academic achievement (standardized Chinese, Mathematics, and English final examination scores) directly and via sequential mediation through learning motivation (30-item 4-point scale) and learning engagement (17-item 7-point Utrecht Work Engagement Scale-Student adaptation) using Structural Equation Modeling (SEM) in AMOS 24.0 and SPSS 24.0 with 5,000 bootstrap resamples. JATS editorial metadata records receipt on 2023-04-25, acceptance on 2024-05-09, and online publication on 2024-05-16 (380-day turnaround).

## Audited Claims & Verbatim Quotes

All core statistical tables and model claims were extracted directly from the SHA-256-pinned JATS XML (`pmc_pmc11100061`).

Sample size and analysis software (`.//abstract` and `.//sec[@id='Sec5']`):
> "(mean age = 13.49 years, SD = 0.5). The data analysis in this study was performed using the structural equation model (SEM) in AMOS 24.0 and SPSS 24.0. Results The results showed that peer relationships were directly and significantly"
> "consent or failed to complete the questionnaire were excluded from the analysis. Totally, 717 valid questionnaires were collected, with a response rate of 89.6%. Secondly, the students’ academic achievement"

Table 3 latent variable correlation matrix and AVE square roots (`.//table-wrap[@id='Tab3']`):
> "motivation Learning engagement Academic achievement Peer relationship 0.912 Learning motivation 0.534 0.847 Learning engagement 0.303 0.322 0.823 Academic achievement 0.340 0.346 0.329 0.862 Note"

Table 4 SEM goodness-of-fit indices (`.//table-wrap[@id='Tab4']`):
> "structural model Fit index Suggested values Value of this study CMIN/DF(χ2/df) >1 & <3 χ2 = 2663.1543, df = 2331, χ2/df = 1.142 Root mean square error of approximation (RMSEA) < 0.08 0.014 Goodness"

Table 5 structural path coefficients and t-statistics (`.//table-wrap[@id='Tab5']`):
> "relationship Hypothesis Path Unstand estimates t Sig. Stand estimates Hypothesis test H1 PR→AA 1.313 3.712 *** 0.178 Supported H2 PR→LM 0.318 12.232 *** 0.534 Supported H3 LM→AA 2.239 3.512 *** 0.181"
> "PR→LE 0.134 3.545 *** 0.183 Supported H6 LM→ LE 0.274 4.033 *** 0.224 Supported H7 LE→AA 2.192 4.875 *** 0.217 Supported Note : PR = Peer Relationship, AA = academic achievement, LM = Learning"

Secondary non-kernel typographical and reporting discrepancies also observed verbatim in the JATS XML:

Table 1 demographic header (`.//table-wrap[@id='Tab1']`):
> "characteristics of the students Demographic Sample( n = 250) Frequency Percentage Gender Male 359 50.1% Female 358 49.9% Grade Grade Seven 385 53.7% Grade Eight 332 46.3% Resident Town 476"

Table 2 second-order construct loadings, CR, and AVE (`.//table-wrap[@id='Tab2']`):
> "Learning motivation(LM) 0.775-0.894 0.961 0.835 0.718 Learning engagement(LE) 0.862-0.915 0.946 0.862 0.678 Academic achievement(AA) 0.762-0.922 0.839 0.896 0.743 SC = standardized coefficients;"

Discussion comparison of standardized paths (`.//sec[@id='Sec20']`):
> "achievement. Furthermore, the study revealed that junior high school students’ learning motivation contributed less to their level of learning engagement (β = 0.244, P < 0.001) than their peer relationships (β = 0.183, P < 0.001). This suggests"

Reference list entry 60 (`.//ref-list`):
> "Rev Psychol 2012 63 539 69 10.1146/annurev-psych-120710-100452 21838546 60. Zhou H Long LR Statistical remedies for common method biases Adv Psychol Sci 2004 12 942 50 10.1037/0021-9010.88.5.879 61. Hair JF, BlackWC, Babin BJ,"

## Deterministic Forensic Verification

Ten deterministic kernel checks in `proof.json` evaluate the core quantitative claims and metadata of `educ-pmc11100061`, and every kernel check passes cleanly:

1. **SEM fit consistency (`clinical_psych_algebra`, `sem_cfa_fit_consistency`)**: Using reported `chi2 = 2663.1543`, `df = 2331`, and `N = 717`, closed-form computation gives `chi2 / df = 1.14249` (reported `1.142`) and `RMSEA = sqrt((2663.1543 - 2331) / (2331 * 716)) = 0.01411` (or `0.01410` under legacy `N` denominator), matching the reported `0.014` within `0.00011`.
2. **Latent correlation matrix feasibility (`correlation_matrix_forensics`, `psd_feasibility`)**: The 4x4 latent variable correlation matrix in Table 3 (`PR`, `LM`, `LE`, `AA`) has minimum eigenvalue `0.465485 > 0` and zero infeasible 3x3 submatrices.
3. **Closed-form OLS reconstruction of Table 5 (`correlation_matrix_forensics`, `ols_reconstruction`)**: Solving `R_XX^-1 r_Xy` from the Table 3 correlation matrix at `N = 717` yields standardized regression weights `[0.177411, 0.181447, 0.216818]` for `AA ~ PR + LM + LE` (Table 5 reports `[0.178, 0.181, 0.217]`) and `[0.183330, 0.224102]` for `LE ~ PR + LM` (Table 5 reports `[0.183, 0.224]`), matching within `0.0006` across all five paths and within `0.0004` of Figure 2's path labels.
4. **NHST exact p-value verification (`nhst`)**: All six Table 5 path t-statistics (`t = 3.712, 12.232, 3.512, 3.545, 4.033, 4.875` at `df = 713`) yield exact two-sided p-values from `1.34e-6` to `0.000473`, all strictly below `0.001` (`***`).
5. **Evidential fragility p-curve (`evidential_fragility`, `p_curve`)**: Across all six Table 5 focal tests, median exact p is `0.000141`, six of six are below `0.001`, Fisher right-skew `chi2 = 119.4575` (`p < 1e-12`), and left-skew / inadequate-power tests show zero fragility (`p_left_skew = 1.0`, `p_inadequate_33 = 0.99999989`).
6. **Editorial timeline and LLM boilerplate checks (`editorial_and_cartel_forensics`, `llm_and_reference_forensics`)**: The 380-day review span (`2023-04-25` to `2024-05-09`) contains no chronological inversions or rapid acceptance anomalies, and the full XML text contains zero conversational LLM assistant boilerplate.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the entire 3-decimal rounding box `[r - 0.0005, r + 0.0005]` of Table 3, feasible standardized slopes span `[0.1759, 0.1789]` (`PR -> AA`), `[0.1799, 0.1830]` (`LM -> AA`), `[0.2158, 0.2178]` (`LE -> AA`), `[0.1822, 0.1845]` (`PR -> LE`), and `[0.2230, 0.2252]` (`LM -> LE`). All five Table 5 standardized estimates fall inside these exact intervals, whereas the Discussion sentence in section `Sec20` (`beta = 0.244`) lies `0.0188` outside the feasible interval `[0.2230, 0.2252]` and reverses the directional comparison (`0.244 > 0.183`, yet written as "less ... than").

Table 6 indirect effect arithmetic also reproduces within `0.001` rounding of AMOS point estimates: `DistalIE = 0.318 * 0.274 * 2.192 = 0.19099` (reported `0.191`), `LMIE = 0.318 * 2.239 = 0.71200` (reported `0.713`), `LEIE = 0.134 * 2.192 = 0.29373` (reported `0.293`), summing to `1.1967` (reported `TIE = 1.198`), plus `DE = 1.313` giving `2.511` (reported `TE = 2.510`). Every `t` column value in Table 6 equals `Point estimate / SE` within `0.003`.

By contrast, two secondary tables contain internal transcription inconsistencies that do not alter the structural path model. In Table 1, the column header prints `Sample(n = 250)` and repeats `Fathers’ educational level` for mothers' education, while every row frequency block sums to `717` (`359 + 358`, `385 + 332`, `476 + 241`, `350 + 264 + 64 + 39`, `372 + 242 + 66 + 37`) and every percentage equals `count / 717 * 100`. In Table 2, second-order `Learning engagement (LE)` reports three-dimension standardized factor loadings `SC = 0.862–0.915` alongside `CR = 0.862` and `AVE = 0.678`; mathematically, three loadings in `[0.862, 0.915]` constrain `AVE` to `[0.7430, 0.8372]` and `CR` to `[0.8966, 0.9391]`, while `sqrt(0.678) = 0.823` in Table 3 implies mean loading near `0.823` (`CR = 0.863`). Similarly, two-dimension `Learning motivation (LM)` with `SC = 0.775–0.894` yields `(0.775^2 + 0.894^2) / 2 = 0.700` and `CR = 0.823` rather than reported `AVE = 0.718` and `CR = 0.835`.

## Falsification Checks & Alternative Explanations

Before classifying any discrepancy, benign statistical and XML-parsing explanations were explicitly tested:

1. **Table 6 bootstrap confidence intervals and `P < 0.01`**: In Results section `Sec13` (`Par46`), `LMIE` (`0.713, t = 2.493`) and `LEIE` (`0.293, t = 2.307`) are reported with `P < 0.01`, whereas normal-theory `t`-tests on `t = est / SE` yield `p = 0.0129` and `p = 0.0213`. Because Table 6 uses 5,000-resample bias-corrected bootstrapping in AMOS for products of coefficients, and the percentile CIs (`[0.191, 1.321]` and `[0.076, 0.584]`) are visibly right-skewed (`(0.293 - 0.076) / 0.127 = 1.71` vs `(0.584 - 0.293) / 0.127 = 2.29`), a bias-corrected bootstrap two-tailed p-value can legitimately fall below `0.01`. This is therefore treated as expected bootstrap skewness rather than a `nhst` decision error.
2. **Table 6 CI symmetry**: `regression_consistency` assumes symmetric Wald intervals (`beta +/- t * SE`), which does not apply to Table 6's bias-corrected and percentile bootstrap CIs.
3. **Reference 60 (`CR60`) and Reference 74 (`CR74`)**: Crossref checks of all 53 DOIs in the XML found that `CR60` (Zhou & Long, 2004, *Adv Psychol Sci* 12:942–950) carries the DOI of Podsakoff et al. (2003, `10.1037/0021-9010.88.5.879`), likely from automated XML reference-linking on shared title words ("common method biases", Jaccard `0.3636 >= 0.10`), and `CR74` appends an extra `83` (`10.1037/edu000046883` vs `10.1037/edu0000468`). Neither indicates a fabricated reference.
4. **Table 1 and Discussion `Sec20` typos**: Table 1 counts and percentages are internally consistent at `N = 717`, confirming `n = 250` is an unupdated column header; Discussion `Sec20` (`0.244` and "less ... than") is contradicted by Table 5, Figure 2, Results (`0.224 > 0.183`), and the immediately following sentence in `Sec20`.

## Limitations & Scope of Verdict

This audit relies on the canonical PMC JATS XML (`PMC11100061`) and PMC S3 figures (`Fig1`, `Fig2`), plus Crossref metadata queries for the 53 reference DOIs (OpenAlex API returned HTTP 429 rate-limit errors during precheck and batch queries). No raw survey microdata, SPSS/AMOS `.sav`/`.amw` files, or item-level covariance matrices were deposited or available, so item-level CFA factor loadings and first-order measurement model degrees of freedom (`df = 2331`) could not be re-estimated from individual responses. Within those bounds, all deterministic structural equation, correlation matrix, NHST, and timeline checks reproduce cleanly, while the Table 1 header typo, Table 2 `LE` and `LM` second-order AVE/CR discrepancy, Results `Par46` path-label omission, Discussion `Sec20` `0.244` typo, and `CR60`/`CR74` reference-linking errors remain documented editorial anomalies.
