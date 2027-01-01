# Neural mechanisms for selectively tuning in to the target speaker in a naturalistic noisy situation

## Target Work & Canonical Source Anchors

This report covers Dai et al., "Neural mechanisms for selectively tuning in to the target speaker in a naturalistic noisy situation", Nature Communications (2018), DOI 10.1038/s41467-018-04819-z, PMC6008393. The canonical source is the PMC JATS full-text XML for this article. The reviewed content is the Results text, the Methods text, the one table (Table 1, prediction accuracy) and the figure captions. The supplementary information was not downloaded.

The study recorded fNIRS hyperscanning from 63 adults in 21 three-person groups, one listener and two speakers per group, in face-to-face and back-to-back conditions. Channel-level coherence was compared between listener and attended speaker (LA pairs) and listener and unattended speaker (LU pairs). The Methods state two-tailed tests, FDR correction across channel combinations for the pairwise comparisons, and an uncorrected threshold of P < 0.0005 for the brain-to-speech analysis.

The verification uses the printed t, F and r statistics in the Results text, their printed degrees of freedom, and the Table 1 percentages. Every check binds its statistic, degrees of freedom and printed p-value to a verbatim quotation from the JATS source.

## Audited Claims & Verbatim Quotes

The central claim is that interpersonal neural synchronization at the left temporal-parietal junction (TPJ-TPJ, CH3-CH3) is higher for LA pairs than for LU pairs. The text reports this for the face-to-face condition with t(20) = 4.049 and for the back-to-back condition with t(20) = 3.756, the second printed as "P < 0.001, two-tailed". The omnibus ANOVA reports F(1, 20) = 42.097 for the LA versus LU main effect.

The second claim is that brain-to-speech synchronization at left sensorimotor and auditory channels (CH5, CH8 to CH10) is significant in the listener and does not overlap with TPJ-TPJ synchronization. The text prints, for example, "CH5: t (14) = 4.425, P = 0.00049, two-tailed" and "CH9: t (14) = 4.862, P = 0.00021, two-tailed". A third claim is that INS at TPJ-TPJ correlates with communication quality, printed as "Pearson correlation, r = 0.634, P = 0.002".

The Table 1 caption is "Prediction accuracy of the speakers' identity based on the increase of INS". The text gives "averaged accuracy reached 83% for the LA pairs and 90% for the LU pairs (total accuracy = 87%)".

Each sealed check carries its verbatim source quotation in its source_locator field, taken from the JATS source by the desk quote tool.

## Deterministic Forensic Verification

The nhst kernel was run on 19 printed t and F statistics from the Results and Methods text. 10 reproduce at the printed degrees of freedom, 8 have p-values that do not, and one has an error df that does not fit the stated sample. All 19 rows are sealed: the 10 passing rows as REPRODUCED_CLEAN and the 9 failing rows as findings. The passing-row cap of ten per check type is reached. The rows that reproduce are the five t(20) values printed as "P < 0.001" (4.049, 3.878, 4.126, 3.855, 4.056), the two ANCOVA F(1, 15) values (7.056 and 5.588), the omnibus F(1, 20) = 42.097, and the back-to-back brain-to-speech t(14) values at CH5 (4.618) and CH1 (4.569).

The 8 failing p-value rows are as follows, each sealed as a finding. Three rows cross the paper's own P < 0.0005 threshold when recomputed at the printed df of 14: the face-to-face CH5 value (printed 0.00049, recomputed 0.000576), the face-to-face CH8 value (printed 0.00047, recomputed 0.000549) and the face-to-face speaker CH4 value (printed 0.00049, recomputed 0.000593). These carry tier2 severity. Three further brain-to-speech rows differ from their printed p-values at the fourth or fifth decimal (CH9, CH10, and the back-to-back speaker CH4 value), and two P < 0.001 claims in the TPJ results do not hold at the printed df: t(20) = 3.756 gives two-tailed p = 0.001244, and t(20) = 3.314 gives p = 0.003463. The ninth failing row is the age comparison, F(2, 62) = 1.639, P = 0.203. Its p-value reproduces (0.20247 at the printed df, within rounding), but 63 participants in three roles give an error df of 60, and the printed 62 would imply 65 participants. It is sealed as a degrees-of-freedom mismatch.

The Kruskal-Wallis statistics in the Methods (five chi-square values with df = 5) were recomputed by hand with scipy. All five reproduce at three decimals: 0.5415 (printed 0.542), 0.9709 (0.971), 0.3512 (0.351), 0.0748 (0.075) and 0.4220 (0.422). They are not sealed because the ten-row passing cap was reached for this check type.

Table 1 was tested by hand as percentages. It has twelve cells. Eight reproduce exactly with 21 pairs per class: 95, 95, 95, 76, 83, 71, 86 and 79 at the printed rounding. The four cells printed as 91 (face-to-face multi-speaker LU, back-to-back single-speaker LA, LU and total) do not reproduce with 21 pairs per class, because 19/21 = 90.48 rounds to 90. Under the denominator test, 10/11 = 90.9 is the only value with denominator 21 or less that rounds to 91, and no single smaller n fits every value of the block. These four cells are therefore listed here and left unsealed. Their printed values are not treated as findings.

