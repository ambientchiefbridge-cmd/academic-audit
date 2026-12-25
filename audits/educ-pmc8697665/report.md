# Audit report: educ-pmc8697665

## Target Work & Canonical Source Anchors

The target is "Scientific Societies Fostering Inclusive Scientific Environments through Travel Awards: Current Practices and Recommendations", an essay in CBE Life Sciences Education (PMCID PMC8697665). The canonical source is the PMC full-text XML cached for this audit. Tables and text were read from that XML, and each quote used in a check was returned by the desk quote tool from it. The essay is largely descriptive. Its quantitative content is the survey data in Table 2, which reports the share of ASCB Minorities in Cell Biology travel awardees who selected each annual-meeting objective in 2007 to 2013 and 2016, with the respondent count n printed in each year header. Table 3 reports the achieved-objective shares and mean ratings for 2016 to 2018. Table 1 lists travel-award programs with amounts, staffing and membership counts. The precheck found three tables, no figures, one supplement, no retracted references and no reported inferential tests (nhst_scanned = 0).

## Audited Claims & Verbatim Quotes

The audited claims are the printed whole-percent shares in Table 2. Each year column was treated as one check. The header quote, for example "2009 ( n = 61)", gives the denominator. Each objective row was quoted in full so that every count and printed percentage in the check appears in the source quote. The footnote quote used for the missing-data field is "Number of respondents n varies as some participants did not answer all the questions in the survey". The footnote also says percentages are of respondents and that respondents could select up to three objectives, so an objective-level denominator can be smaller than the column n. The Table 2 'Gain advice on career development' row is printed as ND for 2007 to 2013 and as 45% (25) for 2016; the 2016 cell was checked. The 2016 'Other' entry is printed as 0% with no count and was left untested.

Table 3 cells print their own n (for example "98% (49)") but no per-year respondent total. Because a denominator is needed for each cell and none is printed, Table 3 was not bound to any check. Table 1 has no statistics to recompute.

## Deterministic Forensic Verification

Eight contingency checks were run and sealed, covering 56 printed cells: 2007, 2008, 2009, 2010, 2011, 2012, 2013 and 2016. Five columns reproduced clean (2007, 2010, 2011, 2013 and 2016). Three columns contain a discrepancy and were sealed as findings (2008, 2009 and 2012). For each cell, the kernel recomputed count divided by the column n, rounded half-up to a whole percent, and compared it with the printed value.

The 2009 column has five printed shares that disagree with their counts over n = 61: 'network with scientists' (52 of 61 is 85.2 percent, printed 84), 'learn about recent scientific developments' (50 of 61 is 82.0, printed 81), 'present my research at poster session' (46 of 61 is 75.4, printed 74), 'meet minority scientists' (34 of 61 is 55.7, printed 55) and 'experience a large scientific convention' (20 of 61 is 32.8, printed 32). No denominator up to 61 reproduces any of these five printed values.

The 2012 column (n = 97) has two discrepancies. 'Meet other minority students' prints 23 percent from a count of 31 (31 of 97 is 32.0 percent), and no denominator up to 97 yields 23. 'Meet minority scientists' prints 65 percent from a count of 32 (32 of 97 is 33.0 percent), which looks like a transcription error, since the adjacent 2013 cell is 33 percent. The 2008 column has one discrepancy: 'Other' prints 6 percent from 3 of 55, which is 5.5 percent. This is one of the shares that a smaller denominator could reproduce.

Near-threshold cells, where the exact share lies within 0.05 points of a rounding boundary: 2007 'experience a large scientific convention' (10 of 57 is 17.54, printed 18), 2008 'Other' (3 of 55 is 5.45, printed 6), 2010 'meet minority scientists' (50 of 97 is 51.55, printed 52) and 2012 'experience a large scientific convention' (17 of 97 is 17.53, printed 18). Three of these four reproduce. The 2008 'Other' cell is the discrepancy described above, and its near-boundary value means a small change in the count would remove it.

## Counterfactual Mechanism & Sensitivity Analysis

The printed 2009 values are consistent with counts one or two respondents different from those printed, or with a column base larger than 61. A single base of 62 reproduces six of the seven 2009 shares, including all five that miss on 61; only Other (4 of 62 is 6.5 percent, printed 7) does not fit it. The audit cannot tell from the table alone whether the count or the base was changed. Every 2009 discrepancy needs a denominator of 62 or more to reproduce its printed value, which is above the printed n of 61. That is the sensitivity test used here: the column n is treated as the largest possible base for an objective-level share, and no denominator in range reproduces the five printed values. The 2009 finding is therefore robust to any objective-level denominator bounded by the printed respondent count.

For 2012 'meet other minority students', no denominator from 31 to 97 reproduces 23 percent, so the finding is also robust to the footnote's objective-level denominators. For 2012 'meet minority scientists', only a denominator of 49 reproduces 65 percent. A base of 49 would be far below the 97 respondents in that column, so the transcription explanation is the more plausible one, but the audit cannot exclude a smaller answering group from this table alone.

For the 2008 'Other' cell, any denominator from 47 to 54 reproduces 6 percent. The Table 2 footnote says that n varies because some participants did not answer every question. However, the objectives are choices within a single question, the header prints n = 55 for the year, and the other six 2008 shares reproduce on 55. The finding is still weaker than the 2009 and 2012 findings, and it is recorded as a discrepancy under the printed-n convention only.

## Falsification Checks & Alternative Explanations

The first alternative for each finding is an objective-level denominator smaller than the column n, because the footnote says that n varies when some participants did not answer every question. This explains the 2008 'Other' share but not the 2009 shares, which require a denominator above 61. It also does not explain 2012 'meet other minority students', which needs a base above 97. The second alternative is a printing error in the percentage rather than the count. For 2012 'meet minority scientists', the neighboring printed value of 33 supports that reading. The third alternative is that the table reports shares among a different population, such as all applicants rather than respondents. The footnote says the shares are of respondents, so this alternative is contrary to the printed description. None of the alternatives was tested against the essay's text, because the essay does not restate these cells.

Clean columns were checked for the same alternatives. Where a printed share matched its count over the column n, no alternative was needed to explain it.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED. Three of eight columns contain discrepancies, and one of them (2008 'Other') can be explained by an objective-level denominator that the footnote allows. The findings concern descriptive survey shares, and the essay's recommendations were not tested against any single cell, and the essay cites Table 2 only for which objectives awardees report, so the headline impact is recorded as none. Table 3 was not checked because its per-cell denominators are not printed; the 2016 to 2018 achieved-objective shares therefore remain untested. The supplement the PMC record lists was not retrieved. The 2016 'Other' entry has no count and was not checked. The audit does not establish whether the discrepancies are typesetting errors or data errors; the authors would need to confirm that from the source survey.

![Mechanism of the Table 2 recomputation](diagrams/mechanism.svg)
