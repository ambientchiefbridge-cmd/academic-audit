# Audit Report: Tai chi or cognitive behavioural therapy for treating insomnia in middle aged and older adults: randomised non-inferiority trial.

- Work ID: `clin-pmc12651913`
- Track: `clinical-trials`
- DOI: `10.1136/bmj-2025-084320`
- PMCID: `PMC12651913`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc12651913` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12651913&retmode=xml` (SHA-256: `f5fb866bf53ebceadc835310daafb64431eabf21a7d40b432cc68859e92a198e`)
- `ctgov_nct04384822` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04384822` (SHA-256: `cf30748cfc43eeeb4c9a9e009770773260bf3f4bbbc207b36b39298d3defaf24`)

The target is a randomised non-inferiority trial comparing tai chi with cognitive behavioural therapy for insomnia (CBT-I) in middle-aged and older adults. The abstract reports 200 randomised participants, 100 per arm. The primary outcome is the Insomnia Severity Index. The trial is registered as NCT04384822. All numbers in this report come from the JATS full text in the cache. The precheck reported three tables, three figures, and `nhst_scanned=0`, meaning the screen found no printed test statistic it could recompute. Table 1 (baseline characteristics), Table 2 (primary and secondary outcomes) and Table 3 (further secondary outcomes) were read in full. The figures were not used for any value.

## Audited Claims & Verbatim Quotes

The abstract states: "200 participants were randomised (1:1) to receive tai chi (n=100) or CBT-I (n=100)." This sentence is the methods quote for the six Table 1 checks. The Table 1 header reads "Tai chi (n=100) CBT-I (n=100)", and the education, marital status and monthly income blocks of Table 1 print counts and percentages for each arm. Table 1 education reads "Below tertiary education 73 (73) 70 (70) Tertiary education or above 27 (27) 30 (30)". Marital status reads "Single 15 (15) 21 (21) Married 66 (66) 64 (64) Divorced 13 (13) 8 (8) Widowed 6 (6) 7 (7)". Monthly income reads "Retired 79 (79) 82 (82) Undisclosed 1 (1) 1 (1)", with the lower income bands listed above it. Table 2 reports the primary outcome as Insomnia Severity Index, with a group-by-time interaction p-value of 0.74 and Cohen's d values in the effect-size columns. Table 3 reports hypnotic drug use with the footnote "Tai chi (n=30)" and "CBT-I (n=26)".

## Deterministic Forensic Verification

Eight `contingency` checks were run and all eight are sealed. Every one returned REPRODUCED_CLEAN.

Six test Table 1 blocks. Each checks that the printed category counts sum to the printed arm size of 100 and that every printed percentage equals its count over 100: C01 (education, tai chi: 73 + 27), C02 (education, CBT-I: 70 + 30), C03 (marital status, tai chi: 15 + 66 + 13 + 6), C04 (marital status, CBT-I: 21 + 64 + 8 + 7), C05 (monthly income, tai chi: 12 + 5 + 3 + 79 + 1) and C06 (monthly income, CBT-I: 10 + 5 + 2 + 82 + 1). With 100 people per arm a percentage always equals its count, so the percentage part of these six checks is a weak test; the sums carry the information.

Two test the per protocol sample behind the primary analysis. The Results print "166 (83%; 82 in the tai chi group and 84 in the CBT-I group)" at month 3 and "167 (83.5%; 85 in the tai chi group and 82 in the CBT-I group)" at month 15. C07 confirms 82 + 84 = 166 and 166/200 = 83.0%. C08 confirms 85 + 82 = 167 and 167/200 = 83.5%.

These completer counts also account for the printed remission and response rates, by hand calculation. Remission at month 3 is 70/84 = 83.3% (CBT-I) and 46/82 = 56.1% (tai chi); at month 15 it is 52/82 = 63.4% and 65/85 = 76.5%. Response at month 3 is 65/84 = 77.4% and 36/82 = 43.9%; at month 15 it is 60/82 = 73.2% and 53/85 = 62.4%. Unadjusted logistic (Wald) p values from the month 15 counts are 0.067 and 0.137, equal to the printed values. The numerators are derived from the percentages and are not printed, so these comparisons cannot be bound and are not sealed.

Table 2 and Table 3 Cohen's d values have no kernel mode, so they were recomputed by hand. The formula is the change from baseline divided by the pooled SD, that is the square root of the mean of the baseline and follow-up variances. Means and SDs are printed; the d values are derived. I recomputed 48 arm-level rows, giving 96 d values at month 3 and month 15, including the two hypnotic-drug rows. For rounding bounds, I varied each printed mean and SD by plus or minus 0.005, the half unit of two-decimal printing, and recorded the range of resulting d values. In 95 of the 96 values the printed value lies inside that range. The exception is Table 3, total energy intake, tai chi arm, month 15. The printed value is -0.22; the computed value is -0.2253, and the input-rounding range is essentially a point because the printed energy values are large. The computed value rounds to -0.23 at two decimals. The paper does not state how Cohen's d was calculated and no kernel mode tests it, so this is not a deterministic comparison and it is not sealed. It is reported in the falsification section below.

Rows that sit near the rounding boundary, where the absolute difference between the computed and printed d exceeds 0.004: ISI control arm month 15 (-2.2054 against -2.21); PSQI control arm month 3 (-2.7455 against -2.74, which lies inside the input-rounding range); sleep diary wake after sleep onset, tai chi month 3 (-0.2743 against -0.27); sleep diary wake after sleep onset, control month 3 (-0.7347 against -0.73); sleep diary wake-up time, tai chi month 3 (+0.0548 against +0.05); sleep diary total sleep time, control month 3 (+0.5457 against +0.55); sleep diary time in bed, control month 15 (-0.3644 against -0.36); actigraph sleep onset latency, control months 3 and 15 (-0.4154 against -0.42; -0.3549 against -0.35); actigraph awakenings, control month 15 (-0.0057 against -0.01); actigraph wake-up time, control month 15 (-0.3346 against -0.33); actigraph total sleep time, tai chi month 15 (-0.1253 against -0.13); actigraph sleep efficiency, control month 3 (+0.4543 against +0.45); MCS, control month 15 (+0.8653 against +0.87); IPAQ-SF activity, tai chi month 3 (+0.6852 against +0.69); IPAQ-SF sedentary behaviour, tai chi month 3 (-0.3857 against -0.39); SPPB, control months 3 and 15 (+0.4049 against +0.40; +0.3342 against +0.33); total energy intake, tai chi month 3 (-0.1850 against -0.18, on the boundary). All of these are consistent with the printed values once input rounding is allowed for.

The Table 1 continuous rows and the Table 2 baseline means and SDs were not sealed. With n = 100 and two-decimal printing, GRIM cannot fail, so it is not informative here. The baseline means and SDs in Table 1 match the baseline columns of Tables 2 and 3 with one exception: the CBT-I actigraph sleep efficiency SD is 7.53 in Table 1 and 7.54 in Table 2 (mean 81.46 in both). The gap of 0.01 equals, and does not exceed, the kernel's tolerance for two values printed to two decimals, so it does not fail a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each Table 1 block, a change of one participant in any single count would make the block total 101 or 99, and the sum check would fail. No such change is needed to reproduce the printed values, and the sums reproduce exactly, so the counterfactual is a null result. The percentages would shift by one point under the same change, which is also not observed.

For the energy discrepancy, the printed value -0.22 requires a magnitude below 0.225. The computed magnitude is 0.22533, which exceeds that boundary by 0.00033. Three alternative formulas were tested by hand. A baseline-only SD gives -0.2078 (rounds to -0.21). A month-15-only SD gives -0.2482 (rounds to -0.25). Hedges' small-sample correction gives -0.2245 (rounds to -0.22), but the same correction gives -1.4926 for the ISI tai chi month-3 value, which rounds to -1.49 against the printed -1.50. The correction therefore does not reproduce the table as a whole. Under the pooled-SD formula that reproduces 95 of 96 values, the printed -0.22 is not reproduced.

## Falsification Checks & Alternative Explanations

The abstract says the per-protocol principle was adopted. Table 1 describes everyone randomised, while the per protocol analysis uses the 166 and 167 completers. The printed headers show n = 100 in each arm, and each block sums to exactly 100, so the printed denominator is consistent with the category counts.

The income block lists "Retired" as a row beside the income bands. The sums are checked as a partition because the printed counts add to exactly 100 in both arms. If the block were a multi-select list, the sums would not be a partition, but the printed counts would still be a valid exact decomposition of the printed total. The check was run on that basis and reproduces.

Cohen's d alternatives: the pooled SD reproduces 95 of 96 values. The baseline SD does not reproduce the ISI tai chi month-3 value (it gives -1.84 against -1.50). The Hedges correction is not uniform. Group, time and interaction p-values in Table 2 were not tested, because the test statistics and standard errors are not printed.

The sleep efficiency mean (for example, 72.00 with SD 16.05 in the tai chi sleep diary) is a mean of per-participant ratios. It cannot be recomputed from the printed total sleep time and time in bed, because the mean of ratios is not the ratio of means. No check was run on it.

The current registry record for NCT04384822 lists the Insomnia Severity Index at 3 and 15 months as primary and an enrollment of 200, which agree with the paper by reading. `registry_diff` was not run and earlier registry versions were not read. The precheck recorded a post-completion registry update 32 days after the primary completion date. That is a timing fact in the registry record and is listed here without a verdict on it.

The hypnotic-drug rows use arm sizes of 30 and 26. The d values reproduce under an unweighted pooled SD, which implies equal n at baseline and at each follow-up. The printed values do not show the follow-up n, so this assumption is stated rather than tested.

## Limitations & Scope of Verdict

REPRODUCED_CLEAN here means that six Table 1 category reconciliations and two completer-count reconciliations hold exactly and that no kernel check failed. It does not assess the trial's conclusions, its non-inferiority margin, its statistical models, or its per-protocol analysis. The Table 2 group and interaction p-values, the Table 3 hypnotic-drug analysis beyond the d values, and the abstract's other numbers were not sealed. The supplement was not examined. The registry comparison was by reading only.

The printed values used are the Table 1 counts and percentages, the Table 1 and Table 2 means and SDs, and the arm sizes in the headers and footnotes. The Cohen's d values and the input-rounding ranges are derived by hand from those printed values. The eight sums are derived from printed counts. No value was read off a figure image.

Three items are reported unsealed. The first is the Table 3 total energy intake Cohen's d, tai chi month 15, with printed -0.22 and computed -0.2253. The second is the set of Cohen's d values that reproduce only within input rounding. The third is the 7.53 against 7.54 baseline SD. None changes the eight sealed results.
