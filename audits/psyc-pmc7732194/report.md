# Audit Report: Skin-interfaced wearable microfluidic system with sweat rate and chloride analytics for sports science

- Work ID: `psyc-pmc7732194`
- Track: `psych-behavior` (as assigned by the repository)
- PMCID: `PMC7732194`

## Target Work & Canonical Source Anchors

The audited source is the PMC JATS XML record for PMC7732194 (`pmc_pmc7732194`), cached from the NCBI efetch endpoint. The article describes a roll-to-roll manufactured, skin-interfaced microfluidic patch with colorimetric sensors and a smartphone image-analysis app. It reports validation against an absorbent-patch reference in athletes (trials 1 and 2a, n = 43 and n = 45), a day-to-day reliability subset (n = 12), and a whole-body sweating-rate prediction model in 312 athletes (trial 3). The article is registered as NCT04240951. The article has one main table (Table 1, day-to-day variation) and figures 1 to 6. The supplementary material (Figures S1 to S3, Tables S1 and S2) was not downloaded and was not retrieved, so the participant-flow counts were taken from the article text.

The precheck found no published correction or retraction notice for this article, and no prior-scrutiny record was written.

## Audited Claims & Verbatim Quotes

Four checks are sealed. Each rests on a verbatim passage from the cached source:

1. Trial 1, regional sweating rate: "regional sweating rate (r = 0.83, P < 0.0001)", with sample size "n = 43 subjects" in the same passage.
2. Trial 2a, regional sweating rate: "regional sweating rate ( r = 0.90, P < 0.0001; Fig. 4A )", with sample size "Microfluidic patch results ( n = 45 subjects)".
3. Figure 5C, regional versus whole-body sweat chloride: "( n = 45 subjects: r = 0.93, P < 0.0001 )".
4. Figure 5B, absolute whole-body sweating rate: "absolute (liters per hour, r = 0.73, P < 0.0001; Fig. 5B )", with sample size "( n = 45 subjects )" from the Figure 5 paragraph.

The methods passage "Pearson product-moment correlations were conducted to determine the relations between the microfluidic patch and absorbent patch and between regional and whole-body measures of sweating rate and sweat [Cl−]" is the methods quotation for all four checks.

## Deterministic Forensic Verification

Sealed checks (4 run, 4 passed, 4 sealed). Each is a Pearson correlation with a printed P value and a printed sample size, tested as a two-tailed t-based p value for r with n - 2 degrees of freedom:

- Check 1 (r = 0.83, n = 43): p = 5.9e-12 (rounding bounds of r, 0.825 to 0.835, give 3.4e-12 to 1.0e-11). Printed P < 0.0001 holds.
- Check 2 (r = 0.90, n = 45): p = 4.2e-17 (bounds 1.5e-17 to 1.1e-16). Printed P < 0.0001 holds.
- Check 3 (r = 0.93, n = 45): p = 2.6e-20 (bounds 5.7e-21 to 1.1e-19). Printed P < 0.0001 holds.
- Check 4 (r = 0.73, n = 45): p = 1.3e-08 (bounds 9.0e-09 to 1.8e-08). Printed P < 0.0001 holds.

The sample sizes are printed in the same passages as the correlations (or in the immediately preceding sentence for checks 2 and 4). The sample sizes are the analysed samples stated in the results (43, 45 and 45).

Rows run by hand and not sealed:

- Trial 1, sweat chloride, r = 0.84 (n = 43, P < 0.001). Recomputed p is 1.9e-12, which is consistent with the printed P. The Figure 3B legend says the absorbent chloride series was log-transformed for that correlation. The transformed series is not printed, so the correlation is not sealed.
- Trial 2a, sweat chloride, r = 0.93 (n = 45, P < 0.0001, Fig. 4B). The methods name Spearman correlation for Fig. 4B. The Pearson test cannot be applied to that statistic, so it is not sealed. For reference, the Pearson p at r = 0.93 and n = 45 is 2.6e-20.
- Whole-body sweat chloride versus sodium, r = 0.99 (n = 45, P < 0.0001). Recomputed p is 3.3e-38. The methods name Pearson correlation for regional and whole-body measures but do not name this pair, so the test is not stated for this correlation and it is not sealed.
- Body-surface-area-normalized whole-body sweating rate, r = 0.71 (n = 45, P < 0.0001). Recomputed p is 4.7e-08, consistent with the printed value. It shares the sample and test of the sealed absolute-rate check, so it is not sealed separately.
- Outlier-removed correlations (r = 0.73 and 0.82 in trial 1; r = 0.70 and 0.71 in Figure 5). Their sample sizes are not printed. Subtraction gives 42 or 44, but the article does not state which, so these are not sealed.

Table 1, day 1 versus day 2 reliability (n = 12 stated in the methods; paired t tests stated in the statistics section). The printed SD of the differences allows a recomputation of each paired t-test p value, using t = mean difference / (SD / sqrt(12)) with 11 degrees of freedom:

