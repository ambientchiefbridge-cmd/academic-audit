# Audit Report: Web-Based Interventions Alone or Supplemented with Peer-Led Support or Professional Email Counseling for Weight Loss and Weight Maintenance in Women from Rural Communities: Results of a Clinical Trial.

- Work ID: `appl-pmc5396444`
- Track: `applied-econ`
- DOI: `10.1155/2017/1602627`
- PMCID: `PMC5396444`
- Journal: Journal of obesity

## Target Work & Canonical Source Anchors

- `pmc_pmc5396444` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5396444&retmode=xml` (SHA-256: `48ea6bedd80bb49357d08c695ccfad20d3567b8fa8f6a4683bc0ca70c8bcd5f4`)
- `ctgov_nct01307644` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01307644` (SHA-256: `820770cea6322f64b45072bd1324a407446fab6087cc967d23ce62c7559bdcef`)

The target is a three-arm randomized trial of web-based weight-loss interventions in women from rural communities (web-based only, WO, n = 101; web-based with peer-led discussion, WD, n = 100; web-based with professional email counseling, WE, n = 100; 301 randomized). Outcomes were followed over three phases to 30 months. Table 3 gives baseline characteristics, Table 4 the observed means, Table 5 the mixed-model pairwise contrasts, Table 6 the criterion proportions and odds ratios, and Table 7 the web-content dosage. Precheck parsed seven tables and one figure from the cached JATS full text. The supplementary file listed by the publisher was not retrieved. The ClinicalTrials.gov record is cached, but its registered outcomes were not compared with the published outcomes in this audit.

## Audited Claims & Verbatim Quotes

Every printed count and percentage in Tables 3 and 7 was recomputed as count over the printed denominator and compared at the printed decimals. Every estimate and interval in Table 5 was tested for containment, and every odds ratio in Table 6 was tested for containment and against the printed proportions. Text figures that restate table values were recomputed by hand. The following verbatim table rows and text passages were used as source locators:

- Table 3, education: "College grad or above 36 35% 43 43% 44 44%" (check C07).
- Table 7, phase 3, posting: "Did not post on board in phase 3 57 79.2%" (check C14).
- Results 4.2, comorbidity text: "anxiety, depression, or migraines (34%, n = 105)" (check C15).
- Table 5, phase 3, waist circumference, WO versus WE: "0.463 −0.1 (1.5 to 1.3)" (check C16).
- Results 4.2: "had a college degree or higher education (84.4%; n = 254)" (check C18) and "reported having a household income > $40,000" with n = 232 (check C19).

The sealed claims cover the Table 3 and Table 7 cells listed above, one text percentage, two text counts, and two Table 5 rows. The Table 5 estimates and intervals were scanned for containment and read by hand. Table 6 was scanned across all 45 odds ratios. Claims that could not be bound to the kernel are listed under the verification section and the limitations section, with the reason for each.

## Deterministic Forensic Verification

The bundle seals 19 checks: 5 that reproduce (C01 to C05) and 14 that do not (C06 to C19). The contingency checks recompute each percentage as count over denominator, rounded half-up or half-even to the printed decimals, with no tolerance; the regression checks test whether each printed estimate lies inside its printed interval.

Clean checks. C01 covers 28 Table 3 rows (84 cells) that reproduce on the header group sizes 101, 100 and 100. C02 and C03 cover the six dosage levels of Table 7 for phases 1 and 2 (18 cells each), with the printed completer totals as the column sums. C04 covers the six WD discussion-board levels of phase 1 (total 88), and C05 covers the two WD phase 3 view rows (total 67). All of them reproduce with no mismatch.

Findings. C06 to C09 are four Table 3 cells that do not reproduce at the printed decimals: the WE race row Other (2 of 100 printed as 1%), the WO college-graduate row (36 of 101 printed as 35%, computed 35.64%), the WO household row for $60,000 or higher (52 of 101 printed as 52%, computed 51.49%), and the WO general-health row Good (54 of 101 printed as 54%, computed 53.47%). C10 to C12 cover phase 3 of Table 7. In the WO column, 54 of 76 is printed as 71.0%, computed 71.05%. In the WD column, 17 of 67 is printed as 25.3%, computed 25.37%. In the WE column, the counts 15, 54 and 5 sum to 74, while the printed completer total is 73; the printed percentages reproduce on 73. C13 is the WD primer level for phase 2 (22 of 72 printed as 30.5%, computed 30.56%). C14 is the WD phase 3 posting row (57 of 67 printed as 79.2%, computed 85.07%; the adjacent row, 10 of 67, reproduces at 14.9%). C15 is the Results text sentence giving 105 of 301 as 34%, computed 34.88%.

Regression findings. C16 is the Table 5 phase 3 waist-circumference contrast for WO versus WE, printed as −0.1 with interval (1.5 to 1.3); the estimate lies outside the printed interval, and the lower limit exceeds the upper. C17 is the phase 1 diastolic contrast for WD versus WE, printed as 1.2 with interval (−3.0 to 0.7); the estimate lies outside the interval, and the interval midpoint is −1.15. Both printed p values (0.463 and 0.205) are above the paper's α of .017, so both rows are non-significant under either sign reading.

Text counts. C18 compares the 254 women (84.4%) described as having a college degree or higher education with the Table 3 college-graduate row, which sums to 123 (36 + 43 + 44, or 40.9% of 301). The 254 equals that row plus the Some college row (131), so the sentence may describe some college or more, but it does not say so. C19 compares the 232 women (77.1%) with household income above $40,000 with the two Table 3 rows from $40,000 upward, which sum to 230 (76.4%).

