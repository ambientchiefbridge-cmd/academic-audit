# Audit Report: Active learning narrows achievement gaps for underrepresented students in undergraduate science, technology, engineering, and math

- Work ID: `educ-pmc7104254`
- Track: `education-policy`
- DOI: `10.1073/pnas.1916903117`
- PMCID: `PMC7104254`
- Journal: Proceedings of the National Academy of Sciences of the United States of America

## Target Work & Canonical Source Anchors

- `pmc_pmc7104254` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7104254&retmode=xml` (SHA-256: `dd803e7d2e005a044b71eb6d6cfd15d50d7603da00f4ecf479e33bd9cefbfd69`)

Theobald et al. (published March 2020 in Proceedings of the National Academy of Sciences, DOI `10.1073/pnas.1916903117`) conducted an individual-participant-data and section-level Bayesian meta-analysis comparing performance gaps between minoritized groups in STEM (MGS: underrepresented minority or low-income students) and non-MGS students across undergraduate STEM courses taught by the same instructor via traditional lecturing versus active learning. The canonical JATS XML contains four figures and zero inline XML tables, with supplementary regression tables (Tables S1-S19) published in `pnas.1916903117.sapp.pdf` and analysis datasets archived at `https://github.com/ejtheobald/Gaps_Metaanalysis` (commit `68f6fa04c34e3340bf3ab2c7f724a892ff97120f`, dated 2019-12-18). The deposited repository supplies `DataFinal/Exam_Final.csv` (9,238 student records across 15 studies and 51 course-section clusters; SHA-256 `810cebc0044ee5efb1da0c9019954e8785bda93ebb9819c858762b2f56e66d84`) and `DataFinal/PercPass_Final.csv` (348 section-by-group rows representing 44,606 students across 26 study-subject cohorts and 174 paired sections; SHA-256 `b9fd5f75d2f204d113f32bc0f3fd55654a718f6d5baf068bc4fd7b64379eaff4`).

## Audited Claims & Verbatim Quotes

In the Results section (`pmc_pmc7104254`, `.//sec[@id='s1']`), the paper reports standardized examination score gaps between MGS and non-MGS students:

> "formally equivalent examinations was -0.62 SDs in courses based on traditional lecturing (95% CI: -0.69 to -0.55). In courses that included active learning, this gap was -0.42 SDs (95% CI: -0.48 to -0.35)"

For passing rates, the Results section reports:

> "dashed horizontal lines represent no gap in performance. Furthermore, we find that, on average, students from MGS pass at lower rates than students from non-MGS by 7.1% (95% CI: -8.4% to -6.6%) with traditional lecturing. The difference in passing is reduced to only -3.9% (95% CI: -5.2% to -2.5%) with active learning ( Fig. 1 B and SI Appendix , Table S5 )."

In the active-learning intensity moderator analysis, the Results section states:

> "differences in passing rates for students from MGS vs. non-MGS are -9.6% (95% CI: -11.0% to -8.2%) with low-intensity active learning, but only -2.0% (95% CI: -3.3 to 0.63%) with high-intensity active learning ( Fig. 4 B and SI Appendix , Table S8 )."

In Materials and Methods (`pmc_pmc7104254`, `.//sec[@id='s3']`), the authors specify the sample sizes and repository anchor:

> "Data Analysis. The dataset used in the final analyses contained 9,238 student records from 15 independent studies with data from identical or formally equivalent"

> "The final dataset also included records on 44,606 students from 26 independent studies with data on failure rates ( 33 )."

> "Data Availability. All data used in the analyses are available at https://github.com/ejtheobald/Gaps_Metaanalysis ."

## Deterministic Forensic Verification

We executed four independent deterministic verification checks against the canonical JATS XML and SHA-256-verified repository datasets:

