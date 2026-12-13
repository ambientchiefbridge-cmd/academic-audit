# Audit Report: Teachers' Growth Mindset and Work Engagement in the Chinese Educational Context: Well-Being and Perseverance of Effort as Mediators

- Work ID: `educ-pmc6482247`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2019.00839`
- PMCID: `PMC6482247`
- Journal: *Frontiers in Psychology* (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6482247` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6482247&retmode=xml` (SHA-256: `e095dbda20662c39c09f2f3d78eb35964cf994630103cf4c58944aa58198978a`)

Zeng, Chen, Cheung, and Peng (2019) examined cross-sectional survey responses from 472 secondary school teachers recruited across 10 urban schools in Chengdu, Sichuan, China, using four instruments: the 4-item Growth Mindset Inventory (1 to 5 scale), the 15-item PERMA Profiler across five well-being dimensions (0 to 10 scale), the 4-item Grit-S Perseverance of Effort subscale (1 to 5 scale), and the 17-item Chinese Utrecht Work Engagement Scale across three dimensions (0 to 6 scale). Editorial metadata in the canonical JATS XML records receipt on 2018-12-11, acceptance on 2019-03-29 (108-day review turnaround), and publication on 2019-04-18 under handling editor Weijun Wang. Analytic tables and structural equation modeling (SEM) report `N = 471`.

## Audited Claims & Verbatim Quotes

Eleven deterministic checks anchor directly to verbatim excerpts in the canonical PubMed Central XML:

1. Participant counts and percentages (`.//sec[@id='s7']`): *"survey. In this sample, their ages ranged from 18 to 60 ( Mage = 39.61, SD = 8.62); there were 331 (70.3 %) females and 140 (29.7%) males. There were 423 (89.6%) teachers from middle schools and 49 (10.4 %) of them were from high school."*
2. Reliability of the 17-item Utrecht Work Engagement Scale (`.//sec[@id='s7']`): *"Likert-type scale from 0 = (never) to 6 = (always). The Cronbach's alpha of this scale was 0.96 in this study (0.87 for vigor subscale, 0.89 for dedication subscale, 0.91 for absorption"*
3. Descriptive statistics and Pearson correlations (`.//table-wrap[@id='T1']` and `.//sec[@id='s8']`): *"analysis and correlations between all variables. Measures 1 2 3 4 1. Growth Mindset 2. Well-being 0.59 ** 3. Perseverance of Effort 0.63 ** 0.45 ** 4. Work Engagement 0.70 ** 0.69 ** 0.58 ** Range 1-5 0-10 1-5 1-6 M 3.29 6.07 3.61 3.76 SD 0.75 1.82 0.78 1.03 N = 471 , ** p < 0.01 ."*
4. Structural equation model fit (`.//sec[@id='s8']`): *"In this study, the resulting fit indices for this model were: χ2 = 414.689 ( df = 99, p < 0.001), CFI = 0.95, TLI = 0.94, RMSEA = 0.08, SRMR = 0.056, BIC = 643.28, indicating"*
5. Standardized indirect effects from 10,000 bootstrap samples (`.//table-wrap[@id='T2']`): *"Parameter estimate SE Lower Upper WORK ENGAGEMENT Total 0.36 0.04 0.29 0.44 *** Well-being 0.26 0.03 0.20 0.32 *** Perseverance of Effort 0.10 0.03 0.05 0.16 *** N = 471. BC CI, bias- corrected"*

## Deterministic Forensic Verification

All eleven kernel checks pass with zero arithmetic, distributional, or threshold-flipping anomalies:

