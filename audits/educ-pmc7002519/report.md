# Audit Report: Genetic associations with mathematics tracking and persistence in secondary school

- Work ID: `educ-pmc7002519`
- Track: `education-policy`
- DOI: `10.1038/s41539-020-0060-2`
- PMCID: `PMC7002519`
- Journal: NPJ science of learning

## Target Work & Canonical Source Anchors

- `pmc_pmc7002519` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7002519&retmode=xml` (SHA-256: `47dee0188675a26ee83e8e4469804103e3e951f2a39f3cb436bfaf602e21c472`)

Harden et al. (2020) analyzed genetic and official high school transcript records for `N = 3,635` unrelated European-ancestry participants from the National Longitudinal Study of Adolescent to Adult Health (Add Health) and the Adolescent Health and Academic Achievement (AHAA) study. Using an educational attainment polygenic score (`education-PGS`) derived from Lee et al. (2018), the authors modeled ninth-grade math placement via cumulative link ordered logistic regression, four-year advancing steps in math via Poisson regression, year-by-year math continuation via logistic regression, and school-level socioeconomic status (`school-SES`) interactions. Standard errors and 95% confidence intervals were estimated from 500 school-cluster bootstrap replicates.

The manuscript was received on 2019-06-03, accepted on 2020-01-09 (220-day review turnaround), and published on 2020-02-05 in *NPJ Science of Learning*. Two supplementary PDFs (`41539_2020_60_MOESM1_ESM.pdf` and `41539_2020_60_MOESM2_ESM.pdf`) and the linked code repository (`https://github.com/ben-domingue/transcripts-eaPGS`, commit `e1e5692e6d0f987c84eb0bca1291a025036720fa`) were inspected as external corroborating context alongside the canonical JATS XML anchor `pmc_pmc7002519`.

## Audited Claims & Verbatim Quotes

Eight deterministic checks were anchored to verbatim excerpts extracted from `pmc_pmc7002519` via `tools/desk.py quote`:

1. **School-SES persistence tuple (`chk_01_school_ses_persistence_se_ci_impossibility`)**, Results (`sec[@id='Sec2']`, Par. 12):
   > "with school-SES was similarly positive but not statistically significant ( b = 0.234, SE = 0.0171, 95% CI = [-0.098, 0.572]). But the education-PGS association with persistence was only modestly"
2. **Baseline tracking tuple (`chk_02_pgs_tracking_baseline_regression`)**, Results (`sec[@id='Sec2']`, Par. 10):
   > "were more likely to be tracked into more advanced math courses in 9th grade (Fig. 1a , b = 0.583, SE = 0.035, 95% CI = [0.516, 0.656], Supplementary Table 3 ). However, Add Health participants"
3. **Baseline persistence tuple (`chk_03_pgs_persistence_baseline_regression`)**, Results (`sec[@id='Sec2']`, Par. 12):
   > "advancing steps. Students with higher education-PGS took more advancing steps (Fig. 1b ; b = 0.139, SE = 0.011, 95% CI = [0.117, 0.159]; Supplementary Table 4 ). We then repeated this analysis"
4. **Interaction persistence tuple (`chk_04_pgs_x_school_ses_persistence_interaction`)**, Results (`sec[@id='Sec2']`, Par. 18):
   > "drop out of math if attending high-status schools as compared to low-status schools ( b = -0.304, SE = 0.074, 95% CI = [-0.443, -0.147]; Supplementary Table 4 ). The interaction effect was"
5. **Year-by-year continuation odds ratio (`chk_05_year_by_year_persistence_odds_ratio`)**, Results (`sec[@id='Sec2']`, Par. 15):
   > "controlling for these covariates, a 1-SD increase in the education-PGS was still associated with 1.26 times greater odds of taking a math class in 10th-grade (95% CI = [1.05-1.56]), 1.15 times greater odds in 11th-grade"
