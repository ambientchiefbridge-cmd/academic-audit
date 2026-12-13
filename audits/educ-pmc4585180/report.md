# Audit Report: Gender stereotype endorsement differentially predicts girls' and boys' trait-state discrepancy in math anxiety

- Work ID: `educ-pmc4585180`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2015.01404`
- PMCID: `PMC4585180`
- Journal: Frontiers in Psychology (2015)

## Target Work & Canonical Source Anchors

This audit examines Bieg, Goetz, Wolter, and Hall (2015), *Gender stereotype endorsement differentially predicts girls' and boys' trait-state discrepancy in math anxiety*, published in *Frontiers in Psychology* (`6`:1404; DOI: `10.3389/fpsyg.2015.01404`; PMCID: `PMC4585180`). The authors tested 755 German ninth- and tenth-grade Gymnasium students (55.1% female; 416 girls and 339 boys across 42 classes; mean age 15.7 years, SD = 0.72) who completed trait questionnaires (2-item trait math anxiety, 3-item math self-concept, 1-item gender stereotype endorsement, all on 1–5 Likert scales) followed by a 2–3 week standardized diary assessing momentary state math anxiety after mathematics lessons (6,207 diary entries; mean 8.22 entries per student; 5 students excluded for completing only one entry or duplicate entries per lesson).

- `pmc_pmc4585180` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4585180&retmode=xml` (SHA-256: `dd9e642068d3638ad409b856499743631b1fc939a3031f92583bf495d137a78b`)
- Supplementary file archived in PMC S3 (`Table1.PDF`, Appendix A Table A1): `https://pmc-oa-opendata.s3.amazonaws.com/PMC4585180.1/Table1.PDF`

## Audited Claims & Verbatim Quotes

All kernel checks anchor directly to the canonical PubMed Central JATS XML (`pmc_pmc4585180`):

- Sample size and design (`.//sec[@id='s3']`): `"German students ( N = 755; 55.1 % female) from 42 classes of grades 9 and 10 ( M age = 15.7, SD = 0.72) of the highest"` and `"This protocol resulted in N = 6207 entries in the standardized diary with a mean of M = 8.22 entries per student."`
- Measurement instruments (`.//sec[@id='s3']`): `"trait mathematics anxiety was assessed using two items obtained from a larger five-item scale (based on PALMA; Pekrun et al., 2007 )"` (`Spearman-Brown ρ = 0.73`), `"Self-concept in mathematics was assessed using three items from the Self Description Questionnaire II (SDQ; Marsh, 1990 ; α = 0.88; e.g., Mathematics"`, `"endorsement of the gender stereotype (“Math is a male domain”) was assessed using a single-item measure"`, and `"rated on a five-point Likert scale ranging from 1 = strongly disagree to 5 = strongly agree"`.
- Table 1 gender comparisons (`.//table-wrap[@id='T1']`): `"Anxiety-Trait 1.87 0.90 1.72 0.84 -2.32 * -0.12 Anxiety-State 1.65 0.84 1.64 0.81 -0.32 -0.01 Self-concept 2.86 1.18 3.26 1.15 5.19 *** 0.24 Stereotype Endorsement 1.76 1.14 2.12 1.24 4.39 *** 0.21"`, with footnote `"n = 416 girls, n = 339 boys . * p < 0.05 , *** p < 0.001 ."`.
- Table 2 multilevel interactions (`.//table-wrap[@id='T2']`): `"Trait (γ 100 ) 0.22 *** (0.04) 0.22 *** (0.05) 0.22 *** (0.04) 0.07 (0.05) 0.06 (0.05) 0.07 (0.05)"`, `"Trait × Self-concept (γ 110 ) -0.29 *** (0.04) -0.25 *** (0.04) -0.25 *** (0.04) -0.25 *** (0.04)"`, `"Trait × GSE (γ 120 ) 0.21 *** (0.05) 0.12 * (0.05) -0.09 + (0.04) -0.04 (0.04)"`, and `"Explanatory power 0.649 0.328 0.746 0.583 0.056 0.602"`.
- JATS editorial metadata (`//front`): Received `2015-06-25`, accepted `2015-09-02`, published `2015-09-17` (69-day turnaround), handled by Denes Szucs and reviewed by Orly Rubinsten and Francesca Hill.

