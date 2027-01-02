# Audit Report: A structural equation modeling approach to understanding pathways that connect socioeconomic status and smoking.

- Work ID: `psyc-pmc5800669`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0192451`
- PMCID: `PMC5800669`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5800669` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5800669&retmode=xml` (SHA-256: `5ea16d066d2a214559633e229aa2e52a0ae564522c461e4c82a59dd9acb7b315`)

The target is a cross-sectional study built on the 2013 National Health Interview Survey, with 34,557 adult respondents. It fits four alternative structural equation models (SEM) of how socioeconomic status relates to current smoking through four latent mediators: social cohesion, financial strain, sleep disturbance and psychological distress. Estimation used weighted least squares with robust standard errors, with complex survey features handled through the survey design variables. The article reports one measurement model and four structural models. Model 4, which allows all four mediators, is named as the best fit, and its standardized total effect of socioeconomic status on smoking is -0.258.

The canonical source is the JATS XML full text of the article, retrieved through the PubMed Central efetch endpoint and hashed as listed above. The text cites Tables 1 to 4 and Figures 1 and 2. The tables are present in the XML and were read as text. The figures are path diagrams and were not read as evidence; no claim in this audit depends on a figure.

## Audited Claims & Verbatim Quotes

The audit covers the fit statistics reported in the Results text and in Table 3, which is the only place where a reported value can be matched to an independent location. Seven checks were sealed. Two of them record a mismatch, and five record agreement.

The mismatches are the RMSEA for model 1, where the text reads "fit poorly (RMSEA = 0.81)" and Table 3 prints 0.081, and the RMSEA for model 3, where the text reads "RMSEA (0.62)" and Table 3 prints 0.062. The agreements are the RMSEA for model 4 ("RMSEA (0.055)"), the CFI for model 2 ("CFI (0.934)"), the CFI for model 4 ("CFI (0.960)"), the TLI for model 4 ("TLI (0.955)"), and the TLI for model 2 ("TLI (0.917)"). Each text quote is verbatim from the Results section, and each table value is quoted from the Table 3 row for the same model. The Methods sentence "Goodness of fit indices included the comparative fit index (CFI), Tucker-Lewis Index (TLI), and the root-mean-square error of approximation (RMSEA)" is recorded as the methods quote for the five agreement checks.

The remaining numbers were examined but not sealed. These include the Table 1 weighted percentages, the Table 4 decomposition, the mediator total effects quoted in the Results, the measurement model fit values given only in the text, and the latent correlation of -0.301. Each is listed in the examination inventory with its status and reason.

## Deterministic Forensic Verification

The kernel used was the matched-claim comparison. For each check, the two reported values must share the same endpoint, arm, time, population, adjustment, scale and unit, and they must come from distinct locations. The comparison tolerance is half a unit of the last printed digit in each value, summed.

For chk-f1 (model 1 RMSEA), the text value 0.81 is compared with the table value 0.081. The difference is 0.729, against a tolerance of 0.0055, so the kernel returns CLAIM_CONSISTENCY_MISMATCH. For chk-f2 (model 3 RMSEA), the text value 0.62 is compared with 0.062. The difference is 0.558, against a tolerance of 0.0055, which also returns CLAIM_CONSISTENCY_MISMATCH.

For chk-p1 (model 4 RMSEA, 0.055 in both places), chk-p2 (model 2 CFI, 0.934), chk-p3 (model 4 CFI, 0.960), chk-p4 (model 4 TLI, 0.955) and chk-p5 (model 2 TLI, 0.917), the values agree exactly, and each returns REPRODUCED_CLEAN. Every binding of a printed literal to its locator quote was verified before sealing.

The Table 4 decomposition was re-added by hand. Total equals direct plus total indirect for all four models at the printed precision. Specific indirect effects sum exactly to the total indirect for models 1, 2 and 4. For model 3, five printed terms sum to -0.117 against a printed total of -0.116. The 0.001 gap lies within the maximum rounding error of five three-decimal terms, which is 0.0025, so it is not a finding. These identities are recorded as untested rather than sealed, because no sealed kernel tests effect decompositions. The Table 1 percentages were also checked by hand. Each printed percentage lies inside its own 95% confidence interval. The category totals for smoking and education agree with their printed missing shares. The race categories sum to 99.8 with no missing data, which is 0.2 short of 100. Four values rounded to one decimal can miss 100 by up to 0.2, so this is inside the rounding tolerance and is not a finding. The unemployment row prints 34.3 with limits 33.0 and 34.5, whose midpoint is 33.75. The paper does not state how these limits were computed, and no kernel check tests the midpoint of a percentage interval, so this row is reported here only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For both mismatched rows, the text value equals the table value multiplied by ten: 0.081 becomes 0.81 and 0.062 becomes 0.62. No other decimal reading of the table values reproduces the text. So the single change that would reproduce the reported text is a one-place decimal shift in the text values. The paper alone cannot settle which printed value is the intended one. Either the text dropped a zero after the decimal point or the table added one. The same direction of error in two rows suggests a systematic typesetting or transcription problem in one of the two places, but that cannot be confirmed from the published article.

The sensitivity question is whether either reading changes a conclusion the paper draws. Under the table values, model 1 has RMSEA 0.081 and model 3 has RMSEA 0.062. Both exceed the 0.06 cutoff stated in the Methods, so both still fail the RMSEA test. The text says model 1 fits poorly and model 3 is higher than desired, and both statements hold under the table values. Under the text values, the conclusions would be the same, only more extreme. The CFI and TLI values for the same models are consistent with the table layout, and the correct row ordering is confirmed because the model 2 and model 4 values match the text. That rules out a shifted row as the source of the error and places it in the RMSEA column.

The headline pathway effects in Table 4 are not computed from these fit statistics, so neither reading changes the reported total, direct or indirect effects of socioeconomic status on smoking. The headline is not affected.

## Falsification Checks & Alternative Explanations

Several benign explanations were tested against the mismatches. A different model or sample was ruled out: Table 3 has one row per model, and the text names the same mediators for the same model numbers. A different fit index was ruled out: the text labels the value as RMSEA, and the table column is headed RMSEA. A rounding explanation was ruled out: the differences are an order of magnitude, far beyond any rounding allowance. A row shift was ruled out by the agreeing CFI and TLI values for models 2 and 4.

The ranking claim that model 4 gave the best fit was also checked. Model 4 has RMSEA tied with model 2 at 0.055 and adequate CFI and TLI. Model 1 has higher CFI (0.965) and TLI (0.958). The ranking therefore depends on which index is weighted, and the paper does not state its criterion. This is an interpretive point with no numerical comparison to test.

The reported probability statement of a 26 percent standard deviation decrease matches the total standardized effect of -0.258 rounded to whole percent. The text also says about two-thirds of the total effect is direct, and 0.171 divided by 0.258 is about 66 percent, which matches. These agreements are text-table arithmetic and were not sealed.

## Limitations & Scope of Verdict

The audit is text-and-table only. The raw 2013 NHIS data, the weighted design variables, the Mplus output and the SAS and SUDAAN code were not available, so no structural estimate, standard error or model fit index was recomputed from data. The Table 1 confidence intervals are design-based and cannot be reproduced without those inputs. Table 2 gives zero-order correlations with no sample size, so none of its correlations can be tested for significance, and the pairwise deletion described in the Methods means the matrix need not be positive semidefinite.

The verdict is scoped to the two mismatched fit values in Results against Table 3. It does not assess whether the structural model is correctly specified, whether the selected model is the best of the four, or whether the causal interpretation is warranted; the article itself states that the design is cross-sectional and exploratory. Supplementary material was not cited in the text and was not retrieved, and the figures were not read as evidence. The verdict holds for the article text and tables as retrieved at the hash recorded above.