The text averages were recomputed from the four Table 1 cells of each row. LA gives 83.25 (printed 83), total gives 87.00 (printed 87), and LU gives 90.75. If the four cells printed as 91 were instead 90 (19/21), the LU mean would be 90.48, which matches the text's 90%; this suggests the 91 cells may be a transcription or rounding slip, but the paper does not state it, so the cells are not sealed. With half-unit rounding on each cell the LU mean lies between 90.25 and 91.25, and the printed 90 requires a value below 90.5, so the claim is consistent within rounding and is not a finding.

The leads tool reported zero count or percentage leads and zero estimate-versus-CI leads. No lead was sealed on that basis.

## Counterfactual Mechanism & Sensitivity Analysis

The counterfactual analysis takes the printed statistics and asks whether another reading of the printed degrees of freedom or tails reproduces the printed p-values. For the face-to-face brain-to-speech rows, the printed p-values reproduce at df = 15 (CH5 0.00049, CH8 0.00047, CH9 0.00021, CH10 0.00019 at five decimals), while the text prints df = 14. The back-to-back rows reproduce at df = 14. The speaker rows reproduce at neither df. The discrepancy is therefore not a rounding effect, and the printed df is inconsistent with the printed p-values for the face-to-face rows. Because the text prints df = 14 and the sample size is not stated for these tests, the rows are sealed as discrepancies rather than cleared. The paper does not state which df it used.

For the decision-relevant rows, the paper's stated uncorrected threshold is P < 0.0005. At df = 14, the recomputed values 0.000576 (CH5), 0.000549 (CH8) and 0.000593 (speaker CH4) fall above it. At df = 15 the CH5 and CH8 values fall below it. Under either reading the CH9 and CH10 rows remain significant. The headline claim about TPJ-TPJ synchronization does not depend on these rows.

The TPJ P < 0.001 claims are tested under the alternatives the paper does not rule out. A one-tailed reading would give p = 0.000622 for t(20) = 3.756 and p = 0.001732 for t(20) = 3.314, but the text states "two-tailed" for both. A false-discovery-rate adjusted p is never smaller than the raw p, so FDR correction cannot move 0.001244 below 0.001. The 21-group sample gives df = 20, which the text supports, so no df alternative is available for these rows.

For the age comparison, df = 60 (63 participants in three roles, minus three) gives p = 0.20275, and the printed df of 62 gives 0.20247. Both are consistent with the printed 0.203, so the sealed discrepancy concerns the df only. Restoring the excluded group would give 66 participants and df 63, and a repeated-measures test on 21 groups would give an error df of 40, so neither reading yields 62. No choice changes a significance decision.

The brain-to-speech and ANCOVA results report df values (14 for t and 15 for F) that do not match the stated 21 groups. The text does not state the number of pairs entering those analyses. This is an unexplained sample size, not a kernel failure, and it is listed as unsealed.

![Mechanism diagram](diagrams/mechanism.svg)

## Falsification Checks & Alternative Explanations

Each sealed check records the methods quotation that states its tail and threshold. The uncorrected P < 0.0005 statement and the two-tailed statement are quoted for the brain-to-speech rows. The FDR and two-tailed statement is quoted for the TPJ rows. The ANCOVA methods quotation states that the brain-to-speech INS values were used as covariates. The age comparison quotation records that the three roles do not differ in age.

Alternative explanations considered for the discrepant rows were: a one-tailed test (excluded by the text), a different degrees-of-freedom convention (df 15 reproduces the face-to-face rows but is not printed), FDR adjustment (cannot lower a p-value), and a typographical error in the printed df (consistent with the face-to-face pattern but not confirmed by the authors). None of these is established by the paper itself, so each row is sealed as a discrepancy with the counterfactual stated in its proof entry.

The listener spoke continuously in about 10% and 11% of the 280 s, according to the Results. Because no count is printed, that percentage cannot be tested and is not sealed. The interrater reliabilities (ICC values) and Cronbach alpha are not recomputable from printed data. The permutation test (1000 runs) prints no statistic, so it is not sealed. The Mann-Whitney comparisons of speaker behaviour and the speaking-rate t tests print no statistics and are untested.

The correlation r = 0.634 with P = 0.002 reproduces at n = 21 groups (p = 0.00203, which rounds to 0.002). The number of observations entering that correlation is not printed. The check is therefore explained but not sealed, because the nhst r-test needs a bound degrees of freedom.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED because nine printed statistics fail their kernel checks. None of the nine reverses the paper's central TPJ-TPJ result. Three of the failing rows would fall below the paper's own P < 0.0005 threshold at the printed df, and the verdict does not assume that the authors' analysis used any other df.

The verification covers the JATS XML text, the Results statistics and Table 1. It does not cover the supplementary information, the raw fNIRS data, the wavelet coherence code, or the figure panels. The data are available from the corresponding author on request and were not retrieved. The code is available on request and was not retrieved.

Table 1 percentages cannot be fully tested without counts. The four 91 percent cells are listed, not sealed, and a reader with the raw classification output could settle them.

Rows run: 19 nhst kernel rows, of which 10 reproduce and 9 fail. Sealed: 19 checks. Unsealed by hand or explained: five chi-square rows, the Pearson correlation, four Table 1 cells, and the unstated pair count for the brain-to-speech analyses. Nothing in this report is a prediction about the authors' intent; each statement describes printed numbers and their recomputation.
