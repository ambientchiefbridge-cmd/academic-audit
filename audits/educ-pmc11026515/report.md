# Alpha neurofeedback training improves visual working memory in healthy individuals

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC11026515/) published in NPJ science of learning (2024, [DOI 10.1038/s41539-024-00242-w](https://doi.org/10.1038/s41539-024-00242-w)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

This study compares a feedback training program and a control condition. I checked the results for alpha amplitude within sessions and across days, three signal measures, accuracy in the modified Sternberg task, block tapping and color recall with and without interference. For the final two tasks I distinguished the comparison over all visits from later comparisons between visits.

## Audited Claims & Verbatim Quotes

The central comparison checked here is Tapping, training. The article gives “χ 2 ( 2 ) = 5.69 , p = 0.058”. The following 18 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- Alpha within sessions, group. F(1, 38) = 1.18, reported p =0.284, calculated p 0.2842. Compatible.
- Alpha within sessions, block. F(4, 35) = 2.54, reported p =0.057, calculated p 0.057078. Compatible.
- Group by block. F(4, 35) = 3.29, reported p =0.022, calculated p 0.02169. Compatible.
- Alpha across sessions, day. F(4, 35) = 2.54, reported p =0.057, calculated p 0.057078. Compatible.
- Group by day. F(4, 35) = 0.22, reported p =0.924, calculated p 0.92548. Compatible.
- Alpha across sessions, group. F(1, 38) = 1.21, reported p =0.278, calculated p 0.27825. Compatible.
- Encoding, group by time. F(1, 38) = 0.03, reported p =0.861, calculated p 0.86341. Compatible.
- Maintenance, group by time. F(1, 38) = 0.05, reported p =0.833, calculated p 0.82426. Compatible.
- Pre-stimulus, group by time. F(1, 38) = 0.49, reported p =0.486, calculated p 0.48819. Compatible.
- Sternberg, test. F(2, 37) = 39.38, reported p <0.001, calculated p 6.8533e-10. Compatible.
- Sternberg, group. F(1, 38) = 0.60, reported p =0.442, calculated p 0.44337. Compatible.
- Sternberg, group by test. F(2, 37) = 0.14, reported p =0.873, calculated p 0.86982. Compatible.
- Tapping, training. chi2(2) = 5.69, reported p =0.058, calculated p 0.058134. Compatible.
- Tapping, control. chi2(2) = 2.77, reported p =0.25, calculated p 0.25032. Compatible.
- Interference, training. chi2(2) = 16, reported p <0.001, calculated p 0.00033546. Compatible.
- No interference, training. chi2(2) = 3.11, reported p =0.211, calculated p 0.21119. Compatible.
- Interference, control. chi2(2) = 0.90, reported p =0.638, calculated p 0.63763. Compatible.
- No interference, control. chi2(2) = 3.10, reported p =0.212, calculated p 0.21225. Compatible.

## Deterministic Forensic Verification

For each F statistic I used the upper tail with the numerator and denominator degrees of freedom in their reported order. For chi-square tests I used the upper tail with the stated degrees of freedom. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

The interaction across blocks gives approximately 0.02169. That rounds to the reported 0.022. The block and day main effects happen to give the same F statistic. They are reported in separate passages and involve different time scales. For the color task with interference the training group statistic of 16 gives about 0.000335 under the rank test reference distribution.

## Counterfactual Mechanism & Sensitivity Analysis

At a cutoff of 0.05 the omnibus tapping comparison would not pass. The authors describe it as marginal. A two-sided probability from the reported z of 2.49 is around 0.0128. Multiplying by three gives about 0.0383, close to the reported adjusted 0.039 given rounding. This is a particular contrast. To claim a differential benefit one would want a comparison of changes between groups on this same task.

The arithmetic supports a change in recall error during interference in the training arm. The separate within-group tests cannot by themselves establish an advantage over the control arm.

## Falsification Checks & Alternative Explanations

For normally modeled measures I checked the omnibus tests as printed. For the two tasks that the authors found non-normal I used the large-sample chi-square reference for the Friedman tests. These are within-group comparisons over three visits. The article explicitly permits follow-up contrasts after marginal results and uses Bonferroni adjustment there. The printed probability for the group by test result in the Sternberg task is compatible when F is allowed to vary near 0.14. Applying a single exact value to that rounded statistic would give an artificially narrow comparison.

## Limitations & Scope of Verdict

The scope covers the selected tests in the results text. It excludes the spectrum plots and descriptive means. A difference for one arm alongside an inconclusive result for another is insufficient to quantify a treatment difference. I did not reproduce the feedback training, EEG processing, individual ranks or pairwise corrections from participant data. The arithmetic does not determine whether repeated testing contributed to gains.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.
