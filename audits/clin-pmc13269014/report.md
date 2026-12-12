# Audit Report: The impact of cognitive behavioral therapy for insomnia on cognitive performance and amyloid beta in older adults: A randomized controlled trial.

- Work ID: `clin-pmc13269014`
- Track: `clinical-trials`
- DOI: `10.1002/alz.71591`
- PMCID: `PMC13269014`
- Journal: Alzheimer's & dementia : the journal of the Alzheimer's Association

## Target Work & Canonical Source Anchors

- `pmc_pmc13269014` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13269014&retmode=xml` (SHA-256: `8433afda7527e4ee74429ef725d59b682ae30ecd2b154c4abd94f5921468bd93`)
- `ctgov_nct03954210` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03954210` (SHA-256: `0b2c327f5376f50d12879ffc4cb8785292bbe1cbdb87d321b98fb0ebbce6718d`). The registry record was not used for any check in this bundle.

The paper reports a two-arm randomized trial of cognitive behavioral therapy for insomnia (CBT-I) against an active control (AC). The Results text and Table 1 both give 100 randomized participants per arm. This bundle uses the JATS full text as the only source. Its checks rest on three printed items: the Table 1 baseline characteristics, the Table 6 between-group changes in the Insomnia Severity Index (ISI) and the Sleep Self-Efficacy Scale (SSE), and the statistical analysis section that names the tests used for those comparisons.

Each value in this report is labelled as printed, derived, or unavailable. Printed values are copied from the JATS tables or text. Derived values were computed in this audit from printed values, and each derived value names its inputs. No value in this bundle was read off a figure image. The paper's Source Data file was not in the cached source, so no participant-level recomputation was possible.

## Audited Claims & Verbatim Quotes

Claim 1 (Table 1, sex by arm). The printed row gives 81 (81%) female and 19 (19%) male in the active control arm, and 77 (77%) female and 23 (23%) male in the CBT-I arm, with N = 100 printed above each arm column. These values are the basis of chk-1.

Claim 2 (Table 6, ISI). The printed row gives 84 participants with a mean change of -5.571 ± 4.939 in the active control arm and 90 participants with -8.244 ± 4.708 in the CBT-I arm, with p = 0.0003 labelled as a T-test. This row is the basis of chk-2.

Claim 3 (Table 6, SSE). The printed row gives 84 participants with 3.94 ± 6.869 in the active control arm and 90 with 6.711 ± 6.446 in the CBT-I arm, with p = 0.0067 labelled as a T-test. This row is the basis of chk-3.

Claim 4 (methods). The statistical analysis section states that the survey outcomes (ISI, GAD-7, PHQ-9 and SSE) were compared between arms by a two-sample t-test and a Wilcoxon rank-sum test, and that significance was set at p < 0.05. The falsification fields for chk-2 and chk-3 cite this section.

Text-level claims. The Results text gives 79% female, 95% non-Hispanic/Latino, 87% White, and an overall age of 69.4 ± 5.5 years. Derived from Table 1: (81 + 77) / 200 = 79%, (94 + 96) / 200 = 95%, (87 + 87) / 200 = 87%, and the mean of the two printed arm means (69.1 and 69.6) is 69.35. These agree with the text. The text values were not used as check inputs.

## Deterministic Forensic Verification

All three checks were run with the repository's contingency and nhst kernels from `tools/forensics/stat_consistency.py`.

chk-1 (contingency, Table 1 sex by arm). Input table: rows active control and CBT-I, columns female and male, counts 81, 19, 77 and 23, with printed row totals of 100 each. The row totals and all four printed percentages matched. Verdict: REPRODUCED_CLEAN. The kernel also computed derived p-values for this table (uncorrected chi-square 0.487, Yates-corrected 0.602, Fisher exact 0.603). The paper prints no p-value for sex, so these were not compared with any printed value. This check confirms the per-arm denominators of 100 that the two Table 6 checks do not rely on; it is the weakest of the three checks.

chk-2 (nhst, Table 6 ISI). The t statistic is derived, not printed. From the printed group means, standard deviations and sample sizes (84 and 90), the pooled-variance two-sample t is 3.65478 on 172 degrees of freedom. The kernel recomputed a two-sided p of 0.000342, which rounds to the printed 0.0003 at four decimals. Verdict: REPRODUCED_CLEAN. Rounding bounds: the printed means and standard deviations are given to three decimals, so each may be off by 0.0005. Across that grid the pooled-variance p ranges from 0.000339 to 0.000344, inside the printed rounding band. The Welch-Satterthwaite variant (df 169.7) gives 0.000350 at the central values and ranges from 0.000348 to 0.000353, which straddles the 0.00035 rounding boundary. The paper does not state which variant was used.

