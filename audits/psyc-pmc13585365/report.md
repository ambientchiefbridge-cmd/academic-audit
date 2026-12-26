# Audit Report: Improving Cardiometabolic Health in Adolescent Girls With Elevated Anxiety: Web-Based Multisite, Pilot, and Feasibility Randomized Controlled Trial.

- Work ID: `psyc-pmc13585365`
- Track: `psych-behavior`
- DOI: `10.2196/82781`
- PMCID: `PMC13585365`
- Journal: JMIR cardio

## Target Work & Canonical Source Anchors

The target is a two-site pilot and feasibility randomized trial of web-based group interpersonal psychotherapy (IPT) and cognitive behavioral therapy (CBT) in girls aged 12 to 17 with elevated anxiety and above-average weight. The trial enrolled 40 of 47 eligible adolescents over seven months, randomized them into two arms of 20, and measured anxiety, eating behavior, blood pressure, lipids, HbA1c and fasting glucose at baseline, 12 weeks and one year. The audit used the JATS XML full text of the article, retrieved from PubMed Central, as the canonical source. The XML is recorded in the source anchor above with its SHA-256 hash. Tables 1 to 4 and the Figure 2 caption were read from that text. The figures themselves were not inspected, and the supplementary reporting checklist was not available in the cached source.

The primary result is feasibility: recruitment, retention and acceptability. The secondary results are within-arm changes from baseline in psychological, eating, anthropometric and cardiometabolic outcomes. Because the design has no between-arm inferential tests for those outcomes, the audit treated the Table 4 within-arm statistics as the object of verification.

## Audited Claims & Verbatim Quotes

Every check in the proof is anchored to a verbatim quote taken from the source through the quote tool. The Table 4 rows were anchored one by one, and each row's printed t statistic and degrees of freedom were quoted with the printed p value. The methods sentence describing the paired-samples t test was quoted once and attached to each t-row. The retention statistic in the Discussion was anchored to its sentence, and the CBT HbA1c count was anchored to the Table 2 cell and the Table 3 cell. The Figure 2 caption value of 3.44 with SD 0.18 was anchored to its caption text together with the sentence giving the 0 to 4 scale and the sample sizes.

The abstract's four 95% intervals (general anxiety, social anxiety, HbA1c and emotional eating) were checked against their Table 4 rows and match. The Table 1 categorical and continuous P values, the acceptability Mann-Whitney statistics and the Wilcoxon z values were recomputed by hand and are recorded in the examination inventory as explained rather than sealed.

## Deterministic Forensic Verification

Fifty Table 4 rows carry a printed t statistic with degrees of freedom. Each was run through the nhst kernel as a two-tailed test with the printed statistic, degrees of freedom, printed p value and its operator. Forty-eight rows reproduce at the printed precision, including the two rows printed as "<.001" and as "≥.99". Two rows do not. The HbA1c row at one year for IPT has t = -5.75 with 11 degrees of freedom, a two-tailed p of 0.00013, and a printed p of 0.001. The SBP row at 12 weeks for CBT has t = -0.90 with 19 degrees of freedom, a two-tailed p of 0.379 over the rounding range of t (0.377 to 0.382), and a printed p of .37. Both are sealed as minor drifts; neither printed p lies in the range the t statistic allows.

The Figure 2 caption prints t(32) = -2.45 with P = .01 for the homework-helpfulness ratings. The two-tailed p is 0.0199, which prints as .02. It is sealed as a minor drift. The caption does not state the tails, and a one-tailed p of 0.00997 would print as .01; the other t test in the same caption, t(32) = -2.12 with P = .04, reproduces only as two-tailed (0.0419), so the two values cannot both follow one convention.

In total 54 checks were sealed: the 50 Table 4 rows and four others. Forty-eight reproduce and six record a discrepancy.

The Discussion retention statistic, printed as a chi-square with 2 degrees of freedom equal to 1.3 and P = .55, was sealed as a minor drift. A 2x2 layout has one degree of freedom under the usual variants, so the printed df is itself inconsistent with the table shape. The printed statistic gives P = .522, while the counts (19 of 20 and 18 of 20) give a Pearson statistic of 0.36 and P = .548, which matches the printed P. The Methods do not name a chi-square test, so this discrepancy rests on the printed df and the table layout.

The CBT HbA1c count at 12 weeks was sealed as a claim-consistency mismatch. Table 2 prints 6 of 20 missing for this cell, which implies 14 complete cases. Table 3 prints n = 16 for the same arm and interval. The four other CBT 12-week rows in Table 3 print n = 16 with 4 missing, so the mismatch is confined to this cell. The column reading used to assign this cell is an inference from the table layout and is listed under limitations.