## Deterministic Forensic Verification

Fourteen deterministic forensic kernel checks in `proof.json` reproduce cleanly against the canonical JATS XML with zero anomalies:

1. **NHST consistency (`nhst`, 4 checks)**: Using `df = 753` (`N = 755`, 2 groups), the four Table 1 `t`-statistics yield two-tailed `p = 0.02061` (`t = -2.32`, matching `* p < 0.05`), `p = 0.74906` (`t = -0.32`, non-significant), `p = 2.70e-7` (`t = 5.19`, matching `*** p < 0.001`), and `p = 1.30e-5` (`t = 4.39`, matching `*** p < 0.001`).
2. **GRIMMER and SPRITE MILP (`grimmer`, `sprite_milp`, 4 checks)**: For `n = 416` girls and `n = 339` boys on 1–5 Likert scales, Girls Trait Anxiety (`M = 1.87`, `SD = 0.90`, `items = 2`), Boys Self-concept (`M = 3.26`, `SD = 1.15`, `items = 3`), Girls Stereotype Endorsement (`M = 1.76`, `SD = 1.14`, `items = 1`), and Boys Stereotype Endorsement (`M = 2.12`, `SD = 1.24`, `items = 1`) all satisfy GRIM/GRIMMER integer sum-of-squares parity and admit exact HiGHS MILP bounded-scale histograms below their Bhatia-Davis SD ceilings.
3. **Evidential fragility (`evidential_fragility`, `p_curve`)**: Over the three significant verbatim `t`-tests in Table 1 (`-2.32`, `5.19`, `4.39` at `df = 753`), Fisher's `p`-curve rejects flatness in favor of right-skew (`chi2 = 42.542`, `p = 1.40e-7`), shows no left-skew (`p = 0.9831`), and passes the 33%-power adequacy test (`p = 0.9107`).
4. **Psychometrics, sample conservation, and non-cloning (`clinical_psych_algebra`, `supplement_conservation`, `synthetic_data_forensics`)**: Three-item math self-concept `alpha = 0.88` is mathematically valid (implied average inter-item correlation `r = 0.7097`). Subgroup counts `416 + 339 = 755` (`55.099%` female) and diary entries `3,432 + 2,775 = 6,207` (`6,207 / 755 = 8.221`) are conserved across text, Table 1, Table 2, and Appendix Table A1. All eight `(M, SD)` summary cells in Table 1 are distinct.
5. **Editorial timeline and text integrity (`editorial_and_cartel_forensics`, `llm_and_reference_forensics`)**: Submission-to-acceptance turnaround is 69 days (`2015-06-25` to `2015-09-02`), zero references out of 54 cite the handling editor or reviewers, and full-text scanning finds zero LLM boilerplate artifacts.
6. **Manual multilevel and supplement cross-checks**: All six Aguinis et al. (2013) slope-variance `Explanatory power` values in Table 2 match `(tau11_null - tau11_model) / tau11_null` to three decimals (`0.649`, `0.328`, `0.746` from `tau11 = 0.134` for girls; `0.583`, `0.056`, `0.602` from `tau11 = 0.108` for boys). Likewise, all 28 fixed-effect `(b, SE, p-tier)` entries in Table 2 and all 52 fixed-effect entries in supplementary Appendix Table A1 are consistent under two-decimal rounding, and Table 2 gender differences match Table A1 interaction coefficients (`0.21 - (-0.09) = 0.30` in Model 7; `0.12 - (-0.04) = 0.16` in Model 8).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We tested counterfactual sensitivity across both Table 1 and Table 2. In Table 1, `Anxiety-Trait` (`t = -2.32`, `df = 753`) sits comfortably inside the unadjusted two-sample rounding interval `[-2.518, -2.178]` (point estimate `-2.347`) and `Anxiety-State` (`t = -0.32`) sits inside `[-0.333, 0.000]`. For `Self-concept` and `Stereotype Endorsement`, two-decimal rounding of `M` (`±0.005`) and `SD` (`±0.005`) bounds an unadjusted pooled `t`-test to `[4.549, 4.824]` and `[4.017, 4.282]`, compared with reported `5.19` and `4.39`; however, even at the lower bound `t = 4.017` (`p = 6.48e-5`), both remain below `p < 0.001`. In Table 2, `Girls M3 Trait × GSE` (`b = 0.12`, `SE = 0.05`) gives `t = 2.40` (`p = 0.0168`), spanning `[2.09, 2.78]` (`p` in `[0.0055, 0.0371]`) under two-decimal rounding, preserving `p < 0.05`; `Boys M2 Trait × GSE` (`b = -0.09`, `SE = 0.04`) gives `t = -2.25` (`p = 0.0251` unrounded) but spans `[-2.71, -1.89]` (`p` in `[0.0066, 0.0598]`), making the reported marginal `p = 0.05` (`+ p < 0.10`) achievable under standard two-decimal rounding (for instance `b = -0.0854`, `SE = 0.0434`). Finally, the reported `ICC(2)` reliability values (`0.79` for girls, `0.81` for boys) match Spearman-Brown projections from `ICC(1) = 0.32` and `0.34` at `k = 8.25` (`0.795`) and `k = 8.19` (`0.808`).

