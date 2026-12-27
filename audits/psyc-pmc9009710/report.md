# Audit Report: Feasibility and preliminary efficacy for morning bright light therapy to improve sleep and plasma biomarkers in US Veterans with TBI. A prospective, open-label, single-arm trial.

- Work ID: `psyc-pmc9009710`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0262955`
- PMCID: `PMC9009710`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc9009710` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9009710&retmode=xml` (SHA-256: `f6fc80c61f00d61375560d86ee2f466fa992e145c210f245801c44bc9b96f07f`)
- Three ClinicalTrials.gov records were cached with the source (NCT03578003, NCT03785600, NCT03968874). The registered outcomes were not compared in this audit.

The study is a single-arm, open-label trial of a 60-minute morning bright light regimen for 28 days in Veterans with mild traumatic brain injury. Thirty-three participants were analysed, from 54 identified and 46 eligible (derived from the Methods: 54 minus 8 excluded gives 46, and 46 minus 13 gives 33). The primary outcome is the Insomnia Severity Index. Paired two-tailed t tests, Pearson correlations and exploratory regressions are reported. The cached JATS full text was used. No supplement file is in the cache, and the raw actigraphy, questionnaire and assay data were not retrieved.

## Audited Claims & Verbatim Quotes

Participant table (Table 2, n = 33): "Post-traumatic amnesia, yes 11 (33%) Sleep medication, yes 17 (51%) Pain medication, yes 19 (56%) PTSD, yes 18 (54%)." Number of TBIs: "1 12 (36%) 2-3 14 (42%) 4-5 4 (12%) >5 3 (10%)."

Results text: "All subjects were in the chronic phase of TBI recovery (range: 3-55 years post-injury), with 78% reporting 1-3 TBIs over their lifetime."

Methods: "The remaining n = 33 subjects, unless otherwise noted, were included in subsequent analyses."

Actigraphy (text): "an average improvement in TST of 47-minutes (5:33±1:07 to 6:22±1:13; p = 0.004)". Table 3: "TST, hh:mm 5:33 ± 1:07 6:22 ± 1:15 0.004".

Abstract: "The protocol was rated favorably by ~75% of participants, with adherence to the lightbox and actigraphy being ~87% and 97%, respectively."

Correlation and odds ratio (Results): "percent improvement in ISI score was positively correlated with subjects' percent improvement in both the NSI (r = 0.39; CI = 0.05-0.66; p = 0.028)"; "subjects with comorbid PTSD had 5.76 times the odds (CI: 1.18-28.28; p = 0.041)".

## Deterministic Forensic Verification

Five checks were sealed as findings, all contingency checks on printed percentages with the printed count and the printed n of 33. Four are Table 2 rows and one is a percentage printed in the text from two Table 2 counts.

1. Table 2, Number of TBIs, more than 5: 3 of 33 is 9.09 percent, printed 10 percent. Kernel verdict CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. Table 2, sleep medication: 17 of 33 is 51.52 percent, printed 51 percent. Kernel verdict CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. Table 2, pain medication: 19 of 33 is 57.58 percent, printed 56 percent. Kernel verdict CONTINGENCY_MARGIN_IMPOSSIBILITY.
4. Table 2, PTSD: 18 of 33 is 54.55 percent, printed 54 percent. The same figure is repeated in the text. Kernel verdict CONTINGENCY_MARGIN_IMPOSSIBILITY.
5. Results text, 78 percent reporting 1 to 3 TBIs: the Table 2 counts 12 (one TBI) and 14 (two to three TBIs) sum to 26, and 26 of 33 is 78.79 percent, printed 78 percent. Kernel verdict CONTINGENCY_MARGIN_IMPOSSIBILITY.

Coverage. The contingency kernel was run on 29 percentage values: all 21 percentage rows of Table 2 and the eight percentages in the Results text that refer to counts out of 33 (lightbox liking 22, 8 and 3; actiwatch liking 22, 5 and 6; lightbox use 30 of 33; actiwatch wear 32 of 33). Twenty-five of the 29 reproduce at zero decimals. The four failing values are the Table 2 rows sealed above. The fifth sealed check is the text percentage of 78 percent, which was run separately as a sum of two printed counts. The Number of TBIs block (12, 14, 4, 3) and the Type block (4, 6, 12, 9, 2) each sum to 33, so the block totals are consistent with n = 33. The gap for each sealed check is below 2 percentage points, so all five are rounding-scale. The Table 2 sex, race, education, exercise and post-traumatic amnesia rows reproduce.

Unsealed items (with the reason each is not sealed):

- Loss of consciousness block (Table 2): 18 + 6 + 5 + 1 = 30 against n = 33. The block prints no unknown or missing row, no total, and the paper does not state that the data are complete. The shortfall of 3 is therefore not sealed. The text's count of 12 subjects with loss of consciousness equals 6 + 5 + 1, which agrees with the table.
- Injury location (Results text): "unknown or via blast exposure in 8 subjects". Table 2 prints blast 4 and unknown 2 (6 in total) under a different variable label ("Type"). The text's location variable is not the same printed block, so the two counts are reported and not sealed.
- Abstract favorable rating "~75%": the text gives 22 of 33 (67 percent) liking the lightbox, 8 disliking and 3 neither, so 25 of 33 (76 percent) did not dislike it. The abstract's word "favorably" is not defined, and the abstract value is approximate.
- Abstract lightbox adherence "~87%": the text gives a mean of 83 percent (range 43 to 100). The abstract value is marked approximate, so it is not deterministic.
- Actigraphy TST gain, text "47-minutes". The printed means 6:22 and 5:33 give 49 minutes (derived), with a rounding bound of 48 to 50 minutes. The text value of 47 falls outside that bound. Times cannot be bound as numeric inputs, so this is reported and not sealed.
- Actigraphy TST post-intervention SD: text "6:22±1:13" (73 minutes) against Table 3 "6:22 ± 1:15" (75 minutes). The same quantity is printed twice with different values. Times in hh:mm cannot be bound as numeric inputs, so this is reported and not sealed.
- Correlation p values (r = 0.39, -0.41, 0.55, 0.43, 0.69) and CIs: the sample size of each correlation is not printed. For n = 33, the t-based p values are 0.025 (r = 0.39, printed 0.028), 0.018 (r = -0.41, printed 0.021) and 0.0009 (r = 0.55, printed 0.002), all derived. The printed p values imply different sample sizes for different correlations (about 32 for r = 0.39 and about 28 for r = 0.55, derived), so the df cannot be bound and no r-test is sealed.
- Odds ratio 5.76 with CI 1.18 to 28.28 and printed p = 0.041: the log-scale Wald p from the CI is 0.031 (derived), and the Mplus-form z gives p = 0.31 (derived). The test behind p = 0.041 is not named, so it is not deterministic.
- Paired t p values in Table 3, and the regression coefficient beta = 0.586 with p = 0.006: t statistics and standard errors are not printed, so the kernel cannot test them.
- Biomarker analysis counts: 25 with pre and post blood, 13 of those in the 4-plex after exclusions, 23 in the 3-plex after two outlier exclusions. These sums are consistent (25 - 12 = 13; 25 - 2 = 23) and are not sealed because they pass by arithmetic.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed percentage the counterfactual is the count that the printed percentage implies, and the denominator that would reproduce it. For the Number of TBIs row, no whole count out of 33 gives 10 percent; the nearest are 9.1 (count 3) and 12.1 (count 4). A denominator of 29, 30 or 31 would reproduce 10 percent for count 3 (derived), but the block sums to 33. For sleep medication, count 17 gives 51.5 percent, which rounds to 52; no integer denominator gives 51 at this count, and the denominator would have to lie between 33.01 and 33.66 (derived). For pain medication, count 19 gives 57.6 percent, and count 19 would reproduce 56 percent only with a denominator of 34 (19 of 34 is 55.9 percent, derived). Thirty-four is not printed anywhere in the paper, so it is not used to clear the check. For PTSD, count 18 gives 54.5 percent and no integer denominator gives 54 percent. For the text figure of 78 percent, count 26 gives 78.8 percent and no integer denominator between 33.1 and 33.5 gives 78 percent (derived).

Sensitivity to rounding. Each sealed gap is between 0.52 and 1.6 percentage points. Under the half-unit tolerance of the printed precision (0.5 percentage points), the Table 2 values of 51, 54 and 10 percent and the text value of 78 percent fall outside the window, and the value of 56 percent falls outside it by 1.1 points.

Consistency with the outcome text. The sealed items concern participant descriptions. The text's percent changes were recomputed from the printed means and reproduce within rounding in most cases. The ISI decrease of 23 percent (14.8 to 11.4) is 23.0 percent (derived). The PHQ-9 decrease of 27 percent (11.9 to 8.6) has a rounding range of 27.0 to 28.5 percent (derived), so 27 percent is at the lower edge and is consistent. The IL-6 decrease of 14.5 percent has a rounding range of 14.0 to 22.2 percent (derived) and is consistent. The TNF-alpha decrease of 5.7 percent has a range of 3.3 to 9.5 percent (derived) and is consistent.

## Falsification Checks & Alternative Explanations

Each sealed percentage was checked against the block sums, the stated n, and the text. The Table 2 blocks each sum to 33 except the loss-of-consciousness block, which sums to 30 and is unsealed. The Methods print n = 33 analysed subjects after 54 identified, 8 excluded and 13 excluded for not meeting diagnostic criteria, and that count is used as the denominator. No missing-data rule is stated for the demographic table, and the table footnote defines only the summary format and the medication categories.

Alternative denominators. Apart from the pain row (denominator 34) and the Number of TBIs row (denominators 29 to 31), none of the sealed values is reproduced by any integer denominator. Neither alternative is printed for its block. The pain-row alternative is not a printed denominator; the paper's 33 is stated in the Methods, the Abstract and Table 2. Assuming a different denominator for one row would make it inconsistent with the other rows of the same table, which all reproduce at 33.

Table footnote and medication definitions. Sleep and pain medication are defined by a list of agents in the footnote. A different medication list would change the counts themselves, not the percentage arithmetic, so the printed count (17 or 19) is taken as given.

Text versus table. The 78 percent in the text and the table counts 12 and 14 are the same subjects described two ways (one TBI, and two to three TBIs). The text describes "1-3 TBIs", which is the sum of the two table categories. No alternative grouping of the printed categories gives 78 percent from the counts. Adding the two rounded table percentages (36 and 42) does give 78, which is a likely origin of the text figure; the count-based share is still 78.8 percent, so the printed value is off by rounding and stays at tier 3.

Duplication. The PTSD figure of 18 (54 percent) appears in the table and in the text, so the same miscalculation is printed twice. The two places are not independent evidence of two different values.

## Limitations & Scope of Verdict

The verdict covers the printed content of the cached full text and the three cached ClinicalTrials.gov records, which were not compared to the trial outcomes. The raw questionnaire, actigraphy, photometry and assay data were not available, so no outcome analysis was recomputed from participant-level data. The paired t p values in Table 3 and the correlation p values cannot be tested without the standard deviations of differences or the sample sizes. The abstract values marked approximate are not deterministic. The loss-of-consciousness shortfall and the 47-minute and 1:13 versus 1:15 mismatches are reported but not sealed, because the paper does not state a total or a missing-data rule, and the time values cannot be bound by the kernel. The sealed findings are rounding-scale misses in the participant descriptions, and they do not establish how the printed percentages were produced. They do not bear on the sleep, mood, pain or biomarker results, which are reported as unsealed or untestable here.