chk-3 (nhst, Table 6 SSE). Again the t statistic is derived. The printed active control mean of 3.94 has two decimals, so it may be off by 0.005. The pooled-variance two-sample t is 2.74520 on 172 degrees of freedom. The kernel recomputed a two-sided p of 0.00669, consistent with the printed 0.0067. Verdict: REPRODUCED_CLEAN. Across the rounding grid, the pooled-variance p ranges from 0.00658 to 0.00680 and overlaps the printed rounding band. The Welch-Satterthwaite variant (df 169.0) gives a central value of 0.00682 and a range of 0.00671 to 0.00693, so it reproduces the printed value only at the lower edge of the band.

Printed, derived, and unavailable values. Printed: all counts, percentages, means, standard deviations, p-values and sample sizes in Tables 1 and 6. Derived: the chi-square and Fisher p-values for chk-1, the pooled and Welch t statistics for chk-2 and chk-3, and the rounding ranges. Unavailable: the Source Data file and any participant-level values. No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the printed Table 6 summary statistics through the two-sample t-test to the recomputed p-values. The main sensitivity is the choice of test variant. Under a pooled-variance t-test both printed p-values reproduce across the full rounding grid of their inputs. Under a Welch test the ISI p sits on the 0.00035 rounding boundary and the SSE p reproduces only at the lower edge of its band. Neither variant changes a significance decision: both comparisons stay below 0.01 under every input in the rounding grid.

For chk-1 the sensitivity is nil: the counts are integers and each percentage is an exact quotient over the printed denominator of 100.

## Falsification Checks & Alternative Explanations

Each check tested a printed value against an independent recomputation, and none produced a defect. The derived t statistics for chk-2 and chk-3 assume a pooled-variance test, which the paper does not name; the rounding ranges above show the result for both variants.

One Table 1 cell was reviewed and not counted. The ethnicity row prints 94 (94%) non-Hispanic/Latino and 6 (4.7%) Unknown for the active control arm, with N = 100. Derived: 6/100 is 6.0%; one-decimal rounding to 4.7% would need a denominator of 127, 128 or 129, none of which appears in the paper. The other three ethnicity percentages reproduce from N = 100, the two counts in the column sum to 100, and the Results text value of 95% non-Hispanic/Latino matches (94 + 96) / 200. These agree with the printed count and denominator and point to the 4.7% as a transcription slip, so the cell was not treated as a finding.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for three checks: one Table 1 contingency check (sex by arm) and two Table 6 two-sample t-test p-values (ISI and SSE). The two Table 6 checks carry most of the weight. Tables 2 to 5 were not recomputed in full. Figure content was not used. The registry record and the Source Data file were not used, so no registry comparison and no participant-level recomputation were performed.

The t statistics for chk-2 and chk-3 were derived from printed summary statistics, and the paper does not say whether a pooled or Welch test was used. The pooled-variance version reproduces both printed p-values at four-decimal rounding; the Welch version reproduces the ISI value only at the boundary and the SSE value only at the lower edge of the band.

Discrepancies seen but not counted in the verdict:

- Table 1 ethnicity: 6 (4.7%) Unknown in the active control arm against a printed N of 100 (derived 6.0%), discussed above.
- The Results text gives p = 0.76 for the unadjusted between-group difference in change in amyloid burden (-1.25; 95% CI -7.47 to 4.98). Table 5 gives 0.6866 for the two-sample t-test on the same comparison. Derived from the printed CI, the two-sided p under a t distribution with 5 to infinite degrees of freedom lies between 0.628 and 0.695. The text value of 0.76 is outside that range and the table value of 0.6866 is inside it. The printed linear-model p of 0.7563 is close to the text value, so the text may be quoting the linear model.
- The Results text gives 4 CBT-I participants lost at the 6-week visit. Table 2 gives N = 95 at 6 weeks for the delayed memory index, which is 5 fewer than 100.
- The Results text gives the CBT-I ISI standard deviation as 4.4. Table 6 gives 4.708, which rounds to 4.7.
- The three printed Table 5 p-values (paired active control 0.5049, paired CBT-I 0.9496, linear model 0.7563) each fall inside the range implied by their printed CIs across 5 to infinite degrees of freedom.

The verdict covers only the arithmetic consistency of the checked printed values. It does not assess the trial design, the cognitive or amyloid outcomes, or the conclusions.
