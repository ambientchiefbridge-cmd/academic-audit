# Audit Report: Cortex-specific inversion of visual responses during sleep.

- Work ID: `psyc-pmc13402605`
- Track: `psych-behavior`
- DOI: `10.1038/s41467-026-73997-y`
- PMCID: `PMC13402605`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc13402605` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13402605&retmode=xml` (SHA-256: `0358ee4a7b2d57a0072b7baee45af68db91a7b5c13b0b836b954f5f9828efc8d`)

The paper reports a simultaneous EEG and fMRI study of 15 healthy adults (Methods). Each participant completed a long eyes-closed scan during which a 14 Hz flickering stimulus at high or low luminance was presented in 16 s blocks while participants fell in and out of NREM sleep. Each run is described as containing 128 stimulation trials (64 high-intensity, 64 low-intensity) interleaved with 128 baseline events, lasting 4096 s. The audit scope is limited to the printed numerical content of the JATS full text: the two F-tests on arousal counts, the trial and event counts in the Results and figure legends, and the K-complex and arousal counts in the Methods and Results. The source is the cached JATS XML, not the publisher PDF.

## Audited Claims & Verbatim Quotes

The Results state that high-intensity stimulation during sleep does not increase EEG or behavioral arousals relative to baseline. The verbatim statement is "occurred more frequently during visual stimulation, as compared to baseline (EEG arousals: F(2,39) = 0.281, p = 0.757; behavioral arousals: F(2,36) = 0.679, p = 0.513)". Both statistics are used as the two substantive checks.

The trial counts per arousal state appear in the Figure 2 legend: "high-intensity trials: n = 308; low-intensity trials: n = 286" for wakefulness, "high-intensity trials: n = 167; low-intensity trials: n = 204" for N1, and "high-intensity trials: n = 145; low-intensity trials: n = 137" for N2. The Methods state "In total, 363 trials were excluded." The Methods state "Each run contained 128 trials (64 high-intensity, 64 low-intensity) interspersed with 128 baseline events, lasting a total of 4096 s". Event counts are given as "267 EEG-defined arousals" (baseline 140, low 55, high 72), "242 behavioral arousals" (baseline 116, low 56, high 70), and "161 K-complexes" (baseline 78, low 51, high 32). The Results state "the vast majority of trials (95.8%) did not contain a K-complex" and report rates of "1.15/min" for high-intensity, "1.52/min" for low-intensity, and "1.27/min" for baseline periods. The K-complex comparison is reported as "F(2) = 1.528, p = 0.231", which prints one degree of freedom only.

## Deterministic Forensic Verification

Two checks use the `nhst` kernel. Each recomputes the F-distribution survival function for the printed statistic and degrees of freedom and compares the result with the printed p-value at three decimals.

Check chk-1 (F(2,39) = 0.281, printed p = 0.757). The recomputed p is 0.756544, which rounds to the printed 0.757. The verdict is REPRODUCED_CLEAN. The decision is unchanged, because neither value approaches the alpha of 0.05 and the critical value for F(2,39) at alpha 0.05 is 3.238 (derived).

Check chk-2 (F(2,36) = 0.679, printed p = 0.513). The recomputed p is 0.513499, which rounds to the printed 0.513. The verdict is REPRODUCED_CLEAN. The critical value for F(2,36) at alpha 0.05 is 3.259 (derived), so the decision is unchanged.

Arithmetic checks outside the kernel were run on the printed counts. Values quoted verbatim from the paper text are printed. Values computed for this report are marked as derived. No value in this report was read off a figure image.

