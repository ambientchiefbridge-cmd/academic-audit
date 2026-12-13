# Audit Report: Whole Grain Oats and Barley Products Modify Lipoproteins and Cardiometabolic Risk Markers in Adults: A 6-Week, Double-Blind, Parallel Design, Randomized Controlled Feeding Trial

- Work ID: `clin-pmc13567619`
- Track: `clinical-trials`
- DOI: `10.3390/nu18172873`
- PMCID: `PMC13567619`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc13567619` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13567619&retmode=xml`

The target is a 2026 Nutrients report of a six-week, double-blind, three-arm parallel feeding trial (control, whole grain oat, whole grain barley) registered as NCT01293604. The Results text states that 72 participants were randomized from 77 screened volunteers, that two withdrew before the intervention and two more withdrew later, and that 68 completed the protocol (21 control, 23 oat, 24 barley). The Methods imply 24 participants per arm (19 plus five for attrition).

The audit used the cached JATS full text. Eleven tables are present. Figure 1 (the CONSORT diagram) is an image and was not read; no value in this report was taken from a figure. Each value below is printed (copied from a table or the text), derived (computed by the auditor from printed values), or noted as an unresolved discrepancy.

## Audited Claims & Verbatim Quotes

Claim A: the Table 1 sex counts by arm sum to the arm sizes of 21, 23 and 24, and to the sex totals stated in the text. The printed row reads: "Sex (n) M = 11, F = 10 M = 11, F = 12 M = 11, F = 13". The Results text gives "females ( n = 35) and males ( n = 33)", which matches the column sums derived from the table (33 and 35).

Claim B: the arm-level antihypertensive percentages in the Results text match the arm counts over the arm sizes. The printed sentence reads: "with 14.3% ( n = 3) in the control arm, 17.4% ( n = 4) in the oat arm, and 16.7% ( n = 4) in the barley arm." The methods basis for the test is the sentence: "To evaluate treatment effects, statistical analyses were performed per protocol using a linear mixed-effects model repeated measures analysis of variance."

## Deterministic Forensic Verification

Check chk-1 (type `contingency`): the male and female counts by arm were tested against the printed arm sizes (21, 23, 24) and the stated sex totals (33 and 35) with a stated subject total of 68. The derived arm totals are 21, 23 and 24, the derived sex totals are 33 and 35, and the grand total is 68. The verifier returned no anomalies. Verdict: REPRODUCED_CLEAN.

Check chk-2 (type `contingency`): the antihypertensive counts (3, 4, 4) were tested against the arm sizes with the printed percentages. The exact percentages are 14.29, 17.39 and 16.67 (derived), which round to the printed 14.3, 17.4 and 16.7. The verifier returned no anomalies. Verdict: REPRODUCED_CLEAN.

Two substantive clean checks meet the minimum for a REPRODUCED_CLEAN verdict. Both rest on printed counts.

Additional recomputation, reported but not counted as checks: the between-arm Cohen's d values and their 95 percent confidence intervals in Tables 5, 7, 9 and 11 were recomputed from the post-intervention least-squares means and standard errors in Tables 4, 6, 8 and 10 (derived). Each standard error was converted to a standard deviation as SE times the square root of the arm size (21, 23 or 24). The pooled standard deviation, the difference divided by it, and the interval from the standard error of d were computed as in standard usage. All 30 rows of Table 5, all 48 rows of Table 7, all 39 rows of Table 9 and all 9 rows of Table 11 agree with the printed d values within the rounding bounds of the printed means and standard errors. The three HDL-size rows of Table 7 have a standard error of 0.0 and a printed d of 0.000, and were not recomputed. No taxonomy check type covers effect-size recomputation from summary statistics, so these rows are not counted. The Table 5 comparison of total cholesterol, control versus oat, gives d of 0.56 (derived), printed 0.559, with an interval of -0.044 to 1.163 printed and the same interval derived to rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain used in chk-2. Printed counts over printed arm sizes give exact percentages, which are compared with the printed one-decimal values. The check is sensitive to single counts. One more antihypertensive user in the control arm (4 of 21, 19.0 percent) or one fewer (2 of 21, 9.5 percent) would not reproduce the printed 14.3 (derived). The closest margin to a rounding boundary in chk-2 is the barley value, 16.67, which is 0.02 points above the 16.65 lower boundary (derived). Both values remain inside their bounds, so the verdict is not sensitive to rounding.