- Microfluidic sweating rate: mean difference 0.17, SD 0.30, t = 1.96, p = 0.075. Printed 0.08. Over the rounding bounds of the mean and SD, p ranges from 0.064 to 0.088. Reproduces.
- Absorbent chloride: mean difference 1.2, SD 6.0, t = 0.69, p = 0.503. Printed 0.50. Over the rounding bounds of the mean and SD, p ranges from 0.482 to 0.524. Reproduces.
- Absorbent sweating rate: mean difference 0.00, SD 0.19, t = 0.00, p = 1.00. Printed 0.73. Over the rounding bounds (mean within plus or minus 0.005, SD within plus or minus 0.005), p ranges from 0.927 to 1.000. Does not reproduce. A p of 0.73 would need a mean difference of about 0.02, which would print as 0.02, not 0.00.
- Microfluidic chloride: mean difference -1.2, SD 8.5, t = -0.49, p = 0.634. Printed 0.60. Over the rounding bounds, p ranges from 0.618 to 0.650. Does not reproduce.

These two values do not reproduce under the stated paired t-test. They are unsealed for two reasons. No kernel check can test them: no mode accepts a mean and an SD of paired differences, and the paper prints no t value or SE to bind. The paper also says that data were "natural log-transformed to meet assumptions before analyses" where they were not normal, and does not say whether that covers Table 1, so the exact test behind each p value is not certain.

Other statistics that could not be recomputed: the paired-test p values for the trial 1 means (1.42 ± 0.60 versus 1.04 ± 0.33, P < 0.0001; 21.4 ± 14.1 versus 20.0 ± 12.4, P = 0.11), the trial 2a means (1.99 ± 1.22 versus 1.55 ± 0.68, P < 0.0001; 37.8 ± 23.3 versus 36.7 ± 23.7, P = 0.32), and the whole-body reliability p value (1.07 ± 0.50 versus 1.09 ± 0.49 liters/hour, P = 0.47). The SD of the paired differences is not printed for any of them.

Participant flow (count arithmetic, not substantive): 55 enrolled, 1 excluded for oversaturation and 11 excluded for device failure, 43 analysed (55 - 12 = 43; 11 of 55 is 20%). Trial 2a: 49 enrolled, 4 excluded, 45 analysed. Trial 3: 346 enrolled, 11 excluded for equipment and 23 for patch failure, 312 analysed (346 - 34 = 312). The field and laboratory totals (198 and 114) sum to 312. Subject counts by sex (194 male and 118 female) sum to 312. These sums reproduce, but the article prints them as totals and no denominator conflict was found.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No counterfactual value was needed because no sealed check failed. Sensitivity to rounding: each sealed r can move by half a unit in its second decimal (plus or minus 0.005) without changing the printed P < 0.0001 decision. The full ranges are given in the deterministic section.

The two non-reproducing Table 1 p values would be reproduced only by a mean difference and SD of differences different from those printed. For the absorbent sweating rate, a p of 0.73 requires |t| about 0.35, which means a mean difference of about 0.02 at SD 0.19, outside the printed rounding.

Values derived from printed numbers: all p values, rounding bounds, and the counts. Values printed in the source: every r, n, P value, mean, SD and count used as an input. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

Alternative explanation 1, Spearman rather than Pearson. Figure 4B and its statistic are described as Spearman in the methods, so the Pearson test was not applied to it. The sealed correlations (Figure 4A, Figure 5B and Figure 5C) are described in the Pearson passage.

Alternative explanation 2, log transformation. The methods say data were log-transformed where non-normal. Figure 3B states that the absorbent chloride series was log-transformed. No sealed check uses that series.

Alternative explanation 3, the outlier. Sensitivity analyses with the outlier removed are reported in the article (r = 0.73 and 0.82 in trial 1; r = 0.70 and 0.71 in Figure 5). Their sample sizes are not printed, so they are not sealed. The sealed full-sample values are reported as printed.

Alternative explanation 4, the Table 1 test. The Table 1 p values could come from a test other than the stated paired t-test. The methods state paired t-tests for reliability, and under that test two of the four p values do not reproduce. No other test is named for reliability. A paired t-test on log-transformed values could give different p values from the same table, and the paper does not say whether one was used.

Pre-audit scrutiny: none was found in the precheck for this article.

## Limitations & Scope of Verdict

The audit used the cached JATS XML for the article text and tables. The supplementary figures and tables (S1 to S3, Table S1 and Table S2) were not downloaded and were not retrieved. The reliability subset (n = 12) and the participant flows were checked from the article text only.

The verdict REPRODUCED_CLEAN is limited to the four sealed correlation checks. These are recomputations of printed r values from printed sample sizes and printed P values, and they show that the printed statistics are internally consistent. They do not show that the devices measure sweat accurately, and they do not test the prediction models.

The verdict does not cover the two Table 1 paired-test p values that do not reproduce (absorbent sweating rate and microfluidic chloride), which are recorded above as unsealed discrepancies, and does not cover the unrecomputable paired-test p values, the Spearman and log-transformed correlations, or the supplementary material. Nothing in this report asserts intent on the part of the authors.
