# Audit Report: Age-associated changes in the impact of sex steroids on influenza vaccine responses in males and females.

- Work ID: `psyc-pmc6626024`
- Track: `psych-behavior`
- DOI: `10.1038/s41541-019-0124-6`
- PMCID: `PMC6626024`
- Journal: NPJ vaccines

## Target Work & Canonical Source Anchors

The canonical source for this audit is the PMC JATS XML record for PMC6626024, retrieved from the NCBI efetch endpoint. The paper reports a human serum study (clinical trial NCT00943488, in which adults and aged individuals received two doses of a monovalent 2009 H1N1 vaccine) and a mouse study. The clinical trial registry entry for NCT00943488 is also cached as a second source. The registry record was retrieved for the registration timeline only, and no registry-to-paper endpoint comparison was run in this audit.

The human analysis groups are stated in the Methods as adults aged 18 to 45 years (n = 20 males, 30 females) and aged individuals 65 years and older (n = 47 males, 48 females). Summing those printed counts gives 145 participants (derived). The paper also reports mouse groups of n = 9 to 10 per group in the challenge and antibody experiments, and n = 5 per group in the gonadectomy experiment.

Two tables are present. Table 1 reports mean fold change plus or minus SEM for five cytokines, with one footnote giving p = 0.06. Table 2 reports a best-fit regression of neutralizing antibody titers, with degrees of freedom, F values, and p-values for eleven terms and a model AIC value of 3033.339.

## Audited Claims & Verbatim Quotes

The Table 2 row for gender reads, as extracted from the source, "Gender 1, 158 4.5181 0.0351*". The row for age reads "Age 35, 158 2.1267 0.0009*". The row for the age-by-gender interaction reads "Age × gender 16, 158 3.6545 1.15E-05*". The row for the age-by-chronic-respiratory-disease-or-smoking interaction reads "Age × chronic respiratory disease or smoker 4, 158 3.5479 0.0084*". The row for hypothyroidism reads "Hypothyroidism 1, 158 0.0841 0.7722".

The Methods describe the Table 2 model as "generalized linear mixed effects models with subject and time point (i.e., pre or post vaccination) as fixed effects", with model selection by Akaike's Information Criterion. The footnote to Table 2 states "*Statistically significant effect at p < 0.05".

The Table 1 footnote reads "*Difference between adult males and females, p = 0.06". The text attributes this comparison to a one-way ANOVA, and the Methods list post-hoc Dunn-Bonferroni comparisons, but the table does not name the specific test that produced the footnote value.

## Deterministic Forensic Verification

Five nhst checks were run on Table 2. For each row, the printed F statistic and its numerator and denominator degrees of freedom were entered, and the p-value was recomputed as the upper tail of the F distribution (scipy.stats.f.sf). The printed p-value was then compared with the recomputed value at the printed decimal precision.

Recomputed values (derived): gender F(1,158) = 4.5181 gives p = 0.0350926 against a printed 0.0351. Age F(35,158) = 2.1267 gives p = 0.000893818 against a printed 0.0009. Age-by-gender F(16,158) = 3.6545 gives p = 1.14742e-05 against a printed 1.15E-05. Age-by-chronic-respiratory F(4,158) = 3.5479 gives p = 0.0084074 against a printed 0.0084. Hypothyroidism F(1,158) = 0.0841 gives p = 0.772196 against a printed 0.7722.

The same recomputation was run on all eleven rows of Table 2 as a screen. Using the rounding interval of each printed F value (plus or minus 0.00005), all eleven printed p-values fall inside the recomputed range, and the significance decision (p below 0.05) is the same for printed and recomputed values in every row. For the two rows with the smallest F values, the point estimates from the printed F differ from the printed p at the fourth decimal (Hysterectomy: 0.9841 against 0.9849; Hysterectomy by oral contraceptive use: 0.9394 against 0.9397). The agreement for those rows depends on the rounding interval of F, which for F = 0.0004 spans p from 0.9831 to 0.9851 (derived). The five rows listed as checks above are the ones carried into proof.json.