1. `chk_reexec_exam_and_pass` (`reexecution_sandbox`): Sandboxed re-execution (`repro.py`) of the exact REML section-random-intercept linear mixed model (`stdExam ~ 1 + Treatment + MGS + Treatment:MGS + (1 | Section)`) on `Exam_Final.csv` (N = 9,238, 15 studies, 51 clusters) yields a passive-lecturing MGS gap of `-0.6202` SDs (SE `0.0360`), an interaction `TreatmentActive:MGS` of `+0.2044` SDs (matching SI Table S17 `0.204418`), an active-learning MGS gap of `-0.4158` SDs (SE `0.0340`), and a `32.96%` gap reduction against the published `33%` target (within tolerance `0.5` percentage points). In parallel, `repro.py` verifies `Pass + DFW = TotStuTypePerSection` across all 348 rows of `PercPass_Final.csv` with zero row-sum errors and 26 distinct study-subject cohorts (`AuthorCourse 15` separates into Biology with 1,644 students and Mathematics with 753 students).
2. `chk_reg_exam_passive` (`regression_consistency`): With `beta = -0.62`, `se = 0.036`, and `df_resid = 9,234`, the implied 95% confidence interval is `[-0.6906, -0.5494]`, matching the published `[-0.69, -0.55]` within `0.001` SDs.
3. `chk_reg_exam_active` (`regression_consistency`): With `beta = -0.42`, `se = 0.034`, and `df_resid = 9,234`, the implied 95% confidence interval is `[-0.4866, -0.3534]`, matching the published `[-0.48, -0.35]` within `0.007` SDs.
4. `chk_supp_pass_conservation` (`supplement_conservation`, `denominator_conservation`): Mutually exclusive treatment totals in `PercPass_Final.csv` (`30,338` passive-lecturing students and `14,268` active-learning students; `35,700` non-MGS and `8,906` MGS students) sum exactly to `44,606` with zero unexplained gap, and Table S15 unpublished counts (`185/187`, `42/47`, `163/179`, `33/47`) match `AuthorCourse 3` exactly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the section-random-intercept mixed model, reproducing the published `33%` reduction in the standardized examination gap requires the ratio `-(beta_3 / beta_1)` to round to `0.33`; the exact REML estimate `0.2044 / 0.6202 = 32.96%` sits well within the `±0.5` percentage-point rounding tolerance. For the active-learning intensity subgroup on examination scores (SI Table S7), dropping `Unknown` (`n = 138`) and `Medium` (`n = 351`) intensity records (`N = 8,749`) yields `High:MGS = +0.2612` and `Low:MGS = +0.1362`, corresponding to `42.1%` and `22.0%` gap reductions that match the reported `42%` and `22%`.

Calibrated pixel inspection of the passing-rate figures reveals two minor prose typography discrepancies where the figures and supplementary tables remain internally consistent. In Figure 1B, the passive-lecturing error bar spans `-8.39%` to `-5.72%` around `-7.06%` (symmetric half-width `1.34%`, matching the active-learning interval `-5.21%` to `-2.54%`), whereas main-text prose prints `-8.4% to -6.6%`. In Figure 4B, the high-intensity error bar spans `-3.31%` to `-0.60%` around `-1.96%`, lying strictly below the zero dashed line, whereas main-text prose prints `-3.3 to 0.63%`, omitting the minus sign on `-0.63%`.

## Falsification Checks & Alternative Explanations

Before concluding that the audited datasets and models reproduce cleanly, we tested three alternative explanations for apparent numerical differences. First, `PercPass_Final.csv` contains 25 unique `AuthorCourse` strings despite the paper reporting 26 studies; cross-tabulation against `Subject` shows `AuthorCourse 15` covers two distinct courses (Biology, 4 clusters, 1,644 students; Mathematics, 2 clusters, 753 students), reconciling the count to 26 studies. Second, three rows in `PercPass_Final.csv` (indices 140, 144, and 147 in `AuthorCourse 12`) record `PercPass` values (`0.8`, `0.881578947`, `0.505154639`) derived from denominators `220`, `228`, and `97` rather than `TotStuTypePerSection` (`221`, `229`, `100`), indicating 1 to 3 students excluded from percentage denominators in the source table while `Pass + DFW = TotStuTypePerSection` holds exactly across all 348 rows. Third, in the `Percent Passing` linear model (Eq. 4), weighted REML point estimates for `TreatmentActive` (`0.0789`) and `TreatmentActive:MGS` (`0.0332`) match SI Table S5 (`0.08` and `0.03`), while the reported `MGS` baseline (`-0.0712`) reflects reference-author parameterization (`AuthorID = 1`) rather than a student-weighted grand mean across all 21 authors (`-0.1155`). All 37 extracted reference DOIs showed zero retractions in initial precheck screening.

## Limitations & Scope of Verdict

This audit verified the JATS XML full text, the four published figure images, SI Appendix Tables S4-S18, and the two deposited CSV datasets (`Exam_Final.csv` and `PercPass_Final.csv`) from the authors' GitHub repository at commit `68f6fa04c34e3340bf3ab2c7f724a892ff97120f`. Because the repository archives processed datasets without the original R `rstanarm` scripts, MCMC posterior draws and author-by-MGS fixed-effect parameterizations for Eq. 4 were approximated using exact REML linear mixed models rather than Hamiltonian Monte Carlo sampling. Under this scope, the primary examination-score results and sample-size conservation reproduce cleanly, while the two passing-rate confidence-interval typos in the main-text prose (`-6.6%` vs. `-5.7%` in Fig. 1B and `0.63%` vs. `-0.63%` in Fig. 4B) are minor typographical errors that do not alter the paper's substantive findings.
