# Audit Report: The Deepwater Horizon Oil Spill and Physical Health among Adult Women in Southern Louisiana: The Women and Their Children's Health (WaTCH) Study.

- Work ID: `psyc-pmc4977051`
- Track: `psych-behavior`
- DOI: `10.1289/ehp.1510348`
- PMCID: `PMC4977051`
- Journal: Environmental health perspectives

## Target Work & Canonical Source Anchors

- `pmc_pmc4977051` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4977051&retmode=xml` (SHA-256: `5b74c4c72a2dc9278842af8e8390c2789adc0cf68cd94d59aeb40b02c20d42e4`)

The paper is a 2016 cross-sectional analysis of baseline data from 2,126 adult women in the WaTCH study in southeast Louisiana. Participants were surveyed by telephone about exposure to the 2010 Deepwater Horizon oil spill (DHOS). Exploratory factor analysis produced two exposure factors, physical-environmental and economic, and each factor was grouped into none, low and high exposure. Multivariable logistic regression then estimated adjusted odds ratios (aOR) with 95 percent confidence intervals for 13 self-reported physical symptoms over an eight-month window. The Bonferroni threshold for 13 tests is p < 0.0038. The audit used the JATS XML cached from PMC. Tables 1 to 5 were parsed from that XML. No figures and no supplements were used, and the precheck found no retraction, correction or other prior scrutiny.

## Audited Claims & Verbatim Quotes

The Abstract states that high physical-environmental exposure "was significantly associated with all of the physical health symptoms." Table 4 supports this: all 13 high-exposure aORs carry the significance mark, and each was recomputed as a sealed check.

The Results text states that "women with high economic exposure were more likely to report wheezing (OR = 1.92; 95% CI: 1.32, 2.79); headaches (OR = 1.81; 95% CI: 1.41, 2.58); watery, burning, itchy eyes (OR = 1.61; 95% CI: 1.20, 2.16); and stuffy, itchy, runny nose (OR = 1.56; 95% CI: 1.16, 2.08)." These four values are printed in the high-economic-exposure column of Table 5, and each was recomputed as a sealed check.

The Results text also states that "No significant associations were observed between any of the physical health symptoms and low economic exposure." In Table 5, no low-exposure cell carries the significance mark, which is consistent with the text.

## Deterministic Forensic Verification

Scope of the run. Tables 4 and 5 print 52 adjusted odds ratios with 95 percent intervals: 13 symptoms, two exposure levels, and two tables. Each was tested with the kernel's log-scale midpoint check, `table_ratio_and_subgroup` in mode `log_ratio_ci_midpoint`, with ratio kind OR and two-decimal rounding. All 52 sealed checks (chk-1 to chk-52) returned REPRODUCED_CLEAN. No kernel check flagged an arithmetic impossibility, a point estimate outside its interval, or a confidence-interval and significance-mark contradiction.

Significance marks. The printed asterisks were compared with p-values implied by the printed intervals under a symmetric Wald approximation. All printed marks agree with those p-values at the Bonferroni boundary of p < 0.0038. Several rows sit close to that boundary: Table 4, shortness of breath, low exposure (aOR 1.69, interval 1.16 to 2.46) gives p about 0.006 and is not starred; Table 4, nausea, low exposure (aOR 1.84) gives p about 0.008 and is not starred; Table 5, sore throat, high exposure (aOR 1.78) gives p about 0.008 and is not starred; Table 5, stuffy nose, high exposure (aOR 1.56) gives p about 0.003 and is starred. The Table 5 headaches row, low exposure, gives p about 0.006 and is not starred.

Log-scale midpoint observation. For the Table 5 headaches row, the printed aOR for low exposure is 1.45 with interval 1.08 to 1.84, and its log-scale midpoint is 1.41. The printed aOR for high exposure is 1.81 with interval 1.41 to 2.58, whose log-scale midpoint is 1.91. Under a strict reading of two-decimal rounding bounds, a symmetric Wald interval would not reproduce these two estimates exactly. The kernel's tolerance is looser, and its asymmetry test does not flag either row (asymmetry z 0.21 and 0.34, against a flag threshold of 0.35 together with its other conditions), so both rows pass the kernel. The article states only that it used multivariable logistic regression with 95 percent confidence intervals and does not name the interval method. An asymmetric interval, such as profile likelihood, would explain the pattern, but the article prints no profile-likelihood output, so that explanation cannot be tested from the printed numbers. This observation is reported as a rounding-tolerance question for readers, not as a kernel failure.

Derived values from Table 2. Of the 19 printed percentages in Table 2, 17 reproduce to one decimal from the printed counts over n = 2,126. Two do not reproduce to one decimal: property lost or damaged (52 printed as 2.5 percent; exact value 2.446 percent, which lies 0.004 percentage point below the printed rounding bound of 2.45) and negative household-finance impact (811 printed as 38.2 percent; exact value 38.147 percent, which lies 0.003 percentage point below the printed rounding bound of 38.15). Both misses are below the brief's 0.2-point threshold, so they are recorded here as discrepancies outside the sealed checks. Neither affects any aOR. The race, income and smoking partitions each sum to 2,126. The text figure that about half of women had income under 40,000 dollars (45.8 percent) equals the two lowest income rows (523 + 451 = 974) over 2,126, which is 45.8 percent.

Factor loadings. Table 3 lists nine indicators. Each loads at or above 0.30 on exactly one factor: factor 1 for the clean-up, contact, property, fishing, recreational and smell indicators (0.449 to 0.735), and factor 2 for the lost-income, hit-harder and household-finance indicators (0.553 to 0.876).

Exposure-group totals. The Table 4 groups (979, 592 and 555) and the Table 5 groups (1,160, 531 and 435) each sum to 2,126.

Dose-response. For all 13 symptoms, the printed aOR is higher at high than at low physical-environmental exposure, as the Results text describes.

Verdict: REPRODUCED_CLEAN, on 52 sealed checks covering every printed odds ratio in Tables 4 and 5. The headaches observation above is a rounding-tolerance question and does not change any significance decision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Mechanism. A symmetric Wald interval on the log scale has its estimate at the geometric centre of its endpoints. Rounding the endpoints to two decimals shifts that centre only slightly. For 51 of the 52 rows the printed estimate lies within the strict rounding tolerance of the centre. The Table 5 headaches rows lie just outside it under the strict reading.

Illustrative values. If the Table 5 low-exposure interval were symmetric about the printed 1.45 with the same width ratio as the printed interval, it would be about 1.11 to 1.89. If the high-exposure interval were symmetric about the printed 1.81 with its width ratio preserved, it would be about 1.34 to 2.45. These are computed values for illustration only. They are not claims about what the authors estimated, and the printed intervals are unchanged. Neither symmetric version would cross 1, so the significance decisions for both headaches rows would be the same under either interval.

Sensitivity of the printed significance marks. The Bonferroni boundary of 0.0038 is close to the implied p-values of several starred and unstarred rows listed above. A change in interval method, such as profile likelihood, would move those p-values, so the marks in those rows depend on the method the authors used. This dependence is the main sensitivity in the paper.

![Mechanism diagram](diagrams/mechanism.svg)

## Falsification Checks & Alternative Explanations

Alternative 1: the intervals are asymmetric by design (for example, profile likelihood). This would explain the headaches observation, and the kernel reruns with the asymmetric-method flag pass for those rows. The article does not state its method, so this explanation is plausible but not confirmed.

Alternative 2: a rounding error in the printed estimate or interval. The strict rounding bounds do not fully close for the two headaches rows, while the kernel's looser tolerance does. Rounding therefore accounts for the observation only under the looser reading.

Alternative 3: a single-cell typo. The same headaches values appear in the Results text, so the text agrees with the table, and no other cell in the row conflicts with it. A typo explanation is not supported by the printed material.

Alternative 4: a different analytic sample. Table 2 and Tables 4 and 5 all use n = 2,126, and the exposure-group totals in Tables 4 and 5 each sum to 2,126. The sample does not explain the headaches observation.

Methods quote. Each sealed check cites the methods sentence "multivariate logistic regression was performed to estimate odds ratios (OR) and 95% confidence intervals (CI)," which supports a logistic-regression interval but does not specify the interval method.

## Limitations & Scope of Verdict

The verdict covers the printed aOR arithmetic in Tables 4 and 5, the printed Table 2 percentages, and the Table 3 loading threshold. It does not cover the factor analysis, the choice of covariates, the regression models, the telephone survey, or the 45 percent response rate, because no microdata and no analysis code were available. The odds ratios are cross-sectional, so they describe association at a single baseline window and do not support causal interpretation. The paper says so in its Discussion.

The headaches observation depends on an interval method the article does not name, and the verdict does not rest on it. The Crossref reference lookup returned HTTP 429 during precheck, so reference integrity was not checked. The precheck found no retraction or correction for this paper.
