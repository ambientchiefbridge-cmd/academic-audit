# Audit Report: The power of women's and men's Social Networks to catalyse normative and behavioural change: evaluation of an intervention addressing Unmet need for Family Planning in Benin.

- Work ID: `appl-pmc8988370`
- Track: `applied-econ`
- DOI: `10.1186/s12889-022-12681-4`
- PMCID: `PMC8988370`
- Journal: BMC public health

## Target Work & Canonical Source Anchors

The target is a 2022 BMC Public Health article evaluating the Tokponon Jikuagou social-network intervention on unmet need for family planning in Benin. The design is a pre/post cross-sectional evaluation with a comparison group: Ouemé Department received the intervention and Atlantique Department served as comparison. The article reports baseline samples of 1,043 women and 1,030 men (May 2015) and endline samples of 1,046 women and 1,045 men (September 2016). The canonical source is the JATS XML of the article from NCBI E-utilities (`pmc_pmc8988370`, SHA-256 `cfbcbdd909c195451039dc5a25fed05c7da1310cb500850ae16591bab60bf843`). The article has five tables and two figures. The figures were not analysed. The supplementary survey instruments and supplementary files were not retrieved, so this audit relies on the printed text and tables only.

Every number below is either printed in the article or derived from printed numbers by the author of this audit. Derived values are labelled as such. No figure image was read.

## Audited Claims & Verbatim Quotes

The audit tested the following printed quantities against one another and against their own counts and intervals:

- Table 1, sample sizes by department, village size and sex, and their totals.
- Table 3, baseline and endline percentages for both arms and sexes, and the printed percentage-point change for each row.
- Table 4, adjusted odds ratios with 95% intervals for three activity exposures, for both sexes and fifteen outcomes.
- Table 5, arm counts (n) for the difference-in-differences models, compared with the printed totals in Table 2 and with the counts in the Results text.
- The Results text on men's modern-method use: the text states that use "significantly decreased in intervention sites from baseline to endline, compared to comparison sites (-19.3%; p < 0.001)".

The Results text on baseline counts states "At baseline, 519 women and 505 men were surveyed in Ouemé, and 524 women and 525 men were interviewed in Atlantique." Table 3 prints men's modern-method use as "20.6 | 21.0 | 20.2 | 38.9 | 19.1***", where the last value is the printed percentage-point change (intervention minus comparison).

## Deterministic Forensic Verification

Rows run: 30 printed percentage-point changes in Table 3 (15 rows by 2 sexes), recomputed from the four printed percentages in each row. 90 printed odds ratios with intervals in Table 4, each tested for containment and for the position of the point on the log scale of its interval. Table 5 arm counts for four cells, tested against Table 2 totals. Table 1 sums: all row and column totals reproduce exactly, and these count-only sums are not counted as substantive. Table 2 percentages were not individually recomputed because the article prints no counts and no test statistics that can be recomputed.

Sealed as FINDING_CONFIRMED: five checks.

- Men's modern-method change: -19.3 in the text and 19.1 in Table 3.
- Men at baseline in Table 5: 526 + 522 = 1,048 against 1,030.
- Men at endline in Table 5: 504 + 523 = 1,027 against 1,045.
- Table 4, women, IPC, perceived met need: odds ratio 9.51 with 95% interval 0.30 to 0.86. The point lies outside its own interval. The geometric midpoint is 0.508 (derived).
- Table 4, women, IPC, discussed with spouse how to obtain a method: odds ratio 5.04 with 95% interval 3.93 to 7.43. The geometric midpoint is 5.40 (derived), so the point lies 6.7% below it. The other intervals in Table 4 are symmetric on the log scale, and the article names no asymmetric method.

Sealed as REPRODUCED_CLEAN: two cross-table count reconciliations for women at baseline (524 + 519 = 1,043) and at endline (523 + 523 = 1,046). These do not change the verdict.

Not sealed, with reasons:

