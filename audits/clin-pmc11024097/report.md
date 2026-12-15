# Audit Report: Psychological flexibility as a mechanism of change in psilocybin-assisted therapy for major depression

- Work ID: `clin-pmc11024097`
- Track: `clinical-trials`
- DOI: `10.1038/s41598-024-58318-x`
- PMCID: `PMC11024097`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

The audited article reports an exploratory, within-subject, placebo-controlled trial in which each participant received placebo and then psilocybin roughly four weeks apart. Outcomes are the Acceptance and Action Questionnaire-II (AAQ-II), the Valued Living Questionnaire (VLQ), and four Kentucky Inventory of Mindfulness Skills (KIMS) subscales. The canonical source is the PMC JATS full text recorded as `pmc_pmc11024097` in the source snapshot, with SHA-256 `e9f575cab63ad96ee2cf9ecdb7516e3630cb64def5bdcfa94a5f171e8cec5d0c`. A registry record, NCT03554174, was also retrieved into the snapshot. No check in this bundle depends on the registry record.

The analysed population is the set of participants who completed at least one dosing session. The paper states that 19 participants met this definition and that 15 completed both sessions. Table 1 prints a total of n = 19, which is the denominator used by every check in this bundle.

## Audited Claims & Verbatim Quotes

The Results section reports the omnibus time effect for the AAQ-II as "F (3,35) = 8.74, p < 0.001", and Table 2 prints the same statistic together with the corresponding contrasts. The Table 2 rows for the VLQ, Describe, and Accept Without Judgment subscales print "F (3,36) = 2.99, p = 0.04", "F (3,36) = 2.87, p = 0.05", and "F (3,36) = 3.38, p = 0.029". The methods state that "Data was analyzed using linear mixed models." The analysis population is defined by the sentence "Data analysis was conducted on participants who completed at least one dosing session (ITT population)." Table 1 prints the gender breakdown as "Female 13 (68.4) Male 6 (31.5)" under the caption "characteristics (n = 19)", and the education, race, ethnicity, marital status, and employment rows as the counts listed in the Table 1 locators in `proof.json`.

Every quoted string above was returned by `desk.py quote` against the cached JATS text, and each locator's anchored numbers appear inside its verbatim quote.

## Deterministic Forensic Verification

Four F-tests were recomputed with the kernel `nhst` check, using the printed numerator and denominator degrees of freedom and the upper tail of the F distribution. The printed F statistics and degrees of freedom are the inputs. The recomputed p-values are derived. For the AAQ-II, the recomputed p is 0.00018, consistent with the printed p < 0.001. For the VLQ, the recomputed p is 0.0437, which rounds to the printed 0.04 at two decimals; the Results text prints 0.044, which is also consistent. For Describe, the recomputed p is 0.0498, consistent with the printed 0.05. For Accept Without Judgment, the recomputed p is 0.0286, consistent with the printed 0.029. In every case the printed significance decision at alpha 0.05 matches the recomputed one.

Six Table 1 breakdowns were checked with the kernel `supplement_conservation` denominator mode against the printed total of 19. The printed counts sum to 19 in each case: gender 13 + 6, education 2 + 1 + 11 + 5, race 16 + 2 + 1, ethnicity 2 + 17, marital status 7 + 2 + 10, and employment 3 + 7 + 9. The percentages in these rows were derived as count divided by 19. Derived values are 68.42 and 31.58 for gender, 10.53, 5.26, 57.89 and 26.32 for education, 84.21, 10.53 and 5.26 for race, 10.53 and 89.47 for ethnicity, 36.84, 10.53 and 52.63 for marital status, and 15.79, 36.84 and 47.37 for employment. Each printed percentage lies within 0.1 point of its derived value.

Ten substantive checks were therefore entered, and all ten reproduced. Printed values in this bundle are the F statistics, degrees of freedom, p-values, and Table 1 counts. Derived values are the recomputed p-values, the percentages, and the count sums.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The verification path runs from the printed statistics to a recomputed value and then to a comparison at the printed precision. For the F-tests the comparison uses half a unit of the last printed decimal. For the Table 1 percentages the bundle tolerance flags a row only when the derived and printed values differ by more than two half-units. At one decimal the half-unit is 0.05 point, so the flag threshold is 0.10 point. The largest difference in Table 1 is 0.095 point, for 11 of 19 printed as 57.8, which does not exceed the threshold. The printed values in several rows are consistent with truncation rather than rounding, for example 6 of 19 printed as 31.5 where rounding gives 31.6. This pattern is recorded here and is not counted as a discrepancy.

Two F-tests were examined but left out of the check list. For the Observe subscale, F (3,36) = 0.72 gives a recomputed p of 0.5466 against a printed 0.548, a difference of 0.0014. For the Awareness subscale, F (3,36) = 2.02 gives a recomputed p of 0.1284 against a printed 0.129, a difference of 0.0006. Both differences exceed half a unit at three decimals, and both rows are above alpha, so the significance decision is unchanged. Under the bundle rules these are small p-value differences and are described rather than sealed.

No counterfactual value was needed to reproduce a printed significance decision, since every entered check reproduced without a flag.

## Falsification Checks & Alternative Explanations

The F-tests reproduce only the internal consistency of the printed statistic, its degrees of freedom, and its p-value. The paper states that linear mixed models were used but does not state how the denominator degrees of freedom were obtained. A Satterthwaite or Kenward-Roger adjustment would produce the printed df values as well as other values, so the check does not establish which adjustment was applied. The Table 1 checks do not depend on any model.

Several other printed values were compared and are not counted, as listed here. The VLQ placebo contrast prints a mean change of 4.60 with SE 3.32 and p = 0.155. The derived t is 1.386 and the derived p at df 36 is 0.174. Both values lie above 0.05, so the decision is unchanged. The AAQ-II psilocybin contrast prints p = 0.0002, while the derived p at df 35 is 0.00015. The depression change in the paragraph beginning "Depression scores decreased from 2 weeks before" prints a Δ mean of 5.47, but the printed means 11.71 and 6.27 give 5.44. The difference is 0.03 point, below the 0.2 point tolerance, so it is not counted.

The precheck tool raised an evidential-fragility lead on the four printed significant tests. Three of the four recomputed p-values (0.0437, 0.0498, and 0.0286) fall between 0.025 and 0.050. This bundle does not adjudicate that lead as a check, and it is reported here so that a reader can weigh it. The lead concerns the distribution of the reported tests and does not alter any recomputed value.

The Spearman correlations in the depression-flexibility paragraph print rho and p values, but the sample size for those correlations is not printed, so their p-values were not recomputed. Contrast t-statistics derived from printed means and SEs were used only for the discrepancy notes above and are not entered as checks.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN means that the ten listed checks reproduced from printed values. It does not assess the trial's design, its exploratory aim, its fixed-order placebo-then-psilocybin sequence, or the carryover and expectancy effects that the authors discuss. Individual-level data were not available, so the mixed-model estimates, standard errors, and Spearman sample sizes could not be recomputed. Figure images were not used for any value. The registry record was not compared with the publication. The analysis is limited to the printed summary statistics of one table and the text of the Results section, and the verdict applies only to those values.