The Figure 2 IPT likely-to-participate mean of 3.44 with SD 0.18 (n = 16) was sealed as arithmetic impossibility. For sixteen whole-number ratings from 0 to 4 with sum 55, the smallest attainable sample SD is 0.512, found by enumerating count vectors. Assuming two, three or four items per score does not make 0.18 feasible.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the HbA1c row, two benign readings were tested. Reading the printed 0.001 as an upper bound (p below .001) is consistent with the statistic, so the discrepancy lies in how that printed value is written. A one-tailed test gives p = 0.00006, which still does not round to .001. For the SBP row, the one-tailed p of about 0.19 does not match either, and the degrees of freedom would have to be far from 19 to produce .37. If -0.90 is a Wilcoxon Z printed in the t column, its two-tailed p is 0.368, which prints as .37; the row prints 19 degrees of freedom, so that reading would mean a mislabeled statistic. Neither row's discrepancy changes a decision at alpha 0.05.

For the retention statistic, the printed chi-square of 1.3 on 2 degrees of freedom would give P = .52. The counts instead yield P = .55 with 1 degree of freedom. The sensitivity is therefore to the printed statistic, not to the reported counts, which are internally consistent.

For the CBT HbA1c cell, the two readings differ in the missing-data percentage. If the complete-case n of 16 is right, the missing share is 4 of 20 (20%) rather than 6 of 20 (30%). If 6 missing is right, the complete-case n should be 14. The abstract's "up to 30%" phrase for phlebotomy missingness is consistent with the 6-of-20 reading, so the discrepancy bears on the n in Table 3, not on the reported missingness.

For the SD of 0.18, no reading of the printed mean and rating scale rescues the value. The printed mean of 3.44 is attainable for sixteen integer ratings, so the mean is not the problem; the spread is. The caption's IPT SD for the homework item is 0.81, and a transposed 0.81 would be attainable here, but the paper does not say so.

## Falsification Checks & Alternative Explanations

Each sealed discrepancy was tested against an alternative explanation before sealing. For the HbA1c row, the printed p was read as an upper bound, and the one-tailed reading was tested; both were recorded in the counterfactual field. For the retention statistic, Yates, Fisher and likelihood-ratio variants were tested and none reproduces the printed 1.3 with df 2; the Pearson df-1 reading reproduces P but not the printed statistic. For the CBT HbA1c cell, the sibling CBT 12-week rows were used to rule out a column-wide offset, and the 30% figure in the text was used to rule out a single transcription error. For the SD, two, three and four items per score were tested.

Several items were left unsealed because the test variant or tail is not stated. The two Figure 2 t statistics were not compared with the printed group means and SDs, because no kernel mode reproduces a two-sample t from summary statistics. The Methods also say Mann-Whitney U tests were used for the acceptability ratings, which conflicts with the caption's t statistics. The SBP rows at 12 weeks print a positive mean change with a negative t statistic, a sign conflict the kernel does not test. The IPT SBP row has no printed interval, so its sign was not checked against any bound. The effect sizes r for the loss-of-control and BMI percentile Wilcoxon rows do not follow Z over the square root of any stated N. The BH value for loss of control at one year in the eating family depends on the exact or asymptotic Wilcoxon P method, which is not stated. The HbA1c one-year upper confidence limit (-0.23) lies outside rounding of the printed mean change and t, but inside the kernel's 0.03 interval tolerance, so it is reported and not sealed.

## Limitations & Scope of Verdict

The verdict is limited to internal arithmetic. It does not assess the trial design, the randomization, the choice of outcomes, the measurement instruments or the clinical interpretation. The within-arm change statistics were verified against their own printed values; no between-arm analysis was verified, because the paper reports none in a form that could be tested.

Two readings were inferred rather than printed. The column order of Table 2 and Table 3 was read so that the CBT 12-week HbA1c cell corresponds to the quoted entries. If the layout is different, the flow mismatch may be a misreading, and the sealed check should be reread against the table image. The Table 4 rows were matched to their printed labels by position, and the one-year HbA1c row was checked both against its own values and against the abstract.

The supplement was not available, so its CONSORT checklist claims are recorded as unavailable. The figures were not inspected beyond the caption text. Protocol adherence above 96% and the abstract's acceptability means were not checked against a source table. The six sealed findings are three minor drifts for t statistics (two Table 4 rows and the Figure 2 homework comparison), one minor chi-square drift, one table-arithmetic mismatch and one impossible SD. None of them alters the feasibility conclusions as stated, though the CBT 12-week count affects a reported missingness share.
