# Audit Report: Key Mediators Reducing Socioeconomic Inequality in Early Childhood Caries.

- Work ID: `nutr-pmc13232583`
- Track: `nutrition-epi`
- DOI: `10.1177/23800844251365536`
- PMCID: `PMC13232583`
- Journal: JDR Clinical & Translational Research

## Target Work & Canonical Source Anchors

- `pmc_pmc13232583` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13232583&retmode=xml` (SHA-256: `e8923f524eb4ab8dfc6faad81d62d28fece3521b3e91d9a656322ac997ed40f8`)

The article reports an observational causal mediation analysis of the Study of Mothers' and Infants' Life Events cohort, with 2,182 mother-child dyads recruited at birth in Adelaide in 2013 and 2014. The exposure is a composite socioeconomic status score. The outcome is any caries experience at age 5 years, dichotomized from the dmfs score. Ten putative mediators are grouped into dietary, oral hygiene and dental visit patterns. The sealed checks cover the text and printed tables only. The appendix was not retrieved.

## Audited Claims & Verbatim Quotes

Three claims were tested against printed values. The first is the Results sentence on standard toothbrushing at ages 1 and 2 years, which reads that the share of children with standard toothbrushing increased from 20.00 percent at age 1 year to 31.00 percent at age 2 years. Table 1 prints 19.8 and 30.5 for the same row and columns. The second is the abstract's description of validation by 5-fold cross-validation, while the Methods and Results describe 10-fold validation. The third is the abstract's significance statement that FSI at age 2 years was the only pathway with a significant mediation effect, set against the Results sentence that the 52 percent proportion mediated was not statistically significant. The third claim was not sealed, because the kernel needs a printed test statistic or p value for the proportion, and the table prints only a confidence interval of -0.64 to 1.69.

Table 2 gives coefficients and 95 percent intervals for ten mediators across four blocks: outcome, mediation, natural indirect effect and natural direct effect. Its cross-validation block reports an average training size of 389.7 with a risk ratio of 0.95.

## Deterministic Forensic Verification

The bundle seals three checks, all of the claim-consistency type with matched context. Both toothbrushing checks compare the text values against Table 1 at one decimal. The text value 20.00 at age 1 year differs from the table value 19.8 by 0.2 points, which is outside the 0.1 point tolerance from one-decimal rounding on each side. At age 2 years the text value 31.00 differs from the table value 30.5 by 0.5 points.

The fold check compares 5 against 10 folds, with the abstract on one side and the Methods on the other. The body is internally consistent in describing 10 folds. The Table 2 cross-validation average of 389.7 equals 0.9 times 433 (derived), which is the expected training size for ten folds, not five.

Table 2 was checked for symmetry. For all 40 coefficient intervals (10 mediators across four blocks), the interval midpoint equals the printed estimate within rounding. The significant-row counts match the text: four mediators in the outcome block, two in the mediation block (FSI at ages 1 and 2 years), and one in the natural indirect effect block (FSI at age 2 years). The natural direct effect block has none.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the toothbrushing figure at age 1 year, the text value 20.00 equals 224 of 1,120 children exactly (derived). The table value 19.8 equals 222 of 1,120 (derived, 19.82 rounds to 19.8). The two sources therefore disagree by two children on the same stated denominator, which means the difference is a count discrepancy and not a display rounding.

For age 2 years, the table value 30.5 equals 353 of 1,157 (derived, 30.51). No whole count out of 1,157 gives 31.00 at two decimals (derived: 358 gives 30.94 and 359 gives 31.03). The text figure therefore cannot come from the table's own denominator.

For the fold count, five folds would give an average training set of 346.4 (derived, 0.8 times 433), against the printed 389.7. The printed value fits ten folds. The disagreement is a factor of two, so one of the two stated numbers is wrong, and the body supports ten.

## Falsification Checks & Alternative Explanations

For each toothbrushing comparison, the alternative explanation tested was a different population or denominator. The table's printed n values are 1,120 at age 1 year and 1,157 at age 2 years. The age-1 text value of 20.00 does reproduce on 1,120 at two decimals, as 224 of 1,120, but the table's own value of 19.8 is 222 of 1,120 on the same denominator. The age-2 text value of 31.00 does not reproduce on 1,157 at two decimals at all. The text cites no other denominator, so no alternative population explains either gap.

For the fold check, the abstract could be read as describing a different validation run. The Methods and Results both describe ten folds with the same analysis, and the appendix Table 4 is labelled as 10-fold. No five-fold analysis is described anywhere in the text.

The FSI mediation and proportion-mediated claims were tested only for internal consistency. The proportion mediated is 52 percent with an interval of -0.64 to 1.69, which includes zero. The Results sentence states that this effect was not statistically significant, while the abstract calls FSI the only significant pathway and says that reducing FSI could mitigate half of the disparity. The risk ratio interval of 0.90 to 0.99 excludes one, so the pathway's total risk-ratio effect is significant. The proportion, however, is not. The abstract's emphasis on half of the disparity is therefore not supported by the interval, and this was recorded as an unsealed interpretive issue.

## Limitations & Scope of Verdict

The verdict covers the printed toothbrushing values in Results and Table 1, the abstract's fold count, and the internal arithmetic of Table 2. It does not cover the significance language for the proportion mediated, the zero-inflated sensitivity analysis, or Appendix Table 4, because the appendix was not retrieved. Table 1 also contains a mother's age block labelled as an SES mean, with a range whose minimum (15) exceeds its maximum (5). That error is recorded as table-internal and not sealed, because no kernel covers range labels. The Results text gives average free sugar intake as 8.77 and 44.24 mg/d, while Table 1 prints 8.8 and 44.2 in g/d. The digits agree and the units do not. That unit conflict is unsealed, because the matched-claim kernel compares values in one unit and has no mode for a unit label.

The sealed findings are descriptive and reporting-level. They do not test the causal estimates, the confounder set, or the model assumptions, and they do not show that the FSI pathway estimate is wrong. The mediation conclusion depends on those assumptions, which this audit did not check.
