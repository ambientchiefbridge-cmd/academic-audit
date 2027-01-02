# Audit Report: Development and Initial Validation of the Duke Misophonia Questionnaire.

- Work ID: `psyc-pmc8511674`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2021.709928`
- PMCID: `PMC8511674`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The audited article is a validation study of the Duke Misophonia Questionnaire (DMQ). It reports item reduction for several subscales, item response theory (IRT) fits for each subscale, and a final instrument of 86 items. The canonical source is the PMC JATS XML for PMC8511674 (`pmc_pmc8511674`, SHA-256 as recorded in the source snapshot). The analysed sample is 424 participants. The Methods state that 800 individuals were recruited and that 424 of them (53%) passed the data integrity checks. Of the 424, 357 fall in the sub-clinical group (MQ severity score below 7) and 67 in the clinical group (score of 7 or above); 357 + 67 = 424.

The automated precheck recorded five tables, two figures, no retracted references and no non-positive-definite correlation matrices. Supplementary Table 1, which lists the initial item pools, and the figure images were not downloaded, so item-level content of the initial pools was not examined. Every check below uses only values printed in the article body or in Table 1 through Table 3.

## Audited Claims & Verbatim Quotes

The audited claims are of four kinds. The first is the count and percentage structure of Table 1. Nine categorical blocks in the psychometric column are each stated against N = 424, for example the sex block, where the printed counts are 231 and 193. The second is the sample-count statements in the text: the Methods sentence that a final sample of 424 participants (53%) was retained, the Results sentence "Sixty-seven participants (15.8%)" for the clinical group, the text n = 35 for the not-bothered row of Table 2, and the statement that 84.20% of participants scored in the 0 to 6 range.

The third kind is the four chi-square fit statistics printed with their p values in the Results, for example "C2(5) = 7.84, p = 0.165" for the physical response model, "C2(5) = 9.24, p = 0.100" for the coping-after model, "C2(23) = 30.1, p = 0.148" for the cognitive bifactor model, and "C2(25) = 50.7, p = 0.002" for the coping-during bifactor model.

The fourth kind is the item-count statements for two subscales. The abstract lists "Affective Responses (5 items)" and "Physiological Responses (8 items)". The affect subsection of the Results describes "an eight-item affect scale (five Anger/Disgust items, three Anxiety items)", and the physical response subsection describes "a reduced set of five items". The composite Symptoms subscale is described as containing 23 items.

## Deterministic Forensic Verification

Nine contingency checks reproduce Table 1. For each block, the printed counts were summed against the denominator 424, and each printed percentage was recomputed as round-half-up of count times 100 divided by 424, at the printed number of decimals. Every block sums to 424, and every printed percentage reproduces.

Four text checks and one partition check use the same denominator. The 424 final sample is 53% of 800 (424 / 800 = 53.0). Sixty-seven of 424 is 15.8% (67 / 424 = 15.80). The text n = 35 is 8.3% of 424 (35 / 424 = 8.25, rounded to 8.3). The 84.20% figure is 357 of 424 (357 / 424 = 84.20). The partition check requires 357 + 67 = 424, which holds.

Four nhst checks recompute each chi-square p value from the printed statistic and degrees of freedom, with the printed statistic allowed a rounding band of half the last printed digit. The p value for C2(5) = 7.84 lies in the band 0.16499 to 0.16557, which contains the printed 0.165. The value for C2(5) = 9.24 lies in 0.09968 to 0.10005, which contains the printed 0.100. The value for C2(23) = 30.1 lies in 0.14514 to 0.14797, which contains the printed 0.148. The value for C2(25) = 50.7 lies in 0.00172 to 0.00177, which contains the printed 0.002.

The abstract's subscale counts (affective 5, physiological 8, cognitive 10) sum to 23, which matches the composite total of 23 stated in the Results. The Results describe the final affect subscale as an eight-item scale and the physical response subscale as a five-item set, which is the reverse of the abstract's labels for those two subscales. The kernel's matched mode requires the literal digits to appear in the quoted text, and the Results state these sizes in words, so no matched check could be recorded. This discrepancy is therefore reported here and not sealed as a finding. The Results' composite breakdown agrees with those sizes: five Anger/Disgust items all come from the affect scale, and the 12-item Anxiety/Panic cluster is made of three affect, five physical and four cognitive items.

The overall verdict is REPRODUCED_CLEAN. No kernel check confirmed a defect, and the item-count discrepancy is noted as an unsealed observation.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the item-count discrepancy, the counterfactual is a label swap. If the abstract's affective and physiological counts were 8 and 5 respectively, as the Results state, the two passages would agree, and no other value in the paper would change. The composite total of 23 holds under either assignment (5 + 8 + 10 = 23 and 8 + 5 + 10 = 23), so the arithmetic of the composite cannot by itself decide which label is correct. The item-level Results text, which names five Anger/Disgust and three Anxiety affect items and a five-item physical set, is the more specific statement.

For the chi-square checks, the sensitivity to rounding is small. For C2(5) = 7.84, moving the statistic across its rounding band of plus or minus 0.005 moves the p value across a range of about 0.0006 (0.16499 to 0.16557). The printed p of 0.165 lies inside that range, so no rounding adjustment of the statistic is needed. The same holds for the other three statistics.

## Falsification Checks & Alternative Explanations

The first alternative for the item-count mismatch is that the abstract and the Methods subscale list describe an earlier item set. The later paragraph describing the final 86-item instrument gives the same 5 and 8 values as the abstract, and the Results paragraphs for the affective and physical subsections describe the same final sets, so the text does not support an earlier-set reading. The second alternative is that the Results label the two subscales in the opposite order. That reading is the one the composite breakdown supports, which is why the discrepancy is described as a label swap rather than a count error.

The third alternative concerns the 84.20% figure. The text says clinical ranges were derived from percentile cut-points in the current sample, and it ties the 0 to 6 range to minimal-to-mild sensitivity. The sub-clinical definition (score below 7) covers the same range, and 357 of 424 is 84.20%, so the percentage and the sub-clinical count describe the same group. For the Table 1 blocks, the alternative denominator 800 was considered: the block sums equal 424 and not 800, and the printed percentages reproduce against 424, so the cohort of 424 is the denominator the paper uses throughout the psychometric table.

## Limitations & Scope of Verdict

The verdict covers arithmetic and internal consistency of the article body and its tables: the Table 1 blocks, the sample-count sentences, four chi-square p values, and the item counts stated in the abstract and Results. Twelve further chi-square statements with printed p < 0.001 were checked by hand, and each printed statistic and degrees of freedom give a survival probability below 0.001. Those statements are not recorded as kernel checks. The interview-sufferer and family columns of Table 1 (n = 10 each) sum to 10 in every block, and Table 3 percentages sum to 100.0; both were checked by hand only.

Table 2 prints percentages without counts, so each value was checked only against a denominator of 424 or less. No kernel mode tests percentages without counts. The correlation ranges stated in the Results text for Tables 4 and 5 agree with the printed tables, but these were compared by hand. Supplementary Table 1 and the figure images were not examined, so the verdict says nothing about the content of the initial item pools or the item-level IRT parameters. The item-count discrepancy between the abstract and the Results is reported but not sealed, for the reason given in the deterministic section. The verdict does not judge whether the instrument is valid or whether its scoring is appropriate. It reports only what the printed numbers support and where they disagree with each other.