1. Table 3, four percentage-point changes whose printed value differs from the value recomputed from the printed cells by more than the 0.2 tolerance for a difference of two changes: women's "Asked friends or family members" (computed +41.2, printed +41.9, gap 0.7); men's "Currently using modern method" (computed +18.3, printed +19.1, gap 0.8, already sealed as a text mismatch); men's "Perceived met need for FP" (computed -23.6, printed -12.9, gap 10.7); and men's "Discussed with spouse how to obtain a modern method" (computed +10.0, printed +8.9, gap 1.1). The kernel has no mode for a difference between two percentage changes, and the cell counts are not printed, so no sealed check is possible. The men's perceived-need row is the largest gap; its printed -12.9 matches the Results text (-13%), while its printed cells do not.
2. Table 3, men's "Intention to use FP in the future": computed -2.2, printed -2.4, gap exactly 0.2. This is at the tolerance boundary and is not treated as a failure.
3. Table 4, women's "Comfortable talking with partner about FP use" through IPC: printed star ** with interval 1.83 to 3.50. The Wald standard error on the log scale gives z = 5.61 and two-sided p of about 2 x 10^-8, which would earn three stars. Stars are thresholds, and no kernel mode tests star levels, so this is not sealed. The other 89 odds ratio intervals were checked by containment and by the midpoint test, and only the two sealed rows fail.
4. Table 5, difference-in-differences odds ratios and their stars: no standard errors or intervals are printed, so the statistics cannot be recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the sealed mismatches with the cross-table counts they use. For the 9.51 row, a 95% interval contains its own point estimate under any standard method, so the printed interval cannot be the interval for 9.51. The printed value lies 8.65 units above the upper limit of 0.86 and is 11.1 times that limit (9.51 / 0.86 = 11.06). Reading the printed value as 0.51 would place it inside the interval. That is a hypothesis about a misprint and is not used to clear the row.

The men's modern-method check sets the Results text against Table 3. Under the stated convention, the text's -19.3 and the table's 19.1 differ in sign and by 0.2. Recomputing from the Table 3 cells gives +18.3 (derived), and recomputing from the text's rounded levels gives about -19 (derived). No reading of the printed values makes the two passages agree.

The men's baseline flow check sets Table 5's two arms against the Table 2 total. The arms sum to 1,048 (derived), an excess of 18 over 1,030, or 1.7% (derived). The comparison arm exceeds the 525 surveyed by one, and the intervention arm exceeds the 505 surveyed by 17 (derived from the Results text). A model sample cannot contain more respondents than were surveyed, so the excess cannot be an exclusion effect.

The endline check has a shortfall of the same size, 18. The four Table 5 counts sum to the printed men total N = 2,075, which is also 1,030 + 1,045, so no respondent was excluded. Pairing the same four counts as 526 + 504 = 1,030 and 522 + 523 = 1,045 (derived) matches both survey totals, which suggests that 504 and 522 are printed in each other's place.

## Falsification Checks & Alternative Explanations

For the 9.51 row, the table footnotes and the methods statement were read. The footnote states 95% intervals for adjusted odds ratios with the same covariates for every model, and the methods state that all models controlled for the same covariates. The row's other women's odds ratios for this outcome are 0.38 and 0.30, both inside their intervals, and the text describes lower perceived unmet need among exposed women. Neither the footnote nor the methods offers a reading under which 9.51 is inside 0.30 to 0.86.

For the men's modern-use check, the matched context was confirmed: both passages describe the same intervention-minus-comparison change, in percentage points, bivariate, with no covariates named. The alternative of a different sign convention was rejected because both passages use intervention minus comparison. The alternative that the text uses a different analysis was rejected because the text gives the same endpoint and time, and its own underlying levels also differ from the Table 3 cells.

For the men's baseline check, the matched context was confirmed. Table 2 and the Results text both print 1,030 men at baseline. The alternative of exclusions was tested against the direction of the mismatch: exclusions lower a count and cannot raise the arm sum above the printed total. The alternative of a different denominator was tested by rerunning the flow with 1,048, which passes, but no printed total equals 1,048 for men at baseline.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text of the JATS XML, the only source retrieved. The figures, the supplementary survey instruments and the supplementary files were not retrieved, so any count or definition printed only there could not be checked. The verdict does not assess the causal design, the choice of covariates, the parallel-trends assumption, or whether the intervention caused the changes. The findings are arithmetic and cross-reference mismatches and do not say which printed value is correct. The Abstract makes no claim about men's current modern-method use, the Table 5 arm counts or the two odds ratios, so the sealed findings do not affect the headline claims. Four Table 3 differences are reported as unsealed because the kernel has no mode for them. The verdict is FINDING_CONFIRMED because at least one deterministic mismatch was sealed.
