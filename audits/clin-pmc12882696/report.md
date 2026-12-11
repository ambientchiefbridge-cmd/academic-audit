# Audit Report: Control arm overperformance in phase 3 oncology clinical trials.

- Work ID: `clin-pmc12882696`
- Track: `clinical-trials`
- DOI: `10.1002/cncr.70306`
- PMCID: `PMC12882696`
- Journal: Cancer

## Target Work & Canonical Source Anchors

- `pmc_pmc12882696` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12882696&retmode=xml` (SHA-256: `7876f58d2de7a3f6dff33f816dad890a9c6a5bca265d1d6737c28aced6cfecd5`)

The target work is a meta-epidemiological study by Nalin and colleagues, published in Cancer in 2026, that estimates how often the control arm of phase 3 oncology randomized trials performs at least 10 percent better than its pretrial estimate. The canonical source is the PMC JATS XML record named above. The study screened 771 trials registered on ClinicalTrials.gov and included 385 two-arm, superiority-design trials with time-to-event primary end points (printed in the Results text). Of these, 311 trials (81 percent) gave a pretrial control-arm estimate, and 257 of those gave a median survival estimate. Thirteen of the 257 did not report the observed control median, leaving 244 evaluable trials (printed). The article's Table 1 describes the 385 trials, and Table 2 reports multivariable logistic regression results. The cached record contains the main text and both tables; the Supporting Information files and the three figures were not used for any value in this report. Patient-level data are stated to be available only on reasonable request, so the adjusted models cannot be re-estimated from the source.

## Audited Claims & Verbatim Quotes

The audit covers three printed claims that can be recomputed from the printed counts and statistics.

Claim one is the overperformance count in the Abstract: "Of 244 RCTs that were evaluable for control arm performance, 104 (43%) exhibited overperformance." Claim two is the primary end point comparison in the Results: "57 of 102 [56%] vs. 47 of 142 [33%] RCTs [aOR, 2.43; 95% CI, 1.42-4.15; p = .001; multivariable logistic regression]". Claim three is the Thoracic row of Table 2, which reads "Thoracic 0.45 0.20-1.01 .05". The Methods define the outcome as: "we defined control arm overperformance as an observed outcome that exceeded the pretrial estimate by 10%." Each quote was extracted with the verified quote tool and carries its own XPath in proof.json.

## Deterministic Forensic Verification

Three deterministic checks were run and all three returned REPRODUCED_CLEAN.

The first check is a contingency test on the primary end point comparison. The table is [[57, 45], [47, 95]], with row totals 102 and 142 and column totals 104 and 140. All margins match the printed counts, and the table sums to 244, which equals the printed evaluable count.

The second check is a log-scale midpoint and p-value test on the overall survival adjusted odds ratio, 2.43 with CI 1.42 to 4.15 and p = .001. The geometric midpoint of the CI is 2.4276, which rounds to 2.43. The Wald p-value implied by the CI is 0.0012, which rounds to .001.

The third check applies the same test to the Thoracic row of Table 2, 0.45 with CI 0.20 to 1.01 and p = .05. The geometric midpoint is 0.4494, which rounds to 0.45. The implied p-value is 0.0533, which rounds to .05 under the printed rounding of the CI.

Outside the tool, I checked every percentage in Table 1 against its printed count over 385. All 17 rows equal the integer rounding of count divided by 385. The site, stage, treatment, and end point counts each sum to 385. The outcome categories sum as well: 104 overperforming, 75 expected, and 65 underperforming trials sum to 244, and the printed percentages 43, 31, and 27 are the rounded values of 42.6, 30.7, and 26.6 percent of 244.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain of printed quantities that the audit follows. The printed pretrial estimate is compared with the observed control median, the ratio is converted to a percentage, and trials above the 10 percent threshold are counted. The counts in that chain sum to the printed evaluable total, so no trial appears to be missing from the outcome categories.

For the unadjusted two-by-two table, the odds ratio is 2.56 with a Wald 95 percent CI of 1.52 to 4.33, and the Pearson chi-square without continuity correction is 12.60 (p = 0.0004). These are derived values. The printed adjusted odds ratio of 2.43 lies inside the unadjusted interval, which is consistent with a modest adjustment, but the adjusted model itself was not reproduced.

The rounding bounds for the reported p-values were computed directly. For the overall survival row, the printed estimate and CI bounds imply a p-value between 0.0011 and 0.0013. For the Thoracic row, the implied p-value lies between 0.046 and 0.061. For the continuous ratio row (aOR 0.989, CI 0.981 to 0.998, p = .015), the implied Wald p-value is 0.0116 at the central estimate and falls between 0.005 and 0.023 under the rounding bounds, so the printed p = .015 is within the range. The same bounding for the Heme row (aOR 0.54, p = .16) gives an interval of 0.159 to 0.185, which contains the printed value.

The printed percentages follow directly from the printed counts: 57 of 102 rounds to 56 percent and 47 of 142 rounds to 33 percent. No count other than the printed pair is needed to reproduce those two percentages.

## Falsification Checks & Alternative Explanations

The margin, midpoint, and p-value checks are internal-consistency tests. They would not detect a set of counts that is wrong but internally consistent, and they do not test the causal interpretation in the Discussion. The Discussion attributes the end point difference to postprogression therapies and crossover, but the paper reports that only 19 trials discussed crossover. Those explanations were not tested here.

The Discussion states that "more than one third of RCTs demonstrated overperformance." The printed count of 104 is 27.0 percent of 385, 33.4 percent of 311, and 42.6 percent of 244. The denominator for that sentence is not stated. This discrepancy was noted but not counted against the verdict, because the Abstract and Results state the denominator of 244 explicitly.

The Results describe a Sankey diagram and a distribution figure. Neither figure was used to derive a value, so no figure-reading uncertainty enters the verdict.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic and internal consistency of the printed counts, percentages, confidence intervals, and p-values that appear in the main text and tables of the cached JATS record. It does not establish that the overperformance estimates are correct, because the pretrial estimates and observed medians were not independently extracted from the trial reports. It also does not re-estimate the multivariable logistic regressions, because the trial-level dataset is not public and the directed acyclic graph adjustment sets are given only in a supplement that is not in the cache.

The verdict is REPRODUCED_CLEAN for the three checks listed in proof.json. Two of the three checks use Wald-scale reconstruction of p-values from printed CIs, which assumes that the authors used a Wald test. This assumption is consistent with the printed values in every case checked, but it is an assumption and is recorded here as such. No figure was read, and no value in this report came from a figure image.
