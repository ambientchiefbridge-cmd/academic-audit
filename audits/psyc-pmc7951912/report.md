# Audit Report: Providing open-label placebos remotely-A randomized controlled trial in allergic rhinitis.

- Work ID: `psyc-pmc7951912`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0248367`
- PMCID: `PMC7951912`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML for PMC7951912, `pmc_pmc7951912` (`jats_xml`), retrieved from the NCBI eUtils efetch endpoint (SHA-256 `95824e143394d4864d83df3b9c6916b72da99f2c15912d69d3acdac554b2ae29`). The paper is a 2 by 2 randomized trial published in PLoS ONE in 2021. Its design crosses treatment (open-label placebo plus treatment as usual versus treatment as usual alone) with clinical encounter (augmented versus limited), delivered over video in 2020. The analysed sample is N = 54 adults with allergic rhinitis, split into four arms of 13 or 14 people. A pilot study of 63 people, a manipulation check, a primary outcome of symptom change over two weeks, and a secondary outcome of impairment are also reported.

Crossref lists a published correction dated 2021-06-02 (PLoS ONE, DOI 10.1371/journal.pone.0252850). That notice is recorded in `prior_scrutiny`. The content of the correction was not reviewed in this audit, and nothing in this report depends on it.

The paper states that the supplementary files S1 Checklist, S1 Table and S1 File were available with the publication. Those files were not part of the cached canonical source and were not examined. The paper also states that all relevant data are within the manuscript and its supporting information. No individual-level data were available to this audit.

## Audited Claims & Verbatim Quotes

The audit tested the printed statistics that carry the main claims. The first is the manipulation check: "participants from the augmented clinical encounter condition rated the provider’s warmth as significantly higher than participants from the limited encounter group, t (52) = -2.276; p = .027; d = .619". The second is the ANCOVA interaction that the discussion treats as the unexpected finding: "The ANCOVA indicated a significant Treatment by Encounter interaction, F (1, 49) = 5.454; p = .024; ɳ p 2 = .100". The third is the medication-by-treatment analysis: "showing a significant medication by treatment interaction ( F (2, 48) = 3.385; p = .042; ɳ 2 p = .124)".

The baseline comparisons were also checked. The text states "the OLP group was significantly younger than the control group, F (1, 50) = 6.781; p = .012; ɳ 2 p = .119", and the sample description states "In the entire sample, the mean age was 31.3 years and 68.5% of the participants were female." Table 2 prints the four group means and female percentages, and its age row includes "F (3, 50) = 3.014; p = .039; η 2 = .153".

The main outcome result is that "OLP had no incremental effect over TAU", with the treatment main effect reported as F (1, 50) = 0.089; p = .767. The treatment main effect, F (1, 50) = 0.089; p = .767, is sealed as check 8 below.

## Deterministic Forensic Verification

Rows run: 8 kernel checks. Rows sealed: 8. Rows released: 0. Substantive checks counted: 8.

Check 1 (`nhst`, manipulation-check t): t(52) = 2.276, printed p = .027, two-tailed. Recomputed p = 0.026993; across the rounding of t the interval is 0.026961 to 0.027026. Verdict REPRODUCED_CLEAN.

Check 2 (`nhst`, baseline age F): F(1, 50) = 6.781, printed p = .012. Recomputed p = 0.012099; rounding interval 0.012096 to 0.012102. Verdict REPRODUCED_CLEAN.

Check 3 (`nhst`, ANCOVA interaction F): F(1, 49) = 5.454, printed p = .024. Recomputed p = 0.023662; rounding interval 0.023656 to 0.023668. The printed partial eta-squared of .100 equals 5.454 / (5.454 + 49) = 0.1002, computed by hand. Verdict REPRODUCED_CLEAN.

Check 4 (`nhst`, medication-by-treatment F): F(2, 48) = 3.385, printed p = .042. Recomputed p = 0.042147; rounding interval 0.042128 to 0.042165. The printed partial eta-squared of .124 equals 6.770 / 54.770 = 0.1236, computed by hand. Verdict REPRODUCED_CLEAN.

Check 5 (`nhst`, age across four groups F): F(3, 50) = 3.014, printed p = .039. Recomputed p = 0.038558; rounding interval 0.038536 to 0.038581. The printed eta-squared of .153 equals 9.042 / 59.042 = 0.1531, computed by hand. Verdict REPRODUCED_CLEAN.

Check 8 (`nhst`, treatment main effect on symptom change): F(1, 50) = 0.089, printed p = .767. Recomputed p = 0.766689; across the 3-decimal rounding of F the interval is 0.766054 to 0.767325. Verdict REPRODUCED_CLEAN.

Check 6 (`table_ratio_and_subgroup`, subgroup weighted mean, age, raw means): the four printed group means (26.8, 27.1, 32.2, 39.8) with n = 14, 14, 13, 13 give an n-weighted mean of 31.307 across N = 54. Each printed mean carries a rounding half-unit of 0.05, so the weighted range is 31.257 to 31.357, which contains the printed overall 31.3. Verdict REPRODUCED_CLEAN. The total SD was not printed, so the pooled-SD identity was not run.

Check 7 (`table_ratio_and_subgroup`, subgroup weighted mean, female share, raw percentages): the four printed group percentages (64.3, 64.3, 69.2, 76.9) with n = 14, 14, 13, 13 give a weighted mean of 68.513. The rounding range is 68.463 to 68.563, which contains the printed 68.5. The percentages reproduce from integer counts of 9, 9, 9 and 10 respectively, which sum to 37 of 54. Verdict REPRODUCED_CLEAN.

Sibling variables in Table 2. The same weighted-mean check was applied to every row of Table 2 that has a printed overall value, which is age and female share. Baseline allergic symptoms and baseline impairment have group means but no printed overall mean, so they could not be run. The education, employment and medication rows are percentages with no printed overall row, so they also could not be run as weighted means. Within those rows, the printed percentages sum to 100 in every column except those listed as discrepancies below.

Precheck. The precheck nhst scan covered 36 candidate statistics and flagged none. Its clean sample also included the competence comparison t(52) = 0.329, p = .743. I recomputed that p by hand as 0.743477, which rounds to the printed .743. It is consistent but was not sealed as a separate check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows which statistics feed which claim. Each printed value is labelled as printed, derived, or read from a figure. In this audit every number above was printed in the text or a table, or derived by hand from printed numbers: the p-value recomputations, the partial eta-squared values, the n-weighted means, the rounding ranges, and the integer counts behind the female percentages. No value was read off a figure image.

The sensitivity question for the manipulation check is whether the printed t of 2.276 is consistent with the printed means and standard deviations in Table 3. The pooled-SD t from those summary values is 2.351. Rounding each mean by half a unit and each SD by half a unit gives a t range of 2.255 to 2.448. The printed 2.276 lies inside that range, in its lower part. The printed d of .619 equals 2.276 times the square root of 2/27, so the printed d follows the printed t and not the pooled SD of the table, which gives 0.640.

Near the threshold: the manipulation-check t of 2.276 sits near the lower end of its rounding range (2.255). The medication-by-treatment p of .042 and the age-across-groups p of .039 are the printed values nearest the .05 decision threshold. Their rounding intervals (0.042128 to 0.042165, and 0.038536 to 0.038581) stay below .05, so their significance decisions are not in question. The pilot F of 7.188 for perceived competence gives p = 0.009501, which rounds to .010 only at the edge of the printed rounding. That pilot statistic was not a sealed check.

Discrepancies not counted (report only):

1. Table 2, the TAU-limited education column prints 15.4, 61.5 and 33.1, which sum to 110.0 with n = 13. Replacing 33.1 with 23.1 gives 100.0, and 3 of 13 equals 23.1. This is a single-cell digit change that closes the gap exactly, so it is recorded here as a probable typo and not as a finding.

2. Table 2, the OLP-augmented no-medication cell prints 14.2. Two of 14 is 14.29, which rounds to 14.3. The printed value is a truncation pattern and is recorded here only.

3. The switch-over analysis in the control group prints t(16) = 0.508, p = .618, and F(1, 15) = 0.546, p = .471, for the between-encounter effect. Under a paired t with df 16 the sample is 17 people, and under a between-subject error df of 15 the sample is 17. The text says 16 control participants expressed the wish and received the third visit. The printed p of .618 matches df 16 (df 15 gives 0.6188, which rounds to .619), and the printed p of .471 matches df 15 (df 14 gives 0.4722). The methods section reports that one participant who dropped out had missing values estimated for the intention-to-treat analysis, and the paper does not state the sample used for this analysis. A 17th participant entering the switch-over analysis through that imputation is a benign alternative the paper does not rule out, so the check is recorded here and not counted. The author should confirm which N entered that analysis.

4. The pilot study effect sizes do not follow from the printed F values under the standard relation d = t times the square root of (1/n1 + 1/n2) with t squared equal to F and N = 63 split between two groups. For F(1, 59) = 130.730 the implied d is at least 2.88, printed 2.699. For F(1, 59) = 7.943 the implied d is about 0.710, printed 0.455. For F(1, 59) = 7.188 the implied d is about 0.676, printed 0.780. The paper does not state how its d values were computed, and effect sizes are not kernel-checked, so these are recorded only.

5. Table 2 prints chi-square = 9.595, p = .384 for education and chi-square = 16.379, p = .174 for employment. These p values match 9 and 12 degrees of freedom. The rows shown (three education levels, four employment categories, four groups) give 6 and 9, for which p would be .143 and .059. A further response category that is not shown would explain both, and neither p crosses .05. The chi-square computed from the counts implied by the printed percentages (with 3 of 13 for the 33.1 cell) is 9.076 for education and 14.823 for employment, which also differs from the printed statistics, so the table shown is not the full table that was tested.

6. The sign of the manipulation-check t is printed as negative in the text (t(52) = -2.276) and the direction of the claim is positive. This is a sign convention and was not counted.

Sealed checks report the printed statistic and the recomputed p. No checks were marked FINDING_CONFIRMED.

## Falsification Checks & Alternative Explanations

For each nhst check the methods statement that names the test was checked as the falsification field. The ANCOVA and medication analyses are described in the methods text. The manipulation check is described in the text as a t-test on the augmented and limited groups. The subgroup weighted-mean checks rely only on printed group sizes and means, so the falsification field records the sample characteristics sentence.

The principal alternative for the age-group and female-share conservation is that the overall figures use a different denominator, such as the 54 intention-to-treat participants rather than 54 completers. The paper reports N = 54 for both the randomized sample and the analysed sample, so the two denominators are the same here and no alternative denominator changes the result.

For the F tests, the alternative is a different error df from covariate adjustment or from a repeated-measures correction. The paper names the ANCOVA and the mixed ANOVA. Where a printed df matches the printed p, the sealed check uses that df. The check for the control switch-over analysis is not sealed, for the reason given in discrepancy 3.

A further alternative explains the interaction result: the paper argues that the encounter manipulation may create disappointment in the control arm, or demand effects in the OLP arm. These are interpretations and are not tested by any kernel check. The audit does not evaluate them.

The verdict of REPRODUCED_CLEAN means that the eight sealed checks reproduce within rounding. It does not assess whether the design supports the conclusions, whether the sample size was adequate, or whether the correction notice changes any reported number. The paper itself calls the sample small and the interaction tentative, and this audit does not disagree with that description.

## Limitations & Scope of Verdict

This audit covers the printed statistics in the main text and tables of the canonical JATS source. The supplementary files were not available in the cache and were not examined, so any value that appears only in the supplements is outside this verdict. The individual-level data were not available, so no check could be run on the raw data, and the results rest on printed summaries only.

The verdict is REPRODUCED_CLEAN with eight substantive checks, six nhst and two subgroup weighted-mean. Every check that was run was sealed. Several discrepancies are recorded above without being counted, and the reason for each is stated. The sample-size question in discrepancy 3 is the one most likely to matter to a reader, and it depends on information the paper does not provide.

The correction dated 2021-06-02 was noted from Crossref metadata and not read. Its content could change a printed value, so a reader who needs the corrected version should consult it directly.

No claim is made about intent, and none of the discrepancies is interpreted as one.