- Per-state totals (derived): wakefulness 308 + 286 = 594; N1 167 + 204 = 371; N2 145 + 137 = 282. High-intensity analysed trials 620; low-intensity 627; total 1247.
- Event sums (derived, all match printed totals): 140 + 55 + 72 = 267; 116 + 56 + 70 = 242; 78 + 51 + 32 = 161.
- Scan length (derived): (128 + 128) x 16 s = 4096 s = 68.27 min, consistent with the printed "lasting 68 min" and "~1 h and 9 min".
- Stimulation trials implied by design (derived): 15 runs x 128 = 1920. The printed exclusion (363) and analysed total (1247) sum to 1610, leaving 310 trials that the text does not account for. The paper does not state whether all 15 participants completed a full run, so this gap may reflect unreported framewise-displacement exclusions or incomplete runs. It is not counted as a defect.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed F statistics are themselves rounded to three decimals, so each value carries a rounding interval. For chk-1, F in [0.2805, 0.2815) maps to p in [0.756171, 0.756917] (derived). The printed p of 0.757 requires p of at least 0.7565, which holds for F up to 0.281059 (derived). So the reproduction holds across most of the rounding interval for F. Changing df2 from 39 to 38 or 40 gives 0.756584 or 0.756506, both still rounding to 0.757 (derived).

For chk-2, F in [0.6785, 0.6795) maps to p in [0.513252, 0.513747] (derived). The printed 0.513 requires F of at least 0.678999 (derived). At F = 0.6785 the p rounds to 0.514, so the printed value reproduces only at the upper edge of its rounding interval. Changing df2 to 35 gives 0.513678 (0.514), while df2 of 37 gives 0.513330 (0.513), so the three-decimal reproduction depends on df2 being 36 or 37 (derived). The decision at alpha 0.05 is not sensitive to any of these choices.

The K-complex share of 95.8% reproduces only under an assumed denominator. If 1247 analysed trials are the denominator, the share is 1 - 52/1247 = 95.83%, while 51 trials gives 95.91% and 53 gives 95.75% (derived). The paper does not print the denominator, so this is a conditional reconciliation and not a verification. The printed rates (1.15, 1.52 and 1.27 per minute) imply exposure durations of 27.8, 33.6 and 61.4 minutes for 32, 51 and 78 events (derived). Analysed stimulation time is 620 x 16 s = 165.3 min for high-intensity and 627 x 16 s = 167.2 min for low-intensity (derived), which would give rates near 0.19 and 0.31 per minute. The rate denominator is not stated, so the rates are not counted.

## Falsification Checks & Alternative Explanations

The `nhst` check requires a methods quote. For both checks the quote is "Any trials where an EEG- or behaviorally-defined arousal occurred, or sleep scoring changed from wake-to-NREM sleep or NREM sleep-to-wake during the trial, were discarded", which defines the trial population for the arousal comparisons. The Methods do not name the test family for the F-statistics in the Results sentence. The degrees of freedom (39 and 36) are not explained by a stated participant count of 15 or a stated unit of analysis. This is an unresolved description gap. The check verifies only the arithmetic relation between the printed F, its degrees of freedom and its p-value. It does not verify that an F-test with these degrees of freedom was the correct analysis.

The paper's central claim concerns negative BOLD responses during N1 and N2. Those p-values come from sliding-window linear mixed-effects models with false discovery rate correction, which are reported as significance thresholds (p < 0.05) and not as printed statistics. They cannot be recomputed from the text and were not checked.

The K-complex F-test is printed as F(2) = 1.528, p = 0.231, with no second degree of freedom. The nhst check therefore cannot be run on that statement. The result is listed as not checked.

Alternative explanations for the arithmetic gaps include unreported framewise-displacement exclusions, which the Methods describe for the BOLD analysis but do not quantify, and incomplete runs for some participants. Neither explanation was tested, because the paper gives no counts for them.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict rests on two substantive checks, both on the F-statistic to p-value relation. These checks confirm that the printed p-values match their printed F statistics and degrees of freedom at three decimals. They do not confirm the experimental design, the analysis model, or the BOLD results. The fMRI effect sizes are not printed as numbers, and the figure panels were not used for any value in this report. The supplementary materials (four files detected) were not examined. The 310-trial gap and the K-complex rate denominators are reported as unresolved, and the audit does not treat them as defects. A human reader could resolve them by reading the full Methods and supplementary tables. Nothing in this report asserts intent or character. The verdict describes only the printed numbers listed above.