Rows run and not sealed. Table 4 means and standard deviations were recorded as untested, since no overall values are printed to reconcile. Table 5 p values were not tested, because the mixed-model degrees of freedom are not printed, so the p values cannot be recomputed. Table 6 odds ratios all contain their printed estimates, but the odds ratios are estimates pooled over 20 imputed datasets, so they cannot be recomputed exactly from printed proportions. Five of the 45 odds ratios fall outside the range implied by the printed proportions at ±0.005 rounding, plus a 0.05 allowance: WO versus WE at 18 months (printed 0.8; implied 0.87 to 1.00), WD versus WE at 18 months (printed 1.3; implied 1.00 to 1.15), and at 30 months WO versus WD (printed 0.8; implied 1.55 to 1.73), WO versus WE (printed 0.7; implied 1.55 to 1.73) and WD versus WE (printed 1.2; implied 0.94 to 1.07). These five are reported and not sealed, since they depend on the imputation pooling.

One text figure was recomputed by hand and has no sealed check. The retention figure of 76.5% at 18 months does not match the Table 7 completers, 81 + 72 + 77 = 230 of 301 (76.4%). The 230 is not printed, so it cannot be bound to a source cell. The other two retention figures reproduce (267 of 301 is 88.7% and 216 of 301 is 71.8%).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each finding, the printed value and the value implied by the printed count and denominator were compared at the printed decimals. The implied value is the printed count divided by the printed denominator. The counts that would reproduce each printed percentage at the same denominator were also computed with the kernel's rounding rule. For the WO household and general-health cells (C08 and C09), the printed percentages reproduce at a denominator of 100. The WE race cell (C06) reproduces the printed 1% only with a count of 1, and the WE race column sums to 100 with the count 2, so that row is sealed as printed.

Two cells show that the printed numbers cannot be made consistent by one change. For C12, the WE counts sum to 74, but the printed percentages of 20.5, 73.97 and 6.8 reproduce only on 73. A total of 74 would give 72.97% for the 54 row, not the printed 73.97%. For C14, the posting row reproduces 79.2% at a denominator of 72, but the other posting row, 10 of 67, reproduces at 67 and not at 72, so no single denominator fits both rows.

For the two Table 5 rows, the sensitivity is set by the printed interval. For C16, the estimate −0.1 lies inside (−1.5 to 1.3), the phase 2 interval for the same contrast, so a lower limit of −1.5 would pass the test. For C17, the interval midpoint of −1.15 rounds to −1.2, so an estimate of −1.2 would pass. The other two contrasts in that block also give −1.2 (−0.7 minus 0.5). Neither reading is printed in the table, so both rows remain as sealed.

## Falsification Checks & Alternative Explanations

Missing data. The Data Analysis text reports two women (0.7%) missing actigraphy variables and one (0.3%) missing lipids, and gives n = 208 for women with complete data at baseline, which leaves 93 of 301 unaccounted for in the text; that gap is not sealed. The only one-woman exclusion the text supports is for baseline lipids, and the WO race, education and BMI rows of the same column reproduce at 101, so a column-wide exclusion of one woman is not supported by the printed numbers. No table footnote states a missing-data rule for these items.

Denominators. Each finding was rerun at the alternative denominators the paper could plausibly support. For C08 and C09, the printed WO percentages reproduce at 100, the WD and WE group size. The race and education rows of the same column reproduce at 101, so the paper does not use one denominator for the whole WO column. No footnote states a different denominator, so these rows stay sealed. For C14, the phase 2 total of 72 reproduces 79.2%, but the adjacent row (10 of 72) gives 13.9%, not the printed 14.9%. For C15, the planned sample size of 306 (Section 3.7) reproduces 34%, but it is a planned figure rather than the randomized or analysed count of 301, so the row stays sealed.

Table and text consistency. The percentages in Table 3 and Table 7 reproduce for the great majority of cells, and the group totals agree with the printed headers, so the findings are isolated cells or one column rather than a systematic denominator error. The C12 count sum is the only case in which a printed total disagrees with the rows.

Between-group claim. The paper concludes that the three groups did not differ in weight change. That conclusion rests on the Table 5 p values, which were not recomputed. The two sealed Table 5 rows concern non-significant contrasts under either sign reading (p = 0.463 and 0.205), so they do not change which contrasts were significant. The two text counts (C18 and C19) are baseline descriptions and do not enter the comparison. The headline finding is recorded as not affected.

## Limitations & Scope of Verdict

This verdict covers only the printed figures that could be recomputed from the cached JATS text: Tables 3, 5, 6 and 7 and the text figures sealed as C15, C18 and C19, with several other text figures recomputed by hand. It does not re-estimate any model, and it does not test the Table 5 p values, which need degrees of freedom the paper does not print. The Table 6 odds ratios were checked for containment and against the printed proportions only. The supplementary file and the ClinicalTrials.gov outcomes were not compared with the published results. The 76.5% retention figure is reported without a sealed check.

The findings are about printed numbers only. Each discrepancy is a difference between two printed values, or between a printed value and its printed count and denominator. Their cause, whether a typesetting step, a copying step or a computation step, is not determined here. The verdict does not assess the design, the statistical methods or the conclusions of the trial.

