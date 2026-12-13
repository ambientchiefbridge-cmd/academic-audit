# Audit Report: The Effect of a Wordless, Animated, Social Media Video Intervention on COVID-19 Prevention: Online Randomized Controlled Trial.

- Work ID: `appl-pmc8317990`
- Track: `applied-econ`
- DOI: `10.2196/29060`
- PMCID: `PMC8317990`
- Journal: JMIR public health and surveillance

## Target Work & Canonical Source Anchors

- `pmc_pmc8317990` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8317990&retmode=xml` (SHA-256: `0fa3fb903e1cbbb74d31fca35f6cb41210ccf4b45883004cb35240ca430e750a`)

The target is a 2021 JMIR Public Health and Surveillance online randomized controlled trial of a wordless, animated COVID-19 prevention video (CoVideo). Participants in the United States, Mexico, the United Kingdom, Germany and Spain were randomized to the CoVideo, an attention placebo control (APC) video, or a do-nothing arm, and then to five list experiments on behavioral intent. The trial is registered as DRKS00021582.

Two canonical anchors were used: the PMC JATS full text, which supplied Table 1, the Results and Discussion text, and the table footnotes, and the pre-existing cache metadata. Only the JATS text and table were used for recomputation. The two figure-based results (Figures 2 and 4) were not read from images, and the Multimedia Appendix tables were not used for any value.

Labelling used throughout: printed values are those that appear in Table 1 or the text. Derived values were computed in this audit from printed counts or from Table 1 counts. No value was read from a figure image.

## Audited Claims & Verbatim Quotes

Three checks were run with the kernel check contingency, and two are counted. The first tests the participant flow in the Results text. The other two test the percentages in Table 1 for age and gender.

Participant flow (printed, Results): "Between recruitment and randomization, 171 participants were lost and 14,992 participants were randomly assigned to the CoVideo (n=4940), APC (n=4954), and do-nothing (n=5081) arms". The same paragraph states "173 (do-nothing), 177 (APC), and 143 (CoVideo) participants were lost for unknown reasons" after randomization and "A total of 14,482 participants completed the trial".

Table 1, age row (printed): "18-24 years 672 (27.7) 691 (27.8) 649 (27.0) 640 (26.9) 656 (27.2) 667 (27.9)". The table has six numeric columns: do-nothing control and treatment lists, APC control and treatment lists, and CoVideo control and treatment lists. Table 1 prints no column totals, so the denominators used below were derived as the sum of each column's counts.

Table 1, gender row (printed): "Female 1316 (54.3) 1298 (52.3) 1353 (56.4) 1269 (53.4) 1306 (54.2) 1310 (54.9)".

Methods (printed): "We summarized the participant characteristics by obtaining mean (SD) values for age, gender, primary language, country of residence, and education status." The Results instead say "Table 1 shows the percentage of participants in each arm and treatment list by age, gender, country of residence, educational status, and primary language."

Knowledge (printed, Results): "Relative to the do-nothing arm, the CoVideo increased knowledge by 0.09 points (mean 16.95, 95% CI 16.91-16.99; P =.002), which represents an increase of 7.6% (0.09/1.14)". The Abstract states the same comparison as "(mean 16.86, 95% CI 16.83-16.90; P <.001)".

Behavioral intent (printed, Results): "(2.20-2.03) × 100 = 17.2" for the CoVideo arm, and the APC arm figure "(2.33-2.03) × 100 = 29.4".

## Deterministic Forensic Verification

The participant-flow relation was also examined and is reported as an uncounted discrepancy. The printed randomized arm counts are 4,940, 4,954 and 5,081. These sum to 14,975 (derived). The printed randomized total is 14,992, a difference of 17. On review it was removed from the counted checks because the benign explanations below cannot be excluded.

Check chk-2 (Table 1, age, six columns, 30 cells) returned REPRODUCED_CLEAN. Every printed percentage equals its count divided by the derived column total, rounded to one decimal. The column totals are 2,425, 2,483, 2,400, 2,377, 2,409 and 2,388 (derived).

Check chk-3 (Table 1, gender, six columns, 18 cells) returned REPRODUCED_CLEAN with the same derived column totals.

Derived checks outside the kernel are listed here. The column totals are identical for all five Table 1 variables (age, gender, country, education and first language), which is consistent with a single set of completers per column. All 126 Table 1 percentages (21 categories across six columns) reproduce at one decimal from those totals, with zero mismatches. Completers by arm are 2,425 plus 2,483 for do-nothing (4,908), 2,400 plus 2,377 for APC (4,777), and 2,409 plus 2,388 for CoVideo (4,797). These sum to 14,482, the printed completed total, and equal the printed randomized arm counts minus the printed post-randomization losses (5,081 minus 173, 4,954 minus 177, and 4,940 minus 143). The UK row (1,418, 1,453, 1,384, 1,437, 1,429 and 1,398) sums to 8,519, and the US row sums to 3,765, matching the printed counts. Derived: 8,519 divided by 14,482 is 58.8 percent, 3,765 divided by 14,482 is 26.0 percent, 12,288 divided by 14,482 is 84.9 percent, and 11,812 divided by 14,482 is 81.6 percent, matching the printed values.

The knowledge arithmetic reproduces within rounding. The printed means are 16.95, 16.86 and 16.89. Their rounding bounds allow a difference between 0.08 and 0.10 points for the CoVideo versus do-nothing comparison, so the printed 7.6 percent (0.09 divided by 1.14, which computes to 7.9 percent from the printed values) lies inside the derived range of 7.0 to 8.8 percent. The APC comparison (0.06 divided by 1.11, which computes to 5.4 percent) has a derived range of 4.5 to 6.3 percent, which contains the printed 5.3 percent. The correct-response rates of 93.7 and 93.8 percent reproduce from 16.86 and 16.89 out of 18. The printed prevalence values also reproduce within rounding: (2.20 minus 2.03) times 100 computes to 17.0 from the printed means, with a derived range of 16.0 to 18.0 containing the printed 17.2, and (2.33 minus 2.03) times 100 computes to 30.0, with a derived range of 29.0 to 31.0 containing the printed 29.4.

Two printed P values could not be tied to a stated test. For Table 1 the printed values are .98, .38, .99, .35 and .99 for age, gender, country, education and first language. A chi-square test on the six columns gives .968, .306, .997, .640 and 1.000 (derived). A chi-square test with the list columns collapsed into three arms gives .975, .377, .998, .347 and .9997 (derived). Neither reproduces all five printed values, and the Methods do not name the test, so these were not counted. The abstract and the Results give different P values for the same knowledge comparison (P<.001 and P=.002), and neither was recomputed because no test statistic or standard error is printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed arm counts against the printed randomized total. The three printed arm counts sum to 14,975, and the printed total of 14,992 is 17 higher. Two single-value substitutions reconcile the arms with the total. If the do-nothing randomized count were 5,098 instead of 5,081, the arms would sum to 14,992 (derived). If the randomized total were 14,975 instead of 14,992, the 171 pre-randomization losses printed in the text would have to be 188 to reconcile with the 15,163 enrolled (derived, since 15,163 minus 14,975 is 188).

The printed counts are integers, so no rounding interval applies to them. The completed-arm totals (4,908, 4,777 and 4,797) reconcile exactly with the printed arm counts minus the printed post-randomization losses, which means the 17-person difference is located in the randomized counts or the randomized total and not in the completed counts.

The knowledge and intent arithmetic is sensitive to rounding. Rounding bounds on the printed means produce a range for each derived percentage, and the printed percentages fall inside those ranges as stated above. The derived range for the CoVideo versus do-nothing difference (0.08 to 0.10 points) is wide enough that the P value discrepancy cannot be resolved from the printed means alone.

## Falsification Checks & Alternative Explanations

For the participant-flow gap, four benign explanations were considered. First, a difference in the randomized count of the do-nothing arm (5,098 versus 5,081), which would reconcile the arms but is not stated anywhere in the paper. Second, a typographical error in the 14,992 total or in the 171 loss count; the 171 loss count is internally consistent with 15,163 and 14,992. Third, an exclusion between randomization and the arm counts that is not disclosed; no such exclusion is stated. Fourth, a counting convention in which the arm counts refer to a different unit than the total; the Results use participants for both. None of these is established or excluded by the printed text, so the gap is not counted as a defect. The Figure 1 flow diagram was not read, so any count that appears only there is outside this check.

The Methods statement that participant characteristics were summarized as mean (SD) conflicts with Table 1, which reports n (%) for every variable. This is a description mismatch and was not counted as a numerical defect. The Results sentence describing Table 1 as percentages is consistent with the table.

The list-experiment prevalence values are derived as treatment mean minus control mean. The text uses 2.03 as the control mean for both the CoVideo and APC examples, which the text does not state explicitly for the APC arm. The derived APC value is sensitive to that assumption, although it is consistent with the printed 29.4 percent within rounding.

## Limitations & Scope of Verdict

The verdict covers only the printed participant flow, the Table 1 percentages for age and gender, and the arithmetic derived from the printed text. The individual-level data were not retrieved; the data are stated to be available on request from the corresponding author. The ANOVA, the OLS list-experiment coefficients, their standard errors, the total, content and attention effects, and the P values for those effects were not recomputed, because the printed text does not give enough inputs. Figures 1 to 4 and the Multimedia Appendix tables (including Table S1 and Figure S1) were not read or used.

The REPRODUCED_CLEAN verdict rests on the two Table 1 contingency checks. The 17-person gap between the three arm counts and the randomized total is reported as an uncounted discrepancy; only the source data, the flow diagram, or an erratum could show which printed number is wrong. The text discrepancies in the Methods and the abstract are reported for transparency and were not counted. Nothing in this report describes the intent of the authors; the statements are limited to printed values, quoted text, and deterministic arithmetic on them.
