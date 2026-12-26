# Audit Report: Core components of emotional impulsivity: A mouse-cursor tracking study.

- Work ID: `psyc-pmc12755835`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0338742`
- PMCID: `PMC12755835`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the PMC full-text JATS XML for PMCID PMC12755835, cached under the SHA-256 recorded in `source_snapshot.json` (`f942c0acf97b3c7fe86f8c466246fb70b0c3d6076413c38fe9a6d89e1ba6e430`, from the efetch record). The paper reports two studies. Study 1 recruited online participants through Amazon Mechanical Turk, limited to the United States. Its final sample was 200 people (111 female, mean age 46.60; 88 male, mean age 40.90; one other, age 26; overall mean age 44.03, SD 12.33). Study 2 used a within-subjects design with university students. Its final sample was 61 people (35 female, mean age 18.8; 26 male, mean age 18.8; overall mean age 18.79, SD 1.17). Recruitment is stated as 07/30/2021 to 05/29/2022.

The XML contains three tables. Table 1 lists measures and has no numeric values. Tables 2 and 3 print simple-slope results (df 57, with t, p, sr2 and a 95% CI column) for impulsive action and attentional impulsivity against positive urgency. The XML also contains 15 figure references. No figure was read as image data. No supplementary file was retrieved, and the OSF data repository named in the paper was not downloaded, so every statement below concerns the printed text and tables only.

## Audited Claims & Verbatim Quotes

The audited claims are the statistics that the Results and Tables present for the two studies. Each claim was extracted from the cached XML with the verified quote tool and is listed with its check identifier in `proof.json`. The main claims are the Study 1 factor models, the Study 2 manipulation checks, the contrast tests of the "Core Impulsive Action" and "Core Attentional Impulsivity" predictions, and the moderation tests.

The Table 2 and Table 3 simple-slope rows were each checked as a t statistic with 57 degrees of freedom and a printed p value. The Study 2 contrast results are t(120) values with printed p values, for example "t (120) = 2.58, p = 0.01" for stopping distance and "t (120) = 1.09, p = .20" for the V-shaped stopping-distance trend. The moderation results are "F (5, 55) = 2.90, p = .02" for the full model and "t (55) = 2.12, p = .04" for the interaction term. The Study 1 and Study 2 demographic statements were examined as weighted means, using the subgroup counts printed in the Participants sections.

Three Study 2 post-hoc comparisons are printed after a Tukey correction ("t (60) = 3.58, p = .002", "t (60) = 3.64, p = .002" and "t (60) = 1.67, p = .22"). They were not checked as unadjusted tests.

## Deterministic Forensic Verification

Sixteen kernel checks were run and sealed: fifteen `nhst` checks on printed t, F and chi-square statistics with their df and p values, and one `table_ratio_and_subgroup` check on the Study 2 age subgroups. Of the fifteen `nhst` checks, thirteen reproduce from the printed statistic and df. The Study 2 age check reproduces as well. Two checks do not reproduce and are sealed as findings: the V-shaped stopping-distance contrast (printed p .20, recomputed p 0.278) and the "Core Impulsive Action" model-fit test, chi2(18) = 33.49 (printed p .02, recomputed p 0.0146).

The printed and recomputed values are as follows. Table 2 rows: t = -0.39 gives p 0.698 against printed .697; t = 0.27 gives p 0.788 against printed .787; t = 0.72 gives p 0.4745 against printed .475. Table 3 rows: t = 0.12 gives p 0.905 against printed .906; t = 2.50 gives p 0.0153 against printed .015; t = 2.84 gives p 0.0062 against printed .006. All six printed p values fall inside the rounding band of the printed t. The Benjamini-Hochberg check at q = .05 across the six simple-slope p values keeps .006 and .015 and rejects the others, which matches the daggers. This was recomputed by hand and is not a kernel check.

The moderation and contrast checks reproduce as follows. t(55) = 2.12 gives p 0.0385, printed .04. F(5,55) = 2.90 gives p 0.0215, printed .02. F(1,60) = 7.27 gives p 0.0091, printed .009. t(120) = 0.93 gives p 0.354 (band 0.352 to 0.357), printed .36, which reproduces within the t rounding. t(120) = 1.17 gives p 0.244, printed .24. t(120) = 2.58 gives p 0.0111, printed 0.01. t(120) = 2.0 gives p 0.0478, printed 0.048.

Every count in the Participants sections was summed. Study 1 gives 111 + 88 + 1 = 200 and Study 2 gives 35 + 26 = 61, matching the printed totals. The Study 2 pooled SD of 1.168 rounds to the printed 1.17.

Several printed values were not sealed. Their reasons are set out under Falsification Checks & Alternative Explanations.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the stopping-distance contrast, the printed statistic is t(120) = 1.09. The two-tailed p on 120 degrees of freedom is 0.278 (band 0.276 to 0.280), and the one-tailed p is 0.139. Recomputing at df 55, 57 or 60 gives 0.280 in each case. A printed p of .20 would need |t| of about 1.29, which is outside the printed rounding band of t. This value is derived from the printed statistic and df, not read from a figure. The printed decision (not significant) is unchanged.

For the "Core Impulsive Action" model, the printed statistic is chi2(18) = 33.49. The upper-tail p on 18 degrees of freedom is 0.0146, which rounds to .01, and the printed value is .02. On 19 degrees of freedom the p is 0.021, which would round to .02, but the paper prints 18. The related measurement model, chi2(17) = 33.40 with p = .01, reproduces at 0.0100. Both the printed and the recomputed p are below .05, and the paper reads the fit from SRMR, CFI and RMSEA, so its description of an acceptable fit does not depend on this p value.

The sensitivity of the verdict was checked against both findings. Neither finding changes a significance decision, The mechanism of each finding is a printed value that does not follow from its printed inputs. No mechanism is asserted beyond the printed numbers.

## Falsification Checks & Alternative Explanations

For the stopping-distance contrast, the alternatives tested were other df (55, 57, 60, 120), a one-tailed test, and rounding of t across its printed band. None reproduces .20. The finding is therefore sealed as a minor NHST drift with no decision change.

For the model-fit test, the alternatives tested were 19 degrees of freedom and a scaled test statistic. The first contradicts the printed 18. A scaled statistic is still compared with a chi-square distribution on its printed df, so the unstated estimator does not by itself explain the gap. It would do so only if the printed statistic and the printed p came from two different tests, which the paper does not state. The finding is sealed as a minor NHST drift with no decision change.

Values not sealed, and the reason for each:

- Arousal ANOVA, F(2,120) = 5.32, p = .007. The uncorrected p is 0.0061. A sphericity-type correction with epsilon of about 0.93 to 0.98 reproduces .007. The paper states no correction, so the value depends on an unstated method and was not sealed.
- Study 1 overall mean age. The printed subgroup means (46.60 for 111 women, 40.90 for 88 men, 26 for one other participant) give a weighted mean of 43.989, against a printed 44.03. All four printed subgroup values end in zero (46.60, 12.10, 40.90, 11.90), and the Study 2 subgroup means are printed to one decimal. If the Study 1 values were rounded to one decimal before printing, the weighted mean lies between 43.94 and 44.04, and the printed value fits. The result depends on that precision, so it was not sealed.
- Regression of delay discounting on SD of maximum velocity, beta = 0.31, SE = 0.13, t = 2.59. beta divided by SE gives 2.38 (range 2.26 to 2.52). The paper does not say whether beta is standardized or on the scale of SE, so the printed t cannot be tested.
- Interaction increment, Delta F(1,57) = 4.37, against t(55) = 2.12. For one df the two should agree, but they carry different error df, and the model is not stated.
- Tukey-adjusted post-hoc p values, t(60) = 3.58 and 3.64 (printed .002) and t(60) = 1.67 (printed .22). Unadjusted two-tailed values are 0.0007, 0.0006 and 0.100. The adjusted values depend on the studentized range, which the nhst check does not model.
- Eta-squared values for the PANAS-X effects. The type of eta-squared is not stated. Partial values from the printed F and df would be 0.232 and 0.470, against printed .05 and .234.
- Moderation coefficients, beta = 0.11 (p = .51) and beta = -0.001 (p = .99). No df or SE is printed.
- Pooled SD of Study 1 age, printed 12.33. The recomputed value is 12.343 to 12.355 if the subgroup values are exact to two decimals. It depends on the same precision question as the mean, so it was not sealed.
- Identical printed fit statistics, chi2(17) = 33.40, SRMR .05, CFI .96 and RMSEA .07, appear for three different indicator sets. No kernel check applies, and the identity is recorded only as an observation.
- Identical printed contrast values, t(120) = 1.17 with p = .24, appear for commission error and for SD of maximum velocity. Both reproduce. The identity is recorded only as an observation.

## Limitations & Scope of Verdict

The verdict covers the printed text and the three tables in the canonical JATS XML. No supplementary material was retrieved, and the OSF data were not downloaded, so no raw-data recomputation was attempted. Figures were not read as images, and no value was read off a figure. The sixteen sealed checks cover the printed t, F, chi-square and p statistics with their df, and one printed mean. The model-based results (structural equation fit, moderation coefficients and regression t values) were largely excluded because the paper does not state the estimator, the scale of the coefficients, or the degrees of freedom. The Tukey-adjusted post-hoc values were excluded for the same reason.

The verdict is FINDING_CONFIRMED on the basis of two sealed discrepancies. Both are small and neither changes a significance decision.
