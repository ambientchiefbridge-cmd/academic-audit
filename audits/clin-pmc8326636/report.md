# Audit Report: Impact of the Swank and Wahls elimination dietary interventions on fatigue and quality of life in relapsing-remitting multiple sclerosis: The WAVES randomized parallel-arm clinical trial.

- Work ID: `clin-pmc8326636`
- Track: `clinical-trials`
- DOI: `10.1177/20552173211035399`
- PMCID: `PMC8326636`
- Journal: Multiple sclerosis journal - experimental, translational and clinical

## Target Work & Canonical Source Anchors

- `pmc_pmc8326636` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8326636&retmode=xml` (SHA-256: `bf4aa854fd12762b84a59041404acfb1c08a487e5368ca5351c5d64588885f75`)
- `ctgov_nct02914964` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02914964` (SHA-256: `bfe9d0711f3c2847acbc13cd6608f6f782d6527b9a5ce19ee81d1579004593e9`)

The target is a 36-week, single-blinded, randomized, parallel-group trial of a low-saturated-fat diet (Swank) and a modified Paleolithic elimination diet (Wahls) in relapsing-remitting MS with moderate to severe fatigue. The Results text reports 87 randomized participants, 77 completers of the 12-week primary endpoint (39 Wahls and 38 Swank) and 72 completers of 24-week follow-up (35 Wahls and 37 Swank). Table 1 prints the same 38 and 39 baseline N values. The registry record lists a start of 2016-08, a first submission of 2016-09-13 and an actual enrollment of 95, which matches the 95 participants entering the run-in period. The CONSORT diagram and Figure 2 were not retrieved as image data, so no count was taken from them. The supplementary tables were not retrieved.

## Audited Claims & Verbatim Quotes

The Results text states: "A total of 77 participants (39 Wahls and 38 Swank) completed the primary endpoint at 12 weeks and 72 (35 Wahls and 37 Swank) completed follow-up at 24 weeks." The same section gives per-protocol counts: "86.8% (33 of 38) of the Swank group and 79.5% (31 of 39) of the Wahls group participants" were adherent and were included in the secondary per-protocol analysis.

Table 3 prints, for each outcome, the percentage of participants with a clinically meaningful improvement and its 95% confidence interval. Examples of printed cells are "59.5 (43.6, 75.3)" for Swank FSS at 12 weeks in the primary analysis and "76.3 (62.8, 89.8)" for Wahls MFIS total at 12 weeks. The footnote states that between-group significance was determined by Pearson's chi-square test and does not name a denominator or a missing-data rule.

Table 1 prints counts with percentages for gender, race, education, smoking, alcohol intake and walking device. Its footnote states that significance was determined by "Fisher's exact test or generalized linear models" without assigning either to a row.

The text also quotes mean changes (for example a 12-week FSS change of -0.94 for Swank and -0.71 for Wahls) and the Table 2 means. These were compared by hand with the Table 2 means and are discussed below.

## Deterministic Forensic Verification

Table 3 was screened cell by cell. Thirty percentage cells were tested: the primary analysis at 12 weeks (10 cells), the primary analysis at 24 weeks (10 cells) and the per-protocol analysis at 12 weeks (10 cells). Each cell was tested with GRIM at three decimals, using the printed percentage as a proportion and the completer count stated in the text for that group and time point. Thirteen cells reproduce on the stated n and were not sealed. Seventeen cells do not reproduce on the stated n and are sealed as separate checks, chk-6 to chk-22. The per-protocol 24-week cells (10 cells) were not sealed because their denominator is ambiguous. The text gives 24-week adherence counts of 30 of 37 and 26 of 35, but it defines the per-protocol group by 12-week records (33 and 31), and it does not say which group these cells use.

The failing cells are: primary 12-week FSS (Swank, Wahls), MFIS (Wahls), MSQoL-54 mental and physical (Wahls) and 6MWT (Wahls); primary 24-week MFIS (both groups), MSQoL-54 mental (both groups), MSQoL-54 physical (both groups) and 6MWT (Wahls); per-protocol 12-week FSS (both groups), MFIS (Wahls) and 6MWT (Wahls).

Table 1 was reconciled by hand and then sealed as five contingency checks (chk-1 to chk-5). Counts sum to the printed N values (38 and 39) for education, smoking, alcohol intake and the gender row, and every printed percentage reproduces to one decimal. The gender row also reproduces the printed p-value of 0.31 by Fisher's exact test on the 2 by 2 table (0.3100); the smoking row reproduces the printed p-value of 0.13 by uncorrected Pearson chi-square (0.1300).

Checks run in this audit: 22 sealed checks in total, of which 5 are contingency checks that reproduce (REPRODUCED_CLEAN) and 17 are GRIM checks that fail (ARITHMETIC_IMPOSSIBILITY). Each failing cell is recorded in proof.json with its printed value, its stated n and the counts nearest to it.

For the Table 1 continuous rows, the automated baseline-distribution screen flagged the five printed p-values. Its input listed p = 0.0 for MS duration and BMI, whereas the printed values are 0.14 and 0.11. Using the printed values (age 0.84, MS duration 0.14, BMI 0.11, vitamin D 0.55, FSS 0.62) and treating them as independent, the combined Stouffer z is 1.954 and the two-sided p is 0.051. This is not treated as a finding: the tests are not named for these rows, the randomization used two FSS-stratified tables, and the combination assumes independence.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each failing cell the printed percentage was converted to a proportion and its rounding bounds computed at one decimal (plus or minus 0.05 per cent). On the stated n these bounds contain no whole-number count in every case. Example: the Swank primary 12-week FSS value of 59.5 per cent on n = 38 has bounds [59.45, 59.55], which correspond to counts in [22.591, 22.629]; no integer lies in that interval. The nearest whole counts are 22 of 38 (57.89 per cent) and 23 of 38 (60.53 per cent). Truncation instead of rounding gives 57.8 and 60.5, which also does not match.