## Falsification Checks & Alternative Explanations

Before classifying any numerical difference as an anomaly, we tested benign methodological and reporting explanations:

1. **Table 1 `t`-statistics vs. naive unclustered `t`-tests**: Because students (`N = 755`) are nested within `42` school classes and gender varies within classes, a two-level or class-controlled comparison removes between-class variance from residual error and adjusts the gender slope relative to an unclustered pooled-variance `t`-test. This accounts for `Self-concept` (`5.19` vs `[4.549, 4.824]`), `Stereotype Endorsement` (`4.39` vs `[4.017, 4.282]`), and `Anxiety-State` (`-0.32` lying between `-0.165` at `N = 755` and `-0.474` at `N = 6,207`) without altering any significance decision.
2. **Table 1 `Effect size d` formula convention**: All four reported `d` values (`-0.12`, `-0.01`, `0.24`, `0.21`) match `(M_boys - M_girls) / sqrt(SD_boys^2 + SD_girls^2)` (`-0.1218`, `-0.0086`, `0.2428`, `0.2137`), which omits the `/ 2` divisor inside the pooled-SD radical (`d_pooled / sqrt(2)`). Because this reflects a consistent scaling convention applied uniformly across all four rows rather than selective or decision-altering calculation, it is documented as a methodological note rather than a forensic defect.
3. **Level-1 row reporting and Table A1 subscript labels**: Table 2 and Table A1 list `N_Level 1 = 3,432 + 2,775 = 6,207` (the diary entry count) rather than `6,207 + 755 = 6,962` stacked rows including the trait occasion, and Table A1 reuses `γ010`, `γ030`, and `γ110` labels across distinct rows. Cross-checking Table A1 coefficients against Table 2 confirms identical underlying estimates and consistent model specifications.

## Limitations & Scope of Verdict

This audit is restricted to the canonical PubMed Central JATS XML (`PMC4585180`) and the archived supplementary appendix PDF (`Table1.PDF`). Individual-level raw survey and diary microdata, Mplus/HLM estimation scripts, and exact unrounded regression coefficients, standard errors, and covariance matrices were not deposited in public repositories. External DOI resolution for the bibliography was skipped by rate-limiting during automated precheck (`HTTP 429`), so reference-level metadata beyond the 54-entry handling-editor/reviewer overlap check was not independently re-queried. All conclusions therefore apply strictly to the internal arithmetic, distributional feasibility, multilevel parameter consistency, and editorial integrity verifiable from the published text, tables, and supplement.
