# Audit Report: Apparent Effects of Opioid Use on Neural Responses to Reward in Chronic Pain.

- Work ID: `psyc-pmc6610070`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-019-45961-y`
- PMCID: `PMC6610070`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc6610070` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6610070&retmode=xml` (SHA-256: `892fc5b00e40517b552ebf5ea441685493fd16977107dd5a269214b1d9f32f2c`)

The target is a 2019 Scientific Reports article comparing fMRI responses to a monetary incentive delay task in three groups: 17 women with fibromyalgia taking opioids, 17 women with fibromyalgia not taking opioids, and 15 healthy female controls. The paper reports nucleus accumbens (NAcc) and medial prefrontal cortex (MPFC) region-of-interest betas analysed with one-way ANOVAs across the three groups, behavioural ratings and reaction times analysed with two-way ANOVAs, and correlations between brain and questionnaire measures. The cached JATS XML contains three tables and four figures. The S3 and media manifests list four figure URLs, but no figure image was present in the cache and none was read, so no value in this report was taken from a figure image. The Supplemental Information was not retrieved into the cache.

Participant flow was checked against the Introduction and Table 1. The text reports 17 control, 18 non-opioid fibromyalgia and 19 opioid fibromyalgia participants who signed consent, with 5 exclusions (2 controls, 1 non-opioid, 2 opioid). This gives 15, 17 and 17 analysed, or 49 in total. Forty-nine analysed participants minus three groups gives 46, which matches the printed df2 of F(2,46) in the one-way ANOVAs.

## Audited Claims & Verbatim Quotes

Five printed significance tests were verified. Three are one-way ANOVA F statistics for ROI betas: "[F(2,46) = 6.1, p = 0.005]" for MPFC reward anticipation, "[F(2,46) = 9.8, p < 0.001]" for MPFC non-loss outcome, and "[F(2,46) = 1.3, p = 0.286]" for NAcc reward anticipation. Two are Pearson correlations with N = 30: "r = 0.507, p = 0.004, N = 30" for MPFC non-loss outcome with the BAS drive subscale, and "r = 0.397, p = 0.030, N = 30" for MPFC reward anticipation with the BAS reward responsiveness subscale.

The Methods state the ROI comparison method as "The extracted beta values were compared among groups using ANOVA (SPSS)." The correlation method is stated as "tested across the two fibromyalgia groups (2-tailed, bivariate, Pearson correlation, SPSS)". These two sentences are used as the methods quotes, which is why these five checks can name their test family.

## Deterministic Forensic Verification

All five checks returned REPRODUCED_CLEAN. For the three F tests, the recomputed p-values from the printed F and df (2, 46) are 0.0045, 0.0003 and 0.282. For the two correlations, the derived t(28) values are 3.112 and 2.289, with recomputed two-tailed p-values of 0.0042 and 0.0298. Each printed p-value lies inside the range obtained by applying rounding bounds to the printed statistic. The bounds were computed, not asserted: for F = 6.1 the p lies between 0.0043 and 0.0047; for F = 1.3 between 0.269 and 0.296; for r = 0.507 between 0.0042 and 0.0043; for r = 0.397 between 0.0296 and 0.0301.

Several other printed values were examined and not counted. Each is described in the falsification section. The main ones are an arousal group effect whose printed df does not match its printed p-value, a trend-level correlation whose printed p-value does not match its coefficient, and a t-test df that does not match the printed sub-group sizes.

Table 2 gives group means and SDs but no F statistics. A one-way ANOVA recomputed from the printed age means and SDs (n = 15, 17, 17) gives F(2,46) = 1.53 and p = 0.228 at face value, with rounding bounds of 0.211 to 0.246. The printed age p = 0.237 lies inside that range. This is a derived consistency check and was not counted as a verified check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The verdict would change if a printed p-value fell outside the range reproduced from its printed statistic and df. In the five counted checks, none does. The sensitivity analysis is therefore about how far rounding alone can move each recomputed value. For the MPFC reward anticipation test, the printed p = 0.005 requires the unrounded p to lie between 0.0045 and 0.0055, and the recomputed value of 0.0045 sits at the lower edge of that interval, so the match depends on rounding in the favourable direction; the range from the F bounds is 0.0043 to 0.0047, which overlaps the printed interval. For the NAcc reward anticipation test, the printed p = 0.286 lies inside a range of 0.269 to 0.296 derived from the F bounds.

The sensitivity analysis for the arousal group effect is different. The printed F(2,215) = 4.5 with p = 0.017 is not reproduced at the printed df. At F = 4.45, 4.50 and 4.55 with df (2, 215), the p-values are 0.0128, 0.0122 and 0.0116. The printed p = 0.017 is approached only at df2 between 43 and 49, where the recomputed p at F = 4.5 runs from 0.0168 down to 0.0161. The printed denominator of 215 equals 43 multiplied by 5, which is the within-subject cue error df for 46 subjects. The between-subject group effect would have a df of 43 for 46 subjects or 46 for 49 subjects. No significance decision changes under either value, since both p-values are below 0.05. This relationship is described here and not counted as a finding.

## Falsification Checks & Alternative Explanations

No counted check returned a defect verdict, so the required falsification fields were supplied only as methods quotes. The falsification analysis concerns three uncounted discrepancies.

First, the arousal and valence ratings were analysed with a two-way ANOVA (Methods; Figure 1 legend). The group effects are printed with df (2, 215), (2, 225) and (2, 230), which are multiples of 5 and so appear to be within-subject error df. The N used for the ratings is not stated. A benign explanation is that the group effect was tested with the cue error term, which would be a reporting choice rather than an error in the p-value; the printed p-value for arousal is nonetheless not reproduced at the printed df. The valence group effect (F(2,215) = 0.2, p = 0.840) is consistent with rounding of F: its recomputed p runs from 0.779 to 0.861 across F = 0.15 to 0.25, which contains 0.840. The reaction time group effect (F(2,225) = 0.5, p = 0.638) is also consistent: its recomputed p runs from 0.578 to 0.638 across F = 0.45 to 0.55, and the printed value sits at the upper edge of that range.

Second, the Results report a trend-level correlation between MPFC non-loss outcome and BAS fun seeking as "p = 0.365, r = 0.047, N = 30". At N = 30 the coefficient 0.047 gives a two-tailed p of 0.805. A printed p of 0.365 corresponds to r of about 0.171. The paper does not say which value is wrong. The correlation is uncorrected, does not meet the paper's corrected threshold of p < 0.007, and the Discussion describes fun seeking as positively correlated with MPFC non-loss outcome response. Because the printed coefficient and p-value cannot both be correct, this is recorded as a discrepancy and not counted.

Third, the active versus inactive opioid comparison is reported as t(14) = 0.8, p = 0.433, with the text stating 8 active and 9 inactive participants out of 17. Independent-samples df for 8 and 9 would be 15, not 14. The recomputed p for t(14) = 0.8 is 0.437, with rounding bounds of 0.410 to 0.466 that contain the printed value, so the p-value itself is consistent. One possible explanation is a participant with missing beta values; the paper does not state this.

Two alternative explanations for the verified results were considered. The MPFC and NAcc F tests use df (2, 46), which requires the between-subject model to be the one reported; the methods quote is consistent with a one-way ANOVA across groups. The correlations use the printed N of 30 and Pearson's test, and the printed p-values match that df. The opioid-dose exploratory correlations (for example r = 0.483, p = 0.049, N = 17; recomputed p = 0.0495) are consistent with their printed p-values, but the Methods do not name a test for them, so they were not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for five printed significance tests: three one-way ANOVA F statistics on ROI betas and two Pearson correlations with N = 30. It does not cover the whole-brain analyses, the Tukey post-hoc p-values, the reaction time and accuracy tests beyond the group effects described above, the arousal and valence ratings beyond their printed p-values, or the Supplemental Information, which was not retrieved. No raw fMRI data or participant-level data were in the cache, so no ROI beta was recomputed from source images, and no figure image was read.

The verdict does not evaluate the substantive interpretation that opioid use is associated with more normalized MPFC responses. That interpretation depends on group differences of modest size (N = 49 analysed across three groups), on a sample in which, as the paper notes, the opioid group also took more non-opioid medication (Table 3), and on exploratory and uncorrected findings that the paper itself labels as preliminary. Those limitations are outside a deterministic recomputation of printed statistics.