The Table 1 IL-6 footnote was screened separately from the printed means, SEMs, and Methods group sizes. A Welch two-sample t-test on adult males versus adult females gives t = 1.489 and p = 0.1468 (derived). A pooled-variance t-test gives t = 1.219 and p = 0.2287 (derived). A four-group one-way ANOVA gives F(3,141) = 0.114 and p = 0.9515 (derived). None of these reproduces the printed p = 0.06. Because the table does not name the test, and the footnote value may come from a post-hoc adjusted comparison, this discrepancy is reported but not counted as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Rounding bounds were computed for each F value from its printed four-decimal precision (plus or minus 0.00005). For gender, the F interval is [4.51805, 4.51815] and the implied p interval is [0.0350916, 0.0350936] (derived). For age, the F interval is [2.12665, 2.12675] and the p interval is [0.000893508, 0.000894128] (derived). For age-by-gender, the F interval is [3.65445, 3.65455] and the p interval is [1.14716e-05, 1.14768e-05] (derived). For age-by-chronic-respiratory, the F interval is [3.54785, 3.54795] and the p interval is [0.00840672, 0.00840808] (derived). For hypothyroidism, the F interval is [0.08405, 0.08415] and the p interval is [0.772131, 0.772262] (derived).

The critical F values at alpha = 0.05 are 3.9010 for (1,158), 1.4978 for (35,158), 1.7079 for (16,158), and 2.4289 for (4,158) (derived). The printed F values for the four significant rows exceed these thresholds, so a decision flip would require a reported F below the threshold. Every rounding interval above lies entirely on one side of its threshold. The printed F values are the only inputs to these figures. No value was read from a figure image.

The printed significance statements for the age-related rows are therefore consistent with the printed F statistics and the stated degrees of freedom. The degrees of freedom themselves were not independently derived, because the residual degrees of freedom of 158 are not stated in the Methods.

## Falsification Checks & Alternative Explanations

The Methods state that the model is a generalized linear mixed effects model with subject and time point as fixed effects. The recomputation above treats the printed F statistics as ordinary F tests with the printed denominator degrees of freedom. Reproduction of all eleven printed p-values under that assumption is evidence that the printed p-values were computed from F(df1, 158) distributions, but it does not establish the exact model specification or the estimation method.

The residual degrees of freedom of 158 do not match a simple count of 145 participants, even allowing for two time points per participant. The Methods do not state how the denominator degrees of freedom were obtained for a mixed model, so this mismatch is reported as an unresolved question rather than as a finding.

The Table 1 IL-6 footnote does not reproduce under the tests tested here (Welch, pooled, and one-way ANOVA from summary statistics). Alternative explanations include a post-hoc adjusted comparison, a log-transformed or otherwise re-scaled analysis, or a different denominator than the one assumed. These alternatives cannot be distinguished from the printed material.

The registry record for NCT00943488 lists a study start in August 2009 and a first submission in July 2009, and the record shows a post-completion update more than 30 days after completion. That update pattern was noted by the precheck and is not a registration-timing finding for this audit's scope.

## Limitations & Scope of Verdict

This audit covers the printed tables of PMC6626024 and the printed statistics in the Methods and Results text. It does not cover the figures, the supplementary tables and files, the raw serum or plasma data, or the mouse data. The supplement files listed in the precheck were not parsed.

The verdict REPRODUCED_CLEAN applies to five nhst checks on the Table 2 F-tests. Those checks confirm that the printed p-values follow from the printed F statistics and degrees of freedom under F distributions. The verdict does not confirm the mixed-model specification, the AIC model selection, or the post-hoc procedure, because none of these can be recomputed from the cached material.

The Table 1 footnote value (p = 0.06) is reported as unreproduced from summary statistics and is not counted in the verdict. Values in this report are either printed in the source, derived by computation from printed values, or noted as read from the registry record. No value was read from a figure image.