The printed total of antihypertensive users is the number that does not reproduce. The arm cells sum to 11 (derived), and 11 of 68 is 16.2 percent, which matches the printed "approximately 16%". The printed "n = 10" would give 14.7 percent (derived). Because the arm cells and the percentage both point to 11, the printed "10" is treated as a text discrepancy and was not counted (see below).

## Falsification Checks & Alternative Explanations

The methods sentence quoted above is the methods quote for both clean checks. Alternative explanations for the matching counts were considered. The first is that the arm counts were rebuilt from a different denominator. The sex counts sum exactly to the printed arm sizes and to the printed sex totals, so no alternative denominator is indicated. The second is that the arm percentages were truncated. Truncation would give 14.2 for the control arm where the printed value is 14.3 (derived: 14.29), so the printed values are consistent with standard rounding. The third is that the sex counts were mis-transcribed. The sex counts match the arm totals and the text totals in every column, which makes a single transcription error unlikely to pass unnoticed.

## Limitations & Scope of Verdict

The verdict covers two contingency checks on the printed sex counts in Table 1 and the printed antihypertensive counts and percentages in the Results text. The verdict does not verify the mixed-model p-values, the least-squares means, the interaction tests cited in the text, the 95 percent confidence intervals in the text, the blood-pressure or lipoprotein results, the CONSORT diagram or the NCT registration. The Cohen's d recomputation above is reported for transparency and does not contribute to the verdict.

Discrepancies seen but not counted (each is a printed typo, a labelling problem or a cross-table mismatch with no matching check type):

1. Antihypertensive total. The text gives "Approximately 16% of subjects ( n = 10)", but the arm counts it gives (3, 4 and 4) sum to 11, and 11 of 68 is 16.2 percent. The 16 percent matches 11, not 10 (10 of 68 is 14.7 percent, derived). This is a single-number text typo contradicted by the arm cells, so it was not counted.
2. Sample-size arithmetic. The Methods state "19 participants/arm or 19x3 = 54 subjects". The product of 19 and 3 is 57 (derived). The next clause (five extra per arm, giving 24 per arm and 72 in total) agrees with the 72 randomized participants, so the "54" is treated as an arithmetic typo and was not counted.
3. VCAM superscripts. In Table 8, the barley post-intervention value (382.5) carries superscripts "a,b", which share the letter a with the control value (413.8, superscript a). The footnote states that different letters indicate significant differences, so the table labels barley as not different from control. The Results text states that barley significantly lowered VCAM (p = 0.0320), and the between-arm effect size for control versus barley in Table 9 has an interval of 0.195 to 1.415, which excludes zero. The labelling is internally inconsistent and was not counted.
4. Baseline blood pressure. Table 1 (baseline of the 68 completers) and Table 10 (pre-intervention values, same arm sizes) give different means for the same quantities. Systolic: control 115.5 versus 115.8, oat 119.3 versus 117.7, barley 109.5 versus 106.1. Diastolic: control 70.5 versus 71.0, oat 73.2 versus 73.1, barley 68.2 versus 66.3. The lipid baseline values in Table 1 agree with the pre-intervention values in Table 4. No taxonomy check type covers cross-table baseline agreement, so the mismatch is reported here and not counted.
5. Apolipoprotein B48, pre-intervention. Table 4 gives 0.109 for control and 0.666 and 0.686 for oat and barley, while the post-intervention values for all three arms are between 0.075 and 0.083. The pattern is not explained in the text. It may be a unit or entry issue, and it was not counted.
6. Methods wording. The Statistical Analysis section says Cohen's d was computed for "paired differences between outcome variables". The tables report between-arm comparisons at six weeks, and those are the values that reproduce. The wording and the tables do not describe the same comparison.
7. Table 3 arithmetic. The oat soluble fiber total (4.1) is 0.9 plus 3.1, which is 4.0 from the printed components. The rounding bounds of the components (3.9 to 4.1) include 4.1, so this is within rounding and is not a discrepancy.
8. Items not checkable from the bundle: the interaction p-values cited in the text (for example sex, p = 0.0064), the p-values for body weight and BMI, and the CONSORT arm-level flow in Figure 1.
