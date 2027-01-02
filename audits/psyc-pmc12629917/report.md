# Audit Report: Beta-band frequency shifts signal decisions in human prefrontal cortex.

- Work ID: `psyc-pmc12629917`
- Track: `psych-behavior`
- DOI: `10.1016/j.isci.2025.113806`
- PMCID: `PMC12629917`
- Journal: iScience

## Target Work & Canonical Source Anchors

- `pmc_pmc12629917` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12629917&retmode=xml` (SHA-256: `7e7756079e003096ed381855b1789124630b57fa4e28750fc5c23fdb84ae2cbf`)

The article reports three experiments on decision-related beta-band (13-35 Hz) activity in prefrontal cortex: an EEG temporal categorisation task (27 recruited, 3 excluded, n = 24), an MEG delayed match-to-sample task (n = 28), and an MEG cross-modal frequency discrimination task (32 recruited, 2 excluded, n = 30). The stated total is n = 82. Sample sizes and trial counts reproduce from the Methods (27 - 3 = 24, 32 - 2 = 30, 24 + 28 + 30 = 82, 3 x 112 = 336, 8 x 32 = 256, 8 x 40 = 320).

The only printed table is a key resources table that lists the OSF deposit for data and code. It contains no counts or statistics. The statistics are printed in the running text and figure legends. The supplementary data and code at OSF were not downloaded, so all analyses are limited to the article's own printed values.

## Audited Claims & Verbatim Quotes

The claims checked against the text are the three burst-frequency t-tests, the range of the share of participants whose frequency shift had the same direction, and the participant counts that underlie that range.

- Experiment 1: "t[23] = 3.7, p = 0.001" (burst frequency difference, left dlPFC).
- Experiment 2: "t[ 27 ] = 1.7, p = 0.10" (burst frequency difference, mismatch vs match).
- Experiment 3: "t[29] = 1.8, p = 0.08" (burst frequency difference, slower vs faster).
- Discussion: "the direction of the shift was the same in more than two-thirds of participants (70%–78%)".
- Counts: "17 participants showing a positive difference and 7 participants showing a negative difference" (Experiment 1), "22 participants showing a positive difference and 6 participants showing a negative difference" (Experiment 2), with n = 24 and n = 28 printed in the Introduction.
- Methods: "contrasting the frequencies representing the two decisions with a two-tailed, paired t-test" (the basis for the two-tailed tests).

## Deterministic Forensic Verification

Every printed statistic in the text was inspected. Five checks were sealed: three t-tests that reproduce and two text percentages that fail. The recomputations use the degrees of freedom printed with each t value, and the tests are two-tailed as the Methods state.

Each printed p-value was recomputed from its t statistic and degrees of freedom. The Experiment 1 t(23) = 3.7 gives p = 0.00118 (printed 0.001). The Experiment 2 t(27) = 1.7 gives p = 0.1006 (printed 0.10). The Experiment 3 t(29) = 1.8 gives p = 0.0823 (printed 0.08). All three fall within the half unit of their printed precision.

The two percentages in the range 70%-78% are derived from printed counts. 17 of 24 is 70.83%, printed as 70%. 22 of 28 is 78.57%, printed as 78%. Under the kernel's rounding rules (half-up or half-even), both printed values miss by more than the half unit. The two checks are sealed as tier 3 findings and do not affect the headline.

Six one-sample t values comparing the burst rate with zero were also recomputed from the printed means, standard deviations and sample sizes, using the rounding bounds of each printed value. Three reproduce within those bounds: Experiment 1 long (t = 37.0, printed 36.7), Experiment 1 short (t = 49.0, printed 48.9) and Experiment 3 faster (t = 45.2, printed 44.6). Three do not: Experiment 2 mismatch (t = 42.5, printed 41.2), Experiment 2 match (t = 40.7, printed 41.9) and Experiment 3 slower (t = 41.4, printed 42.3). These three are listed as unsealed. No kernel mode derives a one-sample t from a printed mean and standard deviation, and the paper does not state whether the standard deviation is across participants.

Not recomputed: the cluster-permutation p-values (pcluster), the decoding area under the curve, the cluster extents, and the accuracy percentages (72.2%, 80.2%, 73.7%). The permutation and decoding results depend on settings that the paper does not print, and the accuracies are between-participant means without per-participant trial counts. The printed p-values written as p < e-12 lack the leading digit in the source text and were not bound to any number.

Counted by the script after the final seal: 5 checks sealed (3 REPRODUCED-type t-tests that pass, 2 contingency checks that fail), of which 2 are discrepancy checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Percentage 1 (Experiment 1). With the printed denominator n = 24, the exact value is 17/24 = 70.83%. Rounding to 0 decimals gives 71, so the printed 70 differs by 0.83 points, more than the 0.5 half unit. Checking every integer count on n = 24: 16/24 = 66.67% and 17/24 = 70.83%. No integer count gives a value that rounds to 70. The printed value is reproduced only by truncating 70.83 to 70. Rounding bounds were computed from the exact ratio, not asserted.

Percentage 2 (Experiment 2). With n = 28, 22/28 = 78.57%, which rounds to 79, not 78. Checking every integer count on n = 28: 21/28 = 75.00% and 22/28 = 78.57%. No integer count rounds to 78. Truncation of 78.57 to 78 reproduces the printed value.

Sensitivity to the denominator. A denominator of 23 gives 16/23 = 69.57%, which rounds to 70. A denominator of 27 gives 21/27 = 77.78%, which rounds to 78. Both alternatives would describe a different set of participants from the one the paper prints (24 and 28), and the printed direction counts sum exactly to those sample sizes (17 + 7 and 22 + 6). The alternatives were tested and are not treated as genuine non-findings.

Values and their sources. The counts 17, 7, 22, 6 and the sample sizes 24 and 28 are printed in the text. The percentages 70 and 78 are printed as the ends of a range in the Discussion. The exact values 70.83 and 78.57 are derived. No value was read from a figure image.

Sensitivity of the burst-rate t values. For the three unsealed rows, the printed mean and standard deviation give the following t values with rounding bounds from the printed precision: Experiment 2 mismatch 42.5 (41.7 to 43.4), Experiment 2 match 40.7 (39.9 to 41.5), Experiment 3 slower 41.4 (40.7 to 42.2). Each printed value lies outside its bounds. If the standard deviation were computed on a different basis, such as trial-level values, the discrepancy could change. The SD basis is not stated, so no sealed claim is made.

Effect on the conclusions. The two percentage findings concern a descriptive range in the Discussion. They do not enter any tested statistic, and the three t-tests that carry the decision-frequency claims reproduce.

## Falsification Checks & Alternative Explanations

Rounding convention. The paper does not state a rounding convention. A truncation reading fits both printed percentages, and a reader could argue the author truncated on purpose. The text does not say so, so the reading is not a documented explanation; the values are reported as printed and as recomputed.

Denominator. The only denominators that reproduce the printed 70% and 78% are 23 and 27. Both conflict with the printed sample sizes and with the printed direction counts, which sum to 24 and 28.

Test tailedness. The Methods state two-tailed paired tests for the frequency comparisons. The burst-rate comparisons with zero are described as one-tailed. The reproduced p-values use the tailedness the Methods state.

Figure legend labels. The Figure 4 legend for panel D reads "22/30 participants showed an increase in frequency on F1>F2 vs. F1>F2 trials". Both labels are identical, while the text describes slower vs faster decisions. This is a labelling error, not a numerical discrepancy, and it is not sealed.

Supplementary data. The OSF deposit was not downloaded, so no conclusion is drawn about per-trial or per-participant values beyond the printed counts.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on the basis of two tier 3 rounding findings in text percentages. Both findings are marked as not affecting the headline. The audit covers the article text and figure legends only. The OSF data and code were not downloaded, so the cluster-permutation results, decoding accuracies and burst analyses were not recomputed from trial-level data. The three burst-rate t values that do not reproduce from their printed means and standard deviations are unsealed, and they should be read as open questions, not as findings. The three printed t-tests that reproduce are checked against their printed degrees of freedom only; the underlying trial-level data were not available to confirm the statistics themselves.
