# Audit Report: The serial mediating roles of physical activity and anger rumination in the relationship between ego depletion and cyberaggression among college students

- Work ID: `educ-pmc13710100`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1922773`
- PMCID: `PMC13710100`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc13710100` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13710100&retmode=xml` (SHA-256: `236e6c0de46cca3a512363498ba3fdb6e6961a08320f95e278fab9a98f17cf0d`)

The paper is a cross-sectional survey of 1,016 Chinese college students (Methods and Participants). Ego depletion, physical activity, anger rumination and cyberaggression were measured with self-report scales. The authors estimated a serial mediation model (PROCESS Model 6, 5,000 bootstrap resamples, gender and grade as covariates). The main-text tables are Table 1 (descriptive statistics and correlations), Table 2 (regression of cyberaggression on each predictor) and Table 3 (mediation effects with bootstrap confidence intervals). Supplementary material was not retrieved. The bootstrap resamples and the raw data were not available, so only the printed summaries were tested.

## Audited Claims & Verbatim Quotes

The audited claims are the participant counts and percentages, the Table 2 statistics for the three predictors, and the Table 3 effect sizes and percentages.

- Sample size and composition: "The final sample consisted of 1,016 participants, yielding an effective response rate of 84.67%." Sex: "There were 564 males (55.51%) and 452 females (44.49%)." Grade: "The grade distribution was as follows: 376 freshmen (37.01%), 329 sophomores (32.38%), 206 juniors (20.28%), and 105 seniors (10.33%)." Residence: "487 participants (47.93%) were from urban areas and 529 (52.07%) from rural areas."
- Regression: "ego depletion was positively associated with cyberaggression (β = 0.186, t = 6.022, p < 0.001)"; physical activity "(β = -0.244, t = -8.002, p < 0.001)"; anger rumination "(β = 0.323, t = 10.873, p < 0.001)".
- Recruitment: "A total of 1,016 Chinese college students (aged 18-24 years) were recruited through stratified sampling" (Abstract). The Methods state that "1,100 college students" were recruited and that "84 invalid responses were excluded".
- Table 3, direct association: 0.240, BOOT SE 0.086, interval 0.072 to 0.409, marked ***.
- Discussion: anger rumination had the largest effect size, "accounting for 32.375% of the total indirect effect".

## Deterministic Forensic Verification

The audit sealed 9 checks: 6 reproduce and 3 record a discrepancy.

Discrepancies:

- `find-direct-effect-star` (regression_consistency). Table 3 marks the direct association *** (p < 0.001). The printed estimate and standard error give 0.240 / 0.086 = 2.79, a two-tailed p of 0.0053, with a range of 0.0049 to 0.0057 over the rounding of both values (derived). The largest p that the mark allows is 0.001. The other five rows of Table 3 support their marks; the largest p among them is about 0.0003 at the rounding bounds (derived).
- `find-response-rate` (contingency). The Methods state that 1,100 students were recruited, 84 responses were excluded and 1,016 remained. 1,016 of 1,100 is 92.36 percent (derived). The printed effective response rate is 84.67 percent.
- `find-share-base` (claim_consistency). The Discussion says the anger rumination pathway accounts for "32.375% of the total indirect effect". Table 3 gives 32.375% with the total association set to 100%, and 0.169 / 0.522 is 32.375 percent. Against the total indirect effect, 0.169 / 0.282 is 59.9 percent (derived).

Checks that reproduce:

- `chk-gender-count-percent`, `chk-grade-count-percent`, `chk-residence-count-percent` (contingency). Counts sum to the printed final sample of 1,016 in each block, and each printed percentage equals its count over 1,016 rounded to the printed decimals.
- `chk-nhst-ego-depletion-t`, `chk-nhst-physical-activity-t`, `chk-nhst-anger-rumination-t` (nhst). Each printed t (6.022, -8.002, 10.873) is tested against its printed p below 0.001. Table 2 prints no degrees of freedom and no standard error, so the t is evaluated against a normal reference. The residual df would be 1,014 (derived: N = 1,016 minus two); at that df, both the t and normal references give two-tailed p values far below 0.001 (derived). Because the check reads the t directly, the beta-to-t consistency is not tested here.

Derived values checked by hand (not sealed):

- Table 3 arithmetic. Total effect 0.522 equals direct 0.240 plus total indirect 0.282. The three pathway effects sum to 0.281 (derived), against the printed total indirect of 0.282. The printed values are consistent under half-unit rounding: the pathway bounds (0.2795 to 0.2825) overlap the total bounds (0.2815 to 0.2825). The printed percentages reproduce from the effects over 0.522 (16.092, 32.375, 5.364, 45.977 and 54.023 percent, derived). Their three indirect pathway percentages sum to 53.831, against the printed 54.023. The gap is inside the rounding bounds of 53.493 to 54.171, so it is not a finding.
- Total effect from Table 1. r = 0.186 multiplied by SD 14.887 and divided by SD 5.300 gives b = 0.5225 (derived). Rounding bounds run from 0.5210 to 0.5239, which contain the printed 0.522.
- Each printed confidence interval contains its own estimate, and the interval widths divided by 3.92 are close to the printed BOOT SE values.
- Table 2 R2 adj values (0.034, 0.058, 0.104) reproduce as 1 - (1 - r^2)(N - 1)/(N - 2) for single-predictor models, giving 0.03358, 0.05847 and 0.10355 (derived). Their F values equal t squared to rounding. These restate the same statistics as the t checks and were not counted twice.
- Abstract: 54.02% is the printed 54.023% rounded to two decimals.

Rows not sealed, with reasons:

- Table 2 joint versus single-predictor models. The text says the three predictors were "entered as independent variables", but each printed beta equals the zero-order correlation in Table 1 (0.186, -0.244, 0.323), and each row carries its own R2 adj. A joint model from the Table 1 correlation matrix, without covariates, would give standardized betas of about 0.086, -0.163 and 0.259 (derived). The paper states gender and grade as covariates only for the PROCESS models, not for Table 2, so a covariate-adjusted joint model cannot be ruled out from the printed information. The row is unsealed.
- Table 1 star levels. Each printed r with N = 1,016 gives a p far below 0.01, so the "**" marks are consistent as a threshold. No binding was run for the six correlations.
- Table 3 bootstrap intervals. They depend on resamples that are not reproducible from printed summaries.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three indirect pathways and the direct path in Table 3. Their printed effects (0.084, 0.169, 0.028 and 0.240) sum to the printed total of 0.522 within rounding. Changing the printed total indirect effect to 0.281 would make the arithmetic exact, but the rounding bounds already allow 0.282, so no sensitivity adjustment is needed. For the direct association, a *** mark at a standard error of 0.086 would need an estimate of at least about 0.283, and the printed estimate is 0.240 (derived). A ** mark would match. For the response rate, 84.67% matches a denominator of 1,200 (derived), which the paper does not print. For the Discussion sentence, the words "total effect" in place of "total indirect effect" would match Table 3.

## Falsification Checks & Alternative Explanations

- Could the Table 2 statistics come from a model with covariates? The printed betas equal the zero-order correlations to three decimals, which would be a coincidence under a covariate-adjusted joint model. The paper does not state covariates for Table 2, so this alternative is not resolved and the row is unsealed.
- Could the response rate be defined over a different base? A count of 1,200 questionnaires distributed would give exactly 84.67%. The paper prints no distributed count, so this explanation cannot be confirmed. The finding is limited to the mismatch between the printed rate and the only recruitment count in the paper.
- Could the direct association mark come from another test? The footnote names no other test. The printed 95% interval (0.072 to 0.409) implies the same standard error of 0.086, and a 99.9% interval built from it would include zero (derived).
- Could 32.375% be a share of the indirect effect under another definition? The Results text and Table 3 both express it against the total effect, and the Discussion gives the serial pathway's 5.364% as a share of the total effect.
- Could the demographic percentages use a subset of 1,016? Each block sums to 1,016 exactly, and each percentage reproduces on 1,016 at the printed decimals, so no smaller denominator is needed.
- Could the mediation sums be off by one digit? The values are within half-unit rounding bounds, so the printed arithmetic is consistent. No single-digit change is implied.

## Limitations & Scope of Verdict

The verdict covers the main-text tables, the Results text and the Abstract. The supplementary material was not retrieved. The raw data, the bootstrap resamples and the covariate-adjusted models were not available, so the Table 3 intervals and the Table 2 model specification could not be recomputed. The nine sealed checks test internal arithmetic and printed significance levels; they do not test whether the measures or the model are valid. The FINDING_CONFIRMED verdict rests on the three discrepancies listed above. None changes the main mediation result: the direct effect remains significant at 0.01 and the indirect effects reproduce their marks. The unsealed rows above remain open.
