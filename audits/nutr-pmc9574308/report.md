# Parental COVID-19 Vaccine Hesitancy in the United States

## Target Work & Canonical Source Anchors

The target is "Parental COVID-19 Vaccine Hesitancy in the United States", published in Public Health Reports in 2022 (DOI 10.1177/00333549221114346, PMC9574308). The full text was retrieved from PubMed Central as structured XML. The survey covered 637 parents. The paper classifies 184 of them (28.9%) as hesitant about vaccinating their child against COVID-19, and 453 as not hesitant. Four tables are present in the XML: Table 1 (univariate associations with hesitancy), Table 2 (multivariable odds ratios), Table 3 (reasons among the 184 hesitant parents) and Table 4 (reasons among the 453 not-hesitant parents). Figure images were not analyzed. The supplementary material was not retrieved.

## Audited Claims & Verbatim Quotes

Seven claim groups were tested with the deterministic kernel. The first is the Table 3 reason table, which gives twelve counts with percentages over the base of 184; its footnote says that the percentages sum to more than 100% because respondents could select several reasons. The second is the Table 4 reason table over the base of 453. The third is the headline proportions in the Results text: 184 of 637 hesitant (28.9%), 156 hesitant for themselves (24.5%), 481 intending to vaccinate themselves (75.5%), and the unsure, probably-not and definitely-not groups (13.7%, 7.1% and 8.2%). The fourth and fifth are two education figures in the univariate associations paragraph, which read "(graduate degree; 48.3% vs 18.0%)" in the context of the least and most educated groups. The sixth is the income sentence in the Results, "More than half (333 of 626, 52.1%) of respondents had a total annual household income of ≥$100 000". The seventh is the 28 hesitancy percentages in Table 1 against their printed group sizes, including the row "≥120 000 234 18.0 (13.5-23.4)".

## Deterministic Forensic Verification

Check chk-1 (contingency, percentages over 184) reproduced eleven of twelve printed percentages at one decimal. The row for the reason "the vaccine would probably be ineffective for children" prints a count of 12 and a percentage of 9.2%. Twelve of 184 is 6.5%. A percentage of 9.2% corresponds to 17 of 184. The verdict is CONTINGENCY_MARGIN_IMPOSSIBILITY.

Check chk-2 (contingency, percentages over 453) reproduced all nine printed percentages in Table 4. Check chk-3 (contingency, the text proportions over 637 with the 184 and 453 split) reproduced all six printed percentages and the row total of 637. Both are REPRODUCED_CLEAN.

Check chk-4 (matched claim) compares the text figure of 48.3% for the least educated group with the Table 1 figure of 55.9% for the same group, holding endpoint, arm, time, population, adjustment, scale and unit fixed. Check chk-5 compares the text figure of 18.0% for the graduate-degree group with the Table 1 figure of 17.6%. Both return CLAIM_CONSISTENCY_MISMATCH.

Check chk-6 (contingency) tests the income sentence. 333 of 626 is 53.19%, which prints as 53.2, not 52.1. The Table 1 income rows give the same count and base, and footnote g explains the base: 11 respondents gave no income. On all 637 respondents the share would be 52.3%, so a different base does not explain the value. The verdict is CONTINGENCY_MARGIN_IMPOSSIBILITY.

Check chk-7 (GRIM) tests the highest income row of Table 1. A share of 234 parents must be a whole number over 234; 42 gives 17.949%, which prints as 17.9, and 43 gives 18.4%. The printed 18.0 is not reachable. The miss is 0.051 points against an allowance of 0.05, so it is sealed at tier 3, minor rounding. The other 27 percentages in Table 1 passed the same test and are not sealed.

Hand checks were run but not sealed. The Wilson 95% interval for 184 of 637 is 25.5% to 32.5%, which matches the printed interval. The Wilson interval for 12 of 184 is 3.8% to 11.1%, while the Wilson interval for 17 of 184 is 5.9% to 14.3%; the printed interval of 5.8% to 14.4% fits 17. The Table 3 rows are otherwise in descending order of count (104, 103, 52, 46, 39, 39, 39), and the next row prints 13, so the sequence fits 17 and not 12. In Table 1, the implied hesitant counts (percentage times row total, rounded) sum to 184 for the variables that cover all respondents, including the four education rows (33, 50, 49 and 52, summing to 184). The income rows cover 626 respondents and sum to 178. All 19 odds ratios in Table 2 sit at the log-scale midpoint of their intervals within rounding, and the printed z and P values agree. Two printed interval limits do not fit the Wilson method that the other intervals follow: 87.3% of 481 is printed with a lower limit of 82.0% (Wilson 84.0%), and 26.9% of 565 with an upper limit of 30.1% (Wilson 30.7%). The paper does not name its interval method and no kernel mode tests a single-percentage interval, so these two are listed and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

If the count of 12 is a transcription error and the true count is 17, the percentage, the interval and the row order all agree, and the discrepancy is confined to one row. If the percentage of 9.2% is the error, the true value would be 6.5%, and the interval and the row order would also have to be wrong, which requires three printed values to be wrong together. A base other than 184 would have to be 130 to give 9.2% (12 of 130 is 9.2%), and no base of 130 appears in the paper.

For the education sentence, the 48.3% and 18.0% figures are exactly the printed Table 1 values for the lowest income group (under $40,000) and the highest income group (at least $120,000). Using 48.3% for the least educated group would make the four education rows total 179 or 180 hesitant parents, not 184. Using 18.0% for the graduate-degree group would make the total 185. The printed 55.9% and 17.6% are the only values in the table that make the education rows total 184. The most likely explanation is that the sentence repeated the income figures. None of these discrepancies changes the headline figure of 184 of 637 (28.9%).

## Falsification Checks & Alternative Explanations

For the Table 3 mismatch, the alternatives are a wrong count, a wrong percentage, or a different base. The footnote states that the percentages come from respondents who could select several reasons, but it does not give a different base, and 184 is the stated base in the table caption. For the education sentence, the alternative is that the Table 1 education values are wrong. The education rows sum to 184 with the printed values, while the text values would not, so that alternative fails. The alternative that the income figures were reused is the one the arithmetic supports, but the paper does not say so, and the verdict makes no claim about intent.

Table 4 and most text percentages reproduced, which argues against a systematic rounding or denominator problem elsewhere in the paper. The sealed checks for Table 4 and the text percentages all used the printed denominators, so they cannot detect an error in a printed denominator that happens to be consistent with its percentage.

![Mechanism diagram](diagrams/mechanism.svg)

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED because five sealed checks failed: the Table 3 percentage row, the two education claims, the income sentence and one Table 1 percentage. The discrepancies are internal to the printed paper and were tested only against its own tables and text. Table 1 cell counts of hesitant parents are not printed, so the Table 1 percentages were tested only for whether a whole number of parents can give them. The logistic regression in Table 2 was not refitted. The abstract repeats the sample size and the 28.9% figure, which match the text. The supplementary material was not retrieved and the figure images were not analyzed. The audit makes no claim about the authors' intent, and the headline proportion of 184 of 637 (28.9%) reproduces.