6. **Competing interests and funding (`chk_06_funding_and_coi_disclosure`)**, Back matter (`notes`):
   > "repository at https://github.com/ben-domingue/transcripts-eaPGS . Competing interests The authors declare no competing interests."
7. **Editorial chronology (`chk_07_editorial_review_timeline`)**, Front matter (`article-meta`):
   > "University of North Carolina at Chapel Hill, Chapel Hill, NC USA 5 2 2020 2020 5 351792 1 3 6 2019 9 1 2020 05 02 2020 11 02 2020 24 07 2024 © The Author(s) 2020 https://creativecommons.org/licenses/by/4.0/"
8. **Full-text LLM residue scan (`chk_08_llm_prompt_residue_scan`)**, Abstract (`abstract`):
   > "Maximizing the flow of students through the science, technology, engineering, and math (STEM) pipeline is important to promoting"

## Deterministic Forensic Verification

Running `verify_regression_parameter` on `chk_01_school_ses_persistence_se_ci_impossibility` (`beta = 0.234`, `se = 0.0171`, `ci_low = -0.098`, `ci_high = 0.572`, `df_resid = 3361`) returns `REGRESSION_CI_STAT_IMPOSSIBILITY` with anomaly `ci_se_algebraic_mismatch`. Under normal-theory critical value `t_crit = 1.9607` (`df = 3361`), `beta = 0.234` and `SE = 0.0171` yield a Wald statistic `z = 13.684` (`p < 1e-40`) and an expected 95% confidence interval of `[0.2005, 0.2675]`. That implied interval is strictly positive (`expected_crosses_zero = False`), whereas the reported interval `[-0.098, 0.572]` spans zero (`reported_crosses_zero = True`) and is 10.0 times wider (`0.670` vs `0.067`).

