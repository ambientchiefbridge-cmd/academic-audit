# Audit Report: Emotional and Behavioral Changes in Preschool Firstborn Children During Transition to Siblinghood: A Mixed Methods Study

- Work ID: `educ-pmc10246780`
- Track: `education-policy`
- DOI: `10.2147/prbm.s411729`
- PMCID: `PMC10246780`
- Journal: Psychology research and behavior management

## Target Work & Canonical Source Anchors

- `pmc_pmc10246780` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10246780&retmode=xml` (SHA-256: `cab8c5ec5f1bf6e12818e9d6f6d6c59b015c3922233cb2b6ca115dd98869b2bb`)

The target is a 2023 mixed-methods report in Psychology Research and Behavior Management (PMC10246780). It follows 97 firstborn children recruited in obstetric clinics in Chongqing during the third trimester of the mother's second pregnancy, with follow-up surveys at 2 and 12 months after the second child's birth. The printed Participants section gives 72 children (74.23%) followed at 2 months, 60 (61.86%) at 12 months and 35 (36.08%) at both times. The audit covers the printed counts and percentages in Table 1 (characteristics at baseline and at the two follow-ups), Table 2 (latent class fit statistics, read but not recomputed) and Table 3 (characteristics of three change-score groups of 41, 43 and 13 children). The canonical source is the JATS XML listed above. Figure images, the supplementary interview tables, and the underlying survey data were not retrieved, so statements about figures are limited to their printed legends.

## Audited Claims & Verbatim Quotes

The audit sealed 19 kernel checks: 7 findings and 12 passes. Each sealed check carries its verbatim source passage from the article text or from the flattened table text. Six findings are rows in Table 1 and Table 3 whose printed percentages do not follow from their printed counts over the printed column N. Examples are the baseline father-child moderate cell printed as 33.99 (32 of 97 gives 32.99, derived) and the Group 2 non-democratic paternal cell printed as 27.21 (16 of 43 gives 37.21, derived). The seventh finding is the Table 3 p value for parental relationship, printed as 0.168. The printed statistic of 3.677 reproduces from the counts, and its chi-square p is 0.159 (derived).

The 12 passes cover the chi-square tests for gender, temperament, mother-child relationship and household income in Table 1, the temperament percentages in Table 1, the family atmosphere percentages in Table 3, the participant sums for the Table 3 groups and the Table 1 temperament counts at each time point, and the two weighted-mean checks that link the Table 1 baseline ages to the Table 3 group means.

Several values were examined and are unsealed, for these reasons:

- Eight gender and income rows (Table 1 and Table 3) do not reproduce on the printed column N. They reproduce on block totals of 96, 71, 59 or 42 children (derived). The Results text explains this: "One gender information is missing, and one participant did not report annual household income".
- The Table 3 p values for paternal parenting (0.081) and mother-child relationship (0.240) match neither the chi-square p nor the exact Fisher p. Both match an exact p for the Pearson statistic (0.0809 and 0.2404, derived), a version the paper does not name.
- The printed mother-child statistic in Table 3, 2.699, matches neither the Pearson chi-square (2.966, derived) nor the Fisher-Freeman-Halton statistic (3.168, derived). The kernel does not test a printed statistic against counts.
- The two Table 1 age F values reproduce their printed p values, but the df are not printed, and recomputation from the printed means and SDs gives the two F values in the reverse order.
- Table 2, the repeated-measures significance values in the Figure 2 legend, and the Discussion figures have no printed test statistics or counts that the kernel can use.

## Deterministic Forensic Verification

Percentages were recomputed for every printed row: 50 rows and 150 cells across Tables 1 and 3, each divided by the printed column N and compared at the printed two decimals. In total 14 rows (22 cells) miss on the printed N. Eight of those rows (14 cells) are the gender and income rows explained by the disclosed missing values. The other six rows (8 cells) are sealed:

- Table 1, mother-child relationship, good: 59 of 72 is 81.94% (printed 84.00) and 49 of 60 is 81.67% (printed 83.78).
- Table 1, mother-child relationship, moderate: 13 of 72 is 18.06% (printed 16.00) and 11 of 60 is 18.33% (printed 16.22).
- Table 1, father-child relationship, moderate, baseline: 32 of 97 is 32.99% (printed 33.99).
- Table 3, father-child relationship, Group 2: 25 of 43 is 58.14% (printed 58.12) and 18 of 43 is 41.86% (printed 41.88). These are two rows.
- Table 3, paternal parenting, non-democratic, Group 2: 16 of 43 is 37.21% (printed 27.21).

All recomputed percentages above are derived. Tests were recomputed for 24 two-row and three-row tables, 12 per table. Of the 24 printed p values, 14 match the Pearson chi-square, 7 match the exact Fisher test, 2 match an exact p for the Pearson statistic, and 1 (parental relationship) matches none of these. Of the 24 printed statistics, 17 equal the Pearson chi-square. Six more equal the Fisher-Freeman-Halton statistic that accompanies the exact test, and one (2.699) matches neither. The exact values were derived by enumeration, since the kernel does not compute Fisher beyond 2 x 2. Four age F tests reproduce their printed p values at the df implied by the printed sample sizes.

Each sealed finding carries the kernel verdict CONTINGENCY_MARGIN_IMPOSSIBILITY. None of the seven changes significance at alpha 0.05. The inventory lists 56 items examined: 19 are linked to sealed checks (7 discrepancies and 12 passes) and the rest are marked explained or inconclusive with a reason.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The six percentage findings have different patterns. Replacing the baseline father-child moderate cell 33.99 with the derived 32.99 makes that block sum to 100.00 with the good row, where the printed values sum to 101.00. Replacing the Group 2 non-democratic paternal cell 27.21 with 37.21 makes the two printed Group 2 paternal percentages sum to 100.00. Each of these is a change of one digit.

The mother-child percentages at the two follow-ups are a different case. The printed pairs (84.00 and 16.00; 83.78 and 16.22) sum to 100 within each column, yet neither pair matches the printed counts of 59 and 13 out of 72 or 49 and 11 out of 60. The pairs equal 63 and 12 of 75 and 62 and 12 of 74 (derived), totals larger than the printed follow-up samples. The paper does not say where they come from. The printed chi-square of 0.018 and p of 0.991 reproduce from the printed counts, so the counts are supported and the percentages are not.

The Table 3 father-child cells miss by 0.02 percentage points, which is outside the half-unit rounding tolerance of 0.005 but has no practical effect.

For the parental relationship p value, the candidate tests give 0.159 (chi-square), 0.166 (exact p for the Pearson statistic) and 0.173 (exact Fisher), all derived. The printed 0.168 equals none of them at three decimals. Every candidate is above 0.05, so the reading of the row does not change.

## Falsification Checks & Alternative Explanations

Missing data was tested first. The Results text discloses one missing gender value and one missing income value. That accounts for the gender and income rows: their counts sum to one fewer child than the column N in the affected columns, and their percentages reproduce on those sums. It does not account for the six sealed rows. The paper reports no missing values for the mother-child, father-child or paternal parenting items, and the counts in those blocks add to the printed N in every column.

The choice of test was checked next. The footnote says "The chi-square test was used for constituent ratio comparison, and if the theoretical frequency of cells is less than 5, Fisher exact test is used." For parental relationship the smallest expected count is 5.90 (derived), so the footnote points to the chi-square test and a p of 0.159. The exact Fisher p does not give 0.168 either. A simulated (Monte Carlo) exact p could vary in the third decimal, but the paper does not mention simulation, and the other exact p values in the table match full enumeration.

The footnote rule does not describe every row. The Table 3 gender p of 0.501 is an exact p although the smallest expected count is 6.09 (derived), and the family atmosphere and maternal parenting p values are chi-square p values although an expected count is below 5. These values reproduce with a test the paper names, so they are not findings.

The age F tests were checked for a df alternative. The printed p values match F at df (2, 226) for Table 1 and at df (2, 94) for Table 3, which are the independent-groups df. Table 3 agrees with recomputation from the printed means and SDs within rounding. The two Table 1 values match each other's recomputed values, which is what swapping the two F rows would produce; the paper does not say whether that happened.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on the basis of 7 sealed kernel failures: six rows of printed percentages in Tables 1 and 3 and one p value in Table 3. It covers only the printed values and the flattened table text. It does not cover Figure images, supplementary tables, the interview data, or the raw survey data. The repeated-measures significance tests described in the Results and in the Figure 2 legends could not be recomputed, nor could the growth-trajectory analysis. The Table 3 groups total 97 children, but only 35 children are described as followed up at both times, and the paper does not say how children with one follow-up were assigned to trajectory groups. That gap is reported as inconclusive rather than as a discrepancy. Table 2 fit statistics were read but not recomputed. None of the sealed discrepancies changes a significance decision in any comparison the kernel could test, and the audit makes no claim about whether the headline conclusions about emotional and behavioral problems are correct.
