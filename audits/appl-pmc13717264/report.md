# Audit Report: Effectiveness and Safety of Tasso+ Pediatric Microsampling for Child Blood Lead Levels: Cohort Study.

- Work ID: `appl-pmc13717264`
- Track: `applied-econ`
- DOI: `10.2196/101700`
- PMCID: `PMC13717264`
- Journal: JMIR formative research

## Target Work & Canonical Source Anchors

- `pmc_pmc13717264` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13717264&retmode=xml` (SHA-256: `910d605fd050611047da41c0e220e23240880b929b0ab91a32ae0133904f6c5c`)

The target is a descriptive cohort report of 15 children aged 7 to 10 years who had Tasso+ capillary blood collection attempted in 2024, nested within the I-CLEAN prospective study of child lead exposure in Santa Ana, California. Device use was halted after adverse events were reported. The report gives collection failure counts, blood-volume categories, demographic percentages, and follow-up counts at two time points, with a 2 to 11 week initial follow-up and a 10 to 19 month extended follow-up. There is no comparison group and no inferential test. The canonical source is the JATS XML snapshot listed above. Quotations were located with the verified quote extractor and are anchored to the abstract, to Table 1 (`table-wrap[@id='T1']`), and to Table 2 (`table-wrap[@id='T2']`). Figure images were not used for any value; figure contents are not part of any check.

## Audited Claims & Verbatim Quotes

- Abstract, failure and volume: "The device failure rate was 26.7% (4/15), with only 66.7% (10/15) and 20% (3/20) of the cases having the optimal (>450 µL) or adequate (250‐449 µL) blood volume, respectively."
- Table 2, technical performance: "Samples meeting minimum for analysis 12/13 (92)" and "Required multiple devices per child 3/14 (21)".
- Table 1, sex: "Female 7 (47) Male 8 (53)" for the 15 participants.

The abstract figure of 20 percent for the adequate-volume group was examined but is not scored. Table 2 prints the same group as 3 (20) with a total of 15 participants, in n (%) format, so the abstract's 3/20 matches the table cell with the percentage written in the denominator position.

## Deterministic Forensic Verification

Four checks were run with the `contingency` check family. Each check recomputes a printed percentage from its printed count and denominator and compares the result with the printed value at the printed number of decimals. Rounding bounds were computed for each printed value: a value printed to one decimal place is true within plus or minus 0.05, and a value printed as an integer is true within plus or minus 0.5.

Printed values used directly: the counts, denominators, and percentages in the quotations above. Derived values: the recomputed percentages and the complementary counts (for example 11 of 15 for the failure-free group, derived as 15 minus 4).

The abstract value was recomputed but not counted. 3/20 equals 15.0 percent, while the printed value is 20. The same group in Table 2 is 3 of 15, which equals 20.0 percent and reproduces the printed value exactly. Because Table 2 prints this cell as 3 (20), the abstract's 3/20 is most simply read as the table's count and percentage transcribed as a fraction, a typo-level discrepancy with no effect on any reported result, so it was recorded as an observation and not as a defect.

Four clean checks reproduce at their printed precision. 4/15 equals 26.67 percent, printed as 26.7. 12/13 equals 92.31 percent, printed as 92. 3/14 equals 21.43 percent, printed as 21. 7/15 equals 46.67 percent, printed as 47, and 8/15 equals 53.33 percent, printed as 53. The Table 2 denominators of 13 and 14 match the table footnotes, which exclude two pilot participants and one participant who declined a second attempt.

Other printed values were checked by hand and not counted as checks. The collection counts 11 (73), 4 (27), 3 (20), and 1 (7) reproduce from 15 participants. The blood-volume categories 10 (67), 3 (20), 1 (7), and 1 (7) sum to 15. The text percentages 23.1 percent, 61.5 percent, and 75.0 percent are consistent with the integer counts 3 of 13, 8 of 13, and 9 of 12. Those counts are not printed, so these three values were not verified against printed counts.

Weight-to-volume conversion (derived, not counted). The Table 2 footnote treats 1.06 g/mL as the blood density. Under that density the lowest weight in the optimal category, 0.456 g, corresponds to about 430 µL, below the 450 µL threshold, while the adequate category maximum, 0.445 g, corresponds to about 420 µL. The footnote says the conversion is approximate, so this boundary case is recorded and not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram places the abstract's printed 20 percent next to the recomputed 3 of 20 (15.0 percent) and the Table 2 count of 3 of 15 (20.0 percent). The counterfactual question is which single printed value would make the abstract figure reproduce. Two options do. A count of 4 out of 20 would give 20.0 percent, and a denominator of 15 with the printed count of 3 would also give 20.0 percent. The second option requires no change to any count and matches Table 2, which prints 3 (20) for this group with a total of 15. The first option would require a count that is not printed anywhere in the paper.

Sensitivity of the other abstract percentages to a denominator change is limited. Replacing 15 with 13 or 14 in the abstract failure percentages would change 4/15 from 26.7 to 4/14 (28.6) or 4/13 (30.8), so those abstract values depend on the printed denominator of 15 and are reproduced only with it.

## Falsification Checks & Alternative Explanations

For the abstract discrepancy, the table footnotes were checked. Footnote d of Table 2 states that "The denominator excludes the participant who did not consent to a second attempt on the other arm." That footnote changes the denominator for one row to 14, not to 20, and no footnote gives a denominator of 20. The Data Analysis section states that "the sample size for this adverse event study is 15", which rules out a study population of 20 in the paper's own terms.

Alternative explanations tested. A different population of 20 would need to be described somewhere in the Methods or Results, and none is. A pooled figure from the larger I-CLEAN cohort of 251 participants is not used for any of these percentages. A rounding explanation is excluded because 3/20 is 15 percent, which is far from 20 percent. The most direct reading is that the abstract reproduces the Table 2 cell 3 (20) as 3/20, a transcription-level slip rather than an arithmetic defect, which is why the discrepancy was not counted toward the verdict.

The clean checks used the methods quote "Descriptive statistics included frequencies/percents (categorical) and means/SDs (continuous)." That statement describes the percentage calculations that were checked and conflicts with none of them.

## Limitations & Scope of Verdict

The verdict is limited to the arithmetic of the printed numbers. No raw data were available: the paper states that the datasets are not publicly available, so means, standard deviations, and the blood-volume mean of 420 µL (SD 167) could not be recomputed. The text statement that "one-quarter of successful collections yielded suboptimal blood volumes" is approximately consistent with 4 suboptimal results out of 14 successful collections (28.6 percent) or out of 15 (26.7 percent), but the phrase is loose and was not counted. The supplementary STROBE checklist and the figure images were not used. The verdict rests on the four clean percentage checks. The abstract 3/20 discrepancy is a small transcription-level reporting issue that does not bear on the paper's descriptive conclusions about device failure, and it is reported here for readers rather than counted as a defect.
