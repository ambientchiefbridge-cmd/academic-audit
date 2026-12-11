# Audit Report: Time Out-of-Home and Cognitive, Physical, and Emotional Wellbeing of Older Adults: A Longitudinal Mixed Effects Model

- Work ID: `appl-pmc4593630`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0139643`
- PMCID: `PMC4593630`
- Journal: PLoS One (2015)

## Target Work & Canonical Source Anchors

- `pmc_pmc4593630` (`jats_xml`): cached full text at `.desk/cache/appl-pmc4593630/PMC4593630_fullText.xml`, parsed for Tables 1 and 2, the Methods, and the Results text.

The target is an observational analysis of 85 community-dwelling older adults who lived alone, drawn from two Portland cohorts. Daily time out-of-home in hours was measured by an in-home sensor platform over up to one year. The main model is a longitudinal tobit mixed-effects regression with bootstrap confidence intervals (1000 replicates) on cognitive status, pain, walking speed, loneliness, low mood, and contextual variables. Table 2 is the central result. Table 1 gives baseline comparisons between participants with and without a loneliness score. No registry record is attached to this paper. No figure value is used in this report; Figure 1 and Figure 2 were not used.

## Audited Claims & Verbatim Quotes

The Methods state: "Confidence intervals for the parameter estimates were determined using 1000-fold bootstrap replicates."

The Results state for cognitive status: "those with a CDR score of 0.5 (indicating Mild Cognitive Impairment) spent an average of 1.67 hours more inside the home than those with no cognitive impairment," and "these individuals were 12% less likely to leave the home at all on any given day as compared to those with CDR 0."

The Results describe the sample: "The average age was 86.2 ± 6.9 years; 85% of the cohort was female and 84% was white," and "Because our recruitment targeted retirement communities, 72% of the cohort lived in a retirement community for older adults."

The Methods state about Table 1: "Participants who completed the survey were younger than those who did not, but were the same on all other demographic variables."

Table 2 prints the CDR row as "CDR -1.687 *** -1.557 0.867 0.150 -12.82 -2.220 -1.631", and the pain row as "Pain Level -0.123 *** -0.099 0.992 0.017 -7.31 -0.156 -0.090". Table 1 prints "CDR Score 0.048" and rows "0 35 40 75" and "0.5 8 2 10".

## Deterministic Forensic Verification

Four checks were run with the kernel. Two returned REPRODUCED_CLEAN (the pain row of Table 2 and the CDR missingness contingency in Table 1). One returned REGRESSION_CI_STAT_IMPOSSIBILITY (the CDR row of Table 2). The overall verdict follows the confirmed defect and is provisional.

1. `regression_consistency`, CDR row of Table 2. Printed beta -1.687, SE 0.150, z -12.82, 95% CI -2.220 to -1.631. The derived beta/SE is -11.25 (rounding bounds -11.21 to -11.28). The interval centre is -1.925 (derived), and the symmetric interval beta plus or minus 1.96 SE is -1.981 to -1.393, so the printed lower and upper limits differ from it by 0.239 and 0.238. The half-width divided by 1.96 is 0.150, matching the printed SE. The printed z and interval centre both imply an estimate near -1.92 (z times SE = -1.923).
2. `regression_consistency`, pain row of Table 2. Printed beta -0.123, SE 0.017, z -7.31, 95% CI -0.156 to -0.090. The derived beta/SE is -7.24 (bounds -7.00 to -7.49), which contains the printed z. The centre is -0.123, and the half-width over 1.96 is 0.0168, which rounds to 0.017.
3. `contingency`, CDR missingness in Table 1. Printed counts give a 2x2 table with row totals 75 and 10. Pearson chi-square without continuity correction is 3.922 (1 df), p = 0.0477, which rounds to the printed 0.048. Fisher exact two-sided p is 0.0887, which does not round to 0.048.

Values in this section are printed (Tables 1 and 2, with the Table 2 coefficient and interval values), or derived (all z ratios, centres, bounds, and p-values). No value was read from a figure image.

Several further observations were recorded and not counted as defects. Table 1 gender p = 0.778 matches an uncorrected chi-square (0.7784; Fisher exact is 1.0). Table 1 race p = 0.469 matches a 2-df chi-square (0.4688). The Table 1 education p = 0.652 does not match the 4-df chi-square on the printed counts (chi-square 2.566, p = 0.633). The Table 1 age p = 0.009 does not match a two-sample t-test from the printed means and SDs (t = 2.30, normal-approximation p = 0.021); the test is not named, so this is recorded only. In Table 2 the Time coefficient (z = 2.02, two-sided p = 0.0434) has a 95% interval of 1.37E-5 to 9.10E-4 that excludes zero but carries no significance mark under the table's own convention.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram places the printed CDR coefficient, the printed interval, the interval centre implied by the printed z and interval, and the symmetric interval that the printed coefficient and SE would give. The printed interval lies to the left of the coefficient's symmetric interval. A printed coefficient of about -1.92 with the same SE would reproduce both the printed z (-12.82) and the printed interval, while the printed coefficient of -1.687 reproduces neither. The printed coefficient matches the abstract's -1.69 at two decimal places. The Results text's "1.67 hours" is outside the rounding range of the printed coefficient (1.6865 to 1.6875) and is not the printed Tout|Out value (1.557).

Several text values were compared with the printed Table 2 and Table 1 values. The text states a 12 percent lower probability of leaving the home for CDR 0.5. The printed P(out) of 0.867 implies a reduction of 13.3 percent (rounding bounds 13.25 to 13.35 percent). The text states a 37-second decrease per cm/s of clinical walking speed. The printed Tout|Out coefficient (-0.006 h) gives 21.6 seconds and the printed beta (-0.008 h) gives 28.8 seconds, with rounding ranges of 19.8 to 23.4 and 27.0 to 30.6 seconds. The text's pain effect of 5.9 minutes per unit (Tout|Out -0.099 h gives 5.94 minutes), the loneliness effect of 1.29 hours over 35 points (-0.037 h per point gives 1.295 hours), and the low-mood effect of 25 minutes (-0.420 h gives 25.2 minutes) agree with the printed values. The reported 463,296 hours of monitoring divided by 24 gives 19,304 days, or 227.1 days per participant, which agrees with the text's 227 days. The text's 21,364 days of final data multiplied by 24 gives 512,736 hours, which does not reconcile with 463,296 hours. The text gives 85 percent female, while Table 1 gives 74 of 85 (87.1 percent). The text gives 72 percent in retirement communities, while Table 1 gives 60 of 85 (70.6 percent). The text gives the mean age as 86.2 with SD 6.9, while Table 1 and the abstract give 86.36 with SD 6.79.

## Falsification Checks & Alternative Explanations

The required falsification fields for REGRESSION_CI_STAT_IMPOSSIBILITY were run. The table footnotes were checked: they define significance marks only and do not state an interval method for individual rows. The methods quote is the sentence stating that 1000-fold bootstrap replicates were used for confidence intervals.

The main alternative explanation is a bootstrap percentile interval, which need not be symmetric about the point estimate. That explanation does not account for the whole table. Every other printed row of Table 2 has an interval centre within rounding of its coefficient (including the walking-speed row at -0.007 against -0.008 and the temperature row at 0.000 against -0.001), so the CDR row is the only row whose interval centre differs from its coefficient by more than rounding. A second alternative is a transcription error in the CDR z or interval values. The coefficient itself matches the abstract's -1.69, so a single transcription error in the coefficient is less consistent with the printed text than an error in the z and interval.

The contingency result depends on the test used for Table 1, which the Methods do not name. The printed CDR and gender p-values match uncorrected chi-square tests, not Fisher exact tests. The reviewer should check the authors' analysis code if it is available. Data are restricted under the paper's data availability statement, so the model could not be refitted from raw data.

## Limitations & Scope of Verdict

The verdict covers Table 1, Table 2, and the Results text of this paper only. The overall verdict is FINDING_CONFIRMED and is provisional. Its basis is one internal inconsistency in the CDR row of Table 2, and the bootstrap interval method for that row was not reported. The raw data are restricted and were not available, so no model was refitted. The Table 1 tests are not named, and the education and age p-values were recorded without being counted. The text-to-table differences listed above are recorded as observations, not as defects. No conclusion is drawn about the authors' intent, and the verdict concerns only the arithmetic of the printed values.