The only denominator below the stated n that reproduces the Swank FSS value is 37 (22 of 37 = 59.46 per cent). The other nonzero printed cells of the same group and time (73.7, 47.4 and 50.0 per cent) reproduce on 38 and do not reproduce on 37, so 37 is not accepted as the block denominator. The same test was applied to every failing cell. For each block of group and time, the smaller bases that reproduce a failing cell were compared with all other nonzero printed cells in that block, and no single smaller base reproduced all of them. For the primary 24-week Swank MFIS cell (55.3 per cent on n = 37) no base below 37 reproduces the value at all.

Each failing cell does fit a denominator close to the stated one (derived). Primary 12 weeks: 37 for both FSS cells and Wahls 6MWT; 38 for Wahls MFIS and both Wahls MSQoL-54 cells. Primary 24 weeks: 38 for MFIS and both MSQoL-54 scales in both groups, and 32 for Wahls 6MWT. Per protocol, 12 weeks: 32 for Swank FSS, 30 for Wahls FSS and MFIS, and 29 for Wahls 6MWT. The likely cause is therefore a number analyzed that changes by outcome and is not printed. Two points keep the cells as findings. First, no single smaller base fits a whole group-and-time block. Second, the 24-week cells on 38 use more people than the 37 Swank and 35 Wahls participants who completed 24 weeks, while the Methods say the analysis included participants completing the assessments. The printed interval for Wahls MFIS at 24 weeks (53.6 to 83.2) also has the width a base of 38 gives (derived). The 17 checks should be read as one reporting problem, unstated denominators, seen in 17 cells.

Because the responder count must be a whole number on any denominator, the impossibility on the stated n does not depend on how the threshold for a clinically meaningful change was defined. The defect concerns the denominator used to print the percentage, not the threshold.

## Falsification Checks & Alternative Explanations

Missing data among completers was considered as the alternative explanation. The text states the completer counts, and Table 1 states N = 38 and N = 39 for the same 12-week completers, so a smaller base would require an undisclosed missing outcome for this analysis. That is possible and would explain the 12-week cells. It would not explain the 24-week cells that fit 38. No missing-data count or exclusion is printed for any Table 3 row. The smaller bases were tested as described above and were not accepted.

Rounding was considered. Truncation was tested on the nearest counts for each failing cell and does not reproduce the printed value in any case checked.

Weighting or adjustment was considered. The Methods describe generalized linear mixed models for the outcome changes over visits; no weighted or adjusted proportion is described for Table 3, and its footnotes state no adjustment.

A different responder definition was considered. Any definition still yields a whole-number count on the stated n, so a change in definition cannot make a percentage reproduce on a denominator the paper does not use.

The Table 1 p-values were tested where the paper permits it. Gender (printed 0.31) reproduces by Fisher's exact test and smoking (printed 0.13) by uncorrected Pearson chi-square. For education (printed 0.32) the Pearson statistic gives 0.2707 on 3 degrees of freedom; alcohol intake (printed 0.99) gives 0.9685 on 2 degrees of freedom; disease-modifying drug use (printed 0.83) gives 0.8109 on 3 degrees of freedom. The footnote names Fisher's exact test or generalized linear models without assigning them to rows, and no exact test for an r by c table is computed by the kernel, so these three p-values are not sealed. Race (printed 0.99) gives 0.615 by Fisher's exact test on the one printed row, and the other race categories are not shown. Walking device (printed 0.73) gives 0.737 by Fisher's exact test, which rounds to 0.74. These two are also unsealed because the test used for each row is not stated.

The text's mean changes were compared with the Table 2 means. The Swank 12-week FSS change of -0.94 lies within the rounding range of the difference of the printed means (-0.94 to -0.92); the Wahls 12-week FSS change of -0.71 lies within -0.73 to -0.71. These agree within rounding. The model-based estimates are not reproducible from the printed summaries, so no check was sealed on them.

The registry record lists the FSS and the MFIS total as primary outcomes, and the paper names FSS as the primary endpoint and MFIS as secondary. The paper does not mention the difference. It is listed as unsealed because earlier registry versions and the published protocol were not retrieved, so the timing and any disclosure are not known.

## Limitations & Scope of Verdict

The verdict covers the printed values in the JATS text and Tables 1 to 3. The figures, the CONSORT diagram, and the supplementary tables were not examined. The Table 3 confidence-interval method is not stated; all printed intervals were checked only for containment of the point estimate and were not recomputed. The Table 3 between-group p-values are named as Pearson chi-square, but their counts are not printed, so they are not sealed. With counts inferred from the fitting denominators (derived), the per-protocol 12-week p-values fit Fisher's exact test rather than Pearson (for example MSQoL-54 physical, 16 of 33 against 19 of 31: Pearson 0.304, Fisher 0.327, printed 0.33). The primary 12-week MFIS p-value (printed 0.91) gives 0.79 by Pearson on 28 of 38 and 29 of 38. The per-protocol 24-week cells were not sealed because the text supports two different denominators. The Table 2 significance stars and standard errors cannot be recomputed without paired data.

The seventeen sealed discrepancies concern responder percentages in Table 3. They do not include the continuous means in Table 2 or the randomized comparison of the continuous outcomes, and they do not change the reported counts of completers. The defects are about the percentages and the denominators printed for them. The pattern points to outcome-specific numbers analyzed, but the paper does not state them.
