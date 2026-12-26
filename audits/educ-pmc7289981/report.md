# Audit Report: The Mediation Role of Moral Personality Between Childhood Psychological Abuse and Cyberbullying Perpetration Attitudes of College Students

- Work ID: `educ-pmc7289981`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2020.01215`
- PMCID: `PMC7289981`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The audited article is a 2020 cross-sectional study of 572 Chinese university students. It reports a correlation matrix (Table 1, N = 572), a table of fit indices for two structural equation models (Table 2), and a bootstrap mediation result. The canonical source is the PubMed Central JATS XML record `pmc_pmc7289981` (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7289981&retmode=xml`, SHA-256 `9d3bee3972bc2a29a95ed9b9b4725cade078bac67e93ab49027ecc25e9a61bed`). The article is open access under CC BY 4.0. No supplement is listed. The raw dataset is stated to be available on request and was not retrieved.

## Audited Claims & Verbatim Quotes

The abstract states that "527 college students were tested". The Methods state that 620 students were selected, that 25 and 23 questionnaires were excluded, and that "572 valid questionnaires were obtained, and the effective recovery rate was 92.25%". The same Methods paragraph gives "347 males (60.7%) and 252 females (39.3%)" and "263 with urban residence registration (46%) and 309 with rural household registration (54%)". Table 1 is captioned "Correlation matrices in key variables (N = 572)" and prints r = -0.18, 0.40 and -0.25, each marked ** with the footnote "p < 0.01". The Results state that the total effect was 0.45 (p < 0.001), that the bootstrap 95% CI for the indirect effect is (0.02, 0.086), and that the mediating effect "accounted for 11.11% of the total effect".

Nine kernel checks were run. Three of them fail: the abstract sample size (chk-01), the sex counts (chk-02) and the recovery rate (chk-03). Six pass: the urban and rural counts (chk-04), the three correlations (chk-05 to chk-07) and the two RMSEA values (chk-08 and chk-09). The verbatim quotes were extracted with the verified quote tool and are stored in the proof file.

## Deterministic Forensic Verification

Overall verdict: FINDING_CONFIRMED. Nine checks were sealed. Six are passes (chk-04 to chk-09). The three failing checks are recorded as separate findings.

![Mechanism diagram](diagrams/mechanism.svg)

**chk-01, abstract sample size (claim consistency, matched).** The abstract prints 527 students. The Methods and the Table 1 caption print 572. The gap is 45. The Methods arithmetic 620 - 25 - 23 = 572 supports 572. The printed 527 is 572 with its last two digits transposed. Tier 2, does not affect the headline statistics, because every analysis in Tables 1 and 2 uses N = 572.

**chk-02, sex counts (contingency).** The printed counts sum to 599, not 572 (margin mismatch). The printed percentages reproduce for the male row: 347/572 = 60.66%, printed 60.7%. For the female row, 572 - 347 = 225, and 225/572 = 39.34%, which matches the printed 39.3%. The printed count 252 is therefore 225 with its last two digits transposed. 252/572 = 44.06%, which does not match the printed percentage. Tier 2.

**chk-03, recovery rate (contingency).** 572/620 = 92.258%. Rounded to two decimals this is 92.26%. The printed value is 92.25%, which matches truncation rather than rounding. The gap is 0.008 percentage points, above the 0.005 half-unit at two decimals. Tier 3, minor rounding.

**chk-04, residence registration (contingency, pass).** 263/572 = 45.98%, printed 46%. 309/572 = 54.02%, printed 54%. The counts sum to 572.

**chk-05 to chk-07, correlations (nhst r, pass).** Each correlation was tested with N = 572, so df = 570, two-tailed. r = -0.18 gives t = -4.369 and p = 1.5e-05. r = 0.40 gives t = 10.420 and p = 2.2e-23. r = -0.25 gives t = -6.164 and p = 1.3e-09. The paper does not state the number of tails, so the one-tailed values were also computed: 7.4e-06, 1.1e-23 and 6.7e-10. Each is below 0.01 under either convention, so the ** markers are consistent with the printed correlations.

**chk-08 and chk-09, RMSEA (structural model fit, pass).** RMSEA was recomputed from the printed chi-square, df and N = 572 as sqrt((chi2 - df)/(df x (N - 1))). Model A gives 0.094 and Model B gives 0.066. They round to the printed 0.09 and 0.07. CFI, TLI and SRMR depend on a baseline model that is not printed, so they were not tested.

**Hand checks.** The Table 2 degrees of freedom agree with the scales described in the Methods, which list 5, 7 and 2 subscales. A two-factor model on 7 indicators has 13 df, and a three-factor model on 14 indicators has 74 df (derived). The 11.11% mediation share equals 0.05 / 0.45, which implies an indirect effect of 0.050. That value lies inside the printed bootstrap interval (0.02, 0.086). Its midpoint is 0.053, which is compatible with an asymmetric bootstrap interval.

**Counts checked.** Printed counts were added in every place they occur: 620 - 25 - 23 = 572 (consistent), 347 + 252 = 599 (inconsistent), 263 + 309 = 572 (consistent). Table 1 prints no counts other than N.

**Counts not run.** Table 1 means and standard deviations have no test statistic to recompute. The Cronbach alpha values are reliability statistics with no recomputable input.

## Counterfactual Mechanism & Sensitivity Analysis

The abstract figure of 527 and the sex count of 252 each have a one-digit-pair transposition as the closest value that closes the arithmetic. For 252, the value that closes the margin to 572 is 225, and 225 matches the printed 39.3% exactly. For 527, the value that matches the Table 1 N is 572. The recovery rate does not change any analysis; its printed value differs from the recomputed value only in the second decimal place. The missing-data procedure (series mean replacement, as stated in the Data Analysis section) keeps the sample at 572 for every model, so a subgroup of 599 or 527 cannot arise from exclusion. No benign alternative denominator reproduces the sex counts: 347/599 = 57.9%, not 60.7%.

## Falsification Checks & Alternative Explanations

For chk-01, the abstract could describe a different analysed subset. No such subset is described in the Methods, the Results or the Table captions. For chk-02, the sex counts could use a different denominator, such as the 599 implied by the printed counts. That denominator reproduces neither printed percentage. For chk-03, a rounding convention that truncates would reproduce 92.25%; this paper's other percentages (60.7%, 39.3%, 46%, 54%) are rounded, so truncation is not a convention the paper applies elsewhere. The three failing checks were not reduced by any benign alternative.

## Limitations & Scope of Verdict

The verdict covers printed counts, printed percentages, the three printed correlations with their significance markers and the two RMSEA values. It does not cover the path estimates of the structural equation model: the total effect of 0.45 and the indirect effect are printed without standard errors, so they cannot be tested. The dataset was not retrieved, so the findings rest on the printed values only. The findings are sealed as FINDING_CONFIRMED with headline impact set to does_not_affect_headline; none of the three changes the reported correlations, the fit indices or the mediation conclusion. Three text-level observations were not sealed because no kernel tests them: the Results write "CFA" where CFI is meant, the Results describe RMSEA for Model A as outside the 0.08 cutoff while the conclusion rests on the other indices, and the mediation share is reported without its indirect estimate.