All seven remaining kernel checks reproduced cleanly (`REPRODUCED_CLEAN`):
- `chk_02_pgs_tracking_baseline_regression`: `b = 0.583`, `SE = 0.035` implies normal-theory 95% CI `[0.5144, 0.6516]`, matching reported `[0.516, 0.656]` within `0.0044`.
- `chk_03_pgs_persistence_baseline_regression`: `b = 0.139`, `SE = 0.011` implies `[0.1174, 0.1606]`, matching reported `[0.117, 0.159]` within `0.0016`.
- `chk_04_pgs_x_school_ses_persistence_interaction`: `b = -0.304`, `SE = 0.074` implies `[-0.4491, -0.1589]`, matching reported `[-0.443, -0.147]` within `0.0119`.
- `chk_05_year_by_year_persistence_odds_ratio`: `OR = 1.26` with 95% CI `[1.05, 1.56]` has log-scale midpoint `1.280` (`asymmetry_z = 0.1547`), consistent with `exp(0.234) = 1.2636` and `exp([0.045, 0.444]) = [1.046, 1.559]` in Supplementary Table 5.
- `chk_06_funding_and_coi_disclosure`: JATS FundRef records (John Templeton Foundation, Jacobs Foundation, Ford Foundation) and acknowledgements (NICHD, Russell Sage Foundation) contain no commercial or industry sponsors.
- `chk_07_editorial_review_timeline`: the 220-day chronology from submission (2019-06-03) to acceptance (2020-01-09) and publication (2020-02-05) shows no inversions or compression anomalies.
- `chk_08_llm_prompt_residue_scan`: zero conversational prompt or refusal artifacts appear in `pmc_pmc7002519`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Cross-checking Supplementary Table 4 (`41539_2020_60_MOESM1_ESM.pdf`, p. 10, model `baseline plus ses.both`, row `school.hsgrad`, `N = 3,367`) reveals the exact source of the discrepancy. Supplementary Table 4 reports `b = 0.234`, `SE = 0.171`, and `95% CI = [-0.097, 0.572]`. Substituting `SE = 0.171` for the main-text value `0.0171` resolves the algebraic impossibility completely: the normal-theory interval becomes `[-0.1013, 0.5693]`, which agrees with the reported `[-0.098, 0.572]` within `0.0033` (and with Table S4's `[-0.097, 0.572]` within `0.0043`), and `z = 0.234 / 0.171 = 1.368` (`p = 0.171`), which matches the authors' statement that the association was "not statistically significant." The main-text value `0.0171` is a tenfold decimal-point transcription error from `0.171`, alongside a `0.001` lower-bound difference (`-0.098` vs `-0.097`).

Auxiliary cross-checks of Supplementary Tables 3 to 5 and the authors' script `C2_tables_clusterSE.R` identified three secondary transcription or subset-filtering notes outside the kernel-flagged tuple: (a) in Results Par. 10, the text reports attenuation to `b = 0.469` after adding family and school SES, whereas Supplementary Table 3 gives `0.469` for `Plus SES` (family SES only) and `0.461` for `Plus School SES` (both); (b) in Results Par. 15, Grade 11 continuation (`OR = 1.15`, `exp(0.143)`) lists 95% CI `[1.08, 1.28]`, which equals `exp([0.078, 0.249])` from the unadjusted Grade 12 model rather than `exp([0.043, 0.237]) = [1.04, 1.27]` from the GPA-adjusted Grade 11 model in Supplementary Table 5; and (c) Supplementary Table 5 reports `N = 3,676` for Grade 9-to-10 continuation (larger than the `N = 3,635` unrelated analytic sample) because `C2_tables_clusterSE.R` (lines 669-680) omitted the `df$orig` (`in.geno`) unrelated-sample filter that every other table used (`N = 3,367`).

## Falsification Checks & Alternative Explanations

Before classifying `chk_01_school_ses_persistence_se_ci_impossibility` as a confirmed discrepancy, we tested whether school-cluster bootstrap percentile estimation (`C2_tables_clusterSE.R`, lines 522-523: `sd` for SE and empirical `quantile(..., c(0.025, 0.975))` for 95% CI across 500 resamples) could produce both `SE = 0.0171` and `95% CI = [-0.098, 0.572]`. For two other tuples in the paper (`b = 0.704, SE = 0.571, CI = [-0.671, 1.74]` and `b = 0.59, SE = 0.291, CI = [-0.007, 1.11]`), modest deviations from normal-theory bounds are consistent with empirical bootstrap skewness and were therefore not flagged.

In contrast, bootstrap skewness cannot explain `SE = 0.0171` alongside `[-0.098, 0.572]`. By Cantelli's one-sided inequality, for any real-valued random variable with mean `0.234` and standard deviation `sigma = 0.0171`, the lower tail probability at `-0.098` (`a = 0.332`, `19.42 SD`) cannot exceed `sigma^2 / (sigma^2 + a^2) = 0.00265`, and the upper tail probability at `0.572` (`a = 0.338`, `19.77 SD`) cannot exceed `0.00255`. Both bounds are nearly ten times smaller than the `0.025` mass required in each tail of a 95% quantile interval. We also verified whether the coefficient or SE could reflect a different model column in Supplementary Table 4; all other columns have smaller SEs (`0.166`, `0.154`, `0.153`) with positive CIs, confirming `0.171` in column 2 (`baseline plus ses.both`) as the source value.

## Limitations & Scope of Verdict

This audit verified algebraic consistency of published regression tuples, ratio confidence intervals, JATS funding and competing-interest metadata, editorial review chronology, and text residue against canonical source `pmc_pmc7002519`, supplemented by read-only inspection of the Supplementary Information PDF and public GitHub R scripts. Individual-level Add Health and AHAA transcript microdata are restricted-use and were not re-executed. Because the confirmed error in `chk_01_school_ses_persistence_se_ci_impossibility` is a prose decimal-point transcription error (`0.0171` instead of `0.171`), and the authors' own significance interpretation ("not statistically significant") aligns with `0.171` and Supplementary Table 4, the paper's substantive findings regarding genetic tracking and persistence remain intact under the corrected SE.