- SEM fit and degrees of freedom (`clinical_psych_algebra`, `sem_cfa_fit_consistency`, and `nhst`): With 16 observed indicators (4 Growth Mindset items, 5 PERMA dimensions, 4 Perseverance items, 3 UWES dimensions), the sample covariance matrix has `16 * 17 / 2 = 136` unique moments. Fixing one loading per latent construct leaves 12 free loadings, 16 indicator error variances, 4 latent/disturbance variances, and 5 structural paths (`37` free parameters; zero mediator disturbance covariance per footnote 1), yielding exact `df = 136 - 37 = 99`. Closed-form `RMSEA = sqrt((414.689 - 99) / (99 * 470)) = 0.08237` (or `0.08228` with denominator `N = 471`), which rounds to the reported `0.08` (absolute deviation `0.00228`). Exact `chi2(99) = 414.689` yields `p < 1e-39`, consistent with `p < 0.001`.
- Correlation matrix and Pearson NHST (`correlation_matrix_forensics`, `nhst`): The 4x4 Table 1 correlation matrix has strictly positive eigenvalues (`0.2685`, `0.3332`, `0.5717`, `2.8267`), passing positive-semidefinite feasibility with zero required adjustment. Closed-form OLS from Table 1 yields `R^2 = 0.6265` and standardized slopes `[0.3497, 0.4035, 0.1781]`, matching the direction and magnitude of Figure 2 latent paths (`0.39`, `0.39`, `0.14`) after accounting for measurement disattenuation. All six bivariate correlations (`r = 0.45` to `0.70`, `df = 469`) yield `p < 1e-20`, consistent with `p < 0.01`.
- Bootstrap mediation intervals (`regression_consistency`): All three Table 2 rows pass point-containment and SE-to-CI consistency (`0.36`, `SE = 0.04`, expected normal `95% CI [0.2814, 0.4386]` vs reported `[0.29, 0.44]`; `0.26`, `SE = 0.03`, expected `[0.2010, 0.3190]` vs `[0.20, 0.32]`; `0.10`, `SE = 0.03`, expected `[0.0410, 0.1590]` vs `[0.05, 0.16]`). The unstandardized SEM paths reported in text (`b = 1.61, SE = 0.11`; `b = 0.74, SE = 0.05`; `b = 0.21, SE = 0.02`; `b = 0.18, SE = 0.07`) correspond to Wald `z = 14.64`, `14.80`, `10.50`, and `2.57` (`p = 0.0101 < 0.05`), matching every reported threshold.
- Demographics, bounded scale feasibility, and reliability (`contingency`, `sprite_milp`, `clinical_psych_algebra`): Gender counts (`331 + 140 = 471`, `70.28%` and `29.72%`) match `70.3%` and `29.7%`, and school-level counts (`423 + 49 = 472`, `89.62%` and `10.38%`) match `89.6%` and `10.4%`. Work Engagement (`M = 3.76`, `SD = 1.03`, `N = 471`, 17 items) satisfies exact Bhatia-Davis and MILP bounds on `[0, 6]` and `[1, 6]`, as do the remaining three Table 1 variables and age (`M = 39.61`, `SD = 8.62`, `[18, 60]`). Reported UWES `alpha = 0.96` matches McDonald's omega (`0.9631`) implied by Figure 2 loadings (`0.91`, `0.95`, `0.98`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In the parallel mediation path model, Table 2 standardized indirect effects equal the products of Figure 2 latent standardized paths within two-decimal rounding: `0.67 * 0.39 = 0.2613` (reported `0.26` via Well-Being) and `0.75 * 0.14 = 0.1050` (reported `0.10` via Perseverance of Effort), summing exactly to `0.26 + 0.10 = 0.36` (Table 2 `Total`). For `chi2(99) = 414.689`, `RMSEA` varies only between `0.08228` (`N = 471`) and `0.08237` (`df`-adjusted `N - 1 = 470`), so two-decimal rounding to `0.08` holds across both software conventions.

Three minor editorial discrepancies appear in prose and table annotations without altering any statistical inference or test decision:
1. In Section 8 prose, the authors wrote that *"the direct effect of growth mindset on work engagement was also statistically significant (0.36; p < 0.001; 95% CI:0.29 to 0.44)"* and truncated the perseverance indirect p-value as `p < 0.00`. In Table 2, `0.36 (SE = 0.04, 95% BC CI [0.29, 0.44])` is the total standardized indirect effect (`0.26 + 0.10 = 0.36`), while Figure 2 depicts the direct path as `0.39***`.
2. Methods states `472` recruited teachers (`423 + 49`), whereas gender counts sum to `471` (`331 + 140`, matching `N = 471` in Tables 1 and 2) and reports a per-school average of `42` across 10 schools (`42 * 10 = 420` vs `472`, consistent with a typo for `47.2` or a median summary).
3. Methods specifies UWES scoring on `0–6`, whereas Table 1 lists `Range` as `1–6` (consistent with either an observed integer/sample range or a scale-label typo; `M = 3.76`, `SD = 1.03` is feasible under both).

## Falsification Checks & Alternative Explanations

Before classifying any numerical difference as a confirmed defect, benign explanations were tested:
- Gender sum (`471`) vs recruited count (`472`): Tables 1 and 2 consistently report `N = 471`, indicating one missing gender or incomplete survey record rather than arithmetic miscalculation.
- Mediation CI asymmetry: Slight shifts relative to symmetric normal intervals (`[0.29, 0.44]` vs `[0.2814, 0.4386]`; `[0.05, 0.16]` vs `[0.0410, 0.1590]`) reflect standard bias-corrected 10,000-sample bootstrapping rather than algebraic error.
- Bibliography screening: Automated precheck hit an OpenAlex rate limit (`HTTP 429`), so 72 cited DOIs were checked directly against Crossref metadata, yielding zero retracted references (one Chinese CNKI DOI returned 404 on Crossref and one title omitted a subtitle).
- Editorial and text screening: Precheck found zero LLM assistant boilerplate, zero synonym-substitution tells, a normal 108-day review timeline, and an explicit conflict-of-interest statement.

## Limitations & Scope of Verdict

This audit verifies internal algebraic, distributional, psychometric, and bibliographic consistency against the canonical PubMed Central JATS XML and Figure 2 image. Raw survey microdata, school-level participation tables, and AMOS input covariance matrices were not deposited in the publication record (`data_deposit_urls: []`, `supplement_files_found: 0`). Accordingly, participant-level outliers, multi-level school clustering standard errors, and exact covariate-adjusted parameter estimates controlling for age and gender could not be re-estimated from raw rows. Within the scope of published summary statistics, matrices, fit indices, and sample counts, all eleven audited checks reproduce cleanly.
