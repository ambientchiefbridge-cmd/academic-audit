# Audit Report: The microbiota regulate neuronal function and fear extinction learning.

- Work ID: `psyc-pmc6818753`
- Track: `psych-behavior`
- DOI: `10.1038/s41586-019-1644-y`
- PMCID: `PMC6818753`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc6818753` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6818753&retmode=xml` (SHA-256: `dfd769fd3329902b6f00b2bae2efa951bbedabf3fe780e7ff053c732670a1405`)

The target is a Nature research article with a published date of 23 October 2019 (from the JATS metadata). It reports fear-extinction experiments in germ-free (GF), antibiotic-treated (ABX) and control mice, together with calcium-imaging recordings of individual neurons. The audit read the JATS full text only. The XML contains no parsed tables (precheck: tables=0) and 15 figures. The statistics that can be recomputed appear as printed text in the figure legends. Every value in this report is either printed in that text or derived by the auditor from a printed value. No value was read off a figure image. The Figure 4 legend states that the neuron analyses use "1,204 total cells pooled from three independent experiments, from n = 7 Ctrl mice and n = 8 ABX mice", which is 15 mice in total.

## Audited Claims & Verbatim Quotes

The primary claim examined is the printed description of one group comparison in a population of neurons. The legend text reads: "no significant difference between groups (group-by-time interaction: F(10,1600) = 2.736, P = 0.1280)". The same legend prints a main effect of time for that population as "F(10,1600) = 3.138, P = 0.007". The Methods name the test for this comparison: "we used a 2-factor (time, group) repeated measures ANOVA and post-hoc linear contrasts to test for between-group differences in activity during each". The Methods do not state the unit of analysis that produces the denominator df of 1600, and they do not mention a sphericity correction or any adjusted df.

Quoted source anchors used in proof.json were produced with `desk.py quote` and passed Gate A.

## Deterministic Forensic Verification

Rows run: 11. Rows sealed: 5 (chk-4 to chk-8). Rows run and left out of `checks`: 6, all from the repeated measures ANOVAs in the Figure 4 legend.

Precheck's nhst scanner parsed 7 of the 11 F statistics in the text. I recomputed the other four one-way ANOVA statistics by hand from the Figure 1 and Extended Data legends: F(2,49), F(5,53), F(2,51) and F(2,33). The p-values were recomputed with the upper tail of the F distribution (scipy `scipy.stats.f.sf`). Each recomputed p is a derived value.

Sealed rows (one-way ANOVAs with Tukey tests, printed value, derived p):

| Row | Printed | Derived p | Outcome |
|---|---|---|---|
| F(2,49) = 8.558 | P = 0.0006 | 0.000649 | consistent (chk-4), near rounding bound |
| F(5,53) = 7.046 | P = 4.10E-05 | 4.10e-05 | consistent (chk-5) |
| F(2,51) = 11.92 | P = 5.66E-05 | 5.66e-05 | consistent (chk-6) |
| F(2,33) = 12.64 | P = 8.40E-05 | 8.40e-05 | consistent (chk-7) |
| F(2,30) = 5.131 | P = 0.0121 | 0.012117 | consistent (chk-8), near rounding bound |

Rows near a threshold: F(2,49) recomputes to 0.000649. The printed P = 0.0006 has a rounding interval of [0.00055, 0.00065), so the derived value sits just below the upper edge. F(2,30) recomputes to 0.012117 against a printed 0.0121 with interval [0.01205, 0.01215). Both are within the printed rounding bounds.

Repeated measures rows in the Figure 4 legend (run, not sealed):

| Row | Printed | Derived p at printed df | Note |
|---|---|---|---|
| F(10,1600) = 2.736, group-by-time | P = 0.1280 | 0.002424 | text says not significant; see below |
| F(10,1600) = 3.138, time | P = 0.007 | 0.000553 | reproduces at sphericity epsilon about 0.53 (derived) |
| F(10,1770) = 3.806, group-by-time | P = 0.0008 | 0.0000421 | reproduces at epsilon about 0.62 (derived) |
| F(10,1770) = 4.945, time | P < 0.0001 | 4.28e-07 | consistent at printed df; the bound is met at epsilon above about 0.55 (derived) |
| F(179,8234) = 2.749, group-by-time | P = 0.0093 | 9.0e-30 | reproduces only at epsilon about 0.04 (derived) |
| F(179,8234) = 7.033, time | P < 0.0001 | 1.2e-147 | consistent at printed df |

Three of the four rows with an exact printed P do not reproduce at the printed df, and each needs much smaller df to match. The printed df in this legend are therefore not the df that produced the printed p-values. The Methods name a 2-factor repeated measures ANOVA but do not state the unit of analysis or a sphericity correction. Because the df behind the printed p-values cannot be determined, none of the six rows is entered in `checks`, including the two rows that are consistent only at the printed df.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The row with the largest gap is the group-by-time interaction printed as F(10,1600) = 2.736, P = 0.1280, which the legend describes as no significant difference. At the printed df the derived p is 0.002424, and the rounding interval of the printed F (2.7355 to 2.7365) gives 0.002420 to 0.002429. A Greenhouse-Geisser correction scales both df by the same epsilon. Applied to the printed df, the lowest permitted epsilon (1/10, df 1 and 160) gives a derived p of 0.1001. At mouse-level df (n = 7 Ctrl and n = 8 ABX, 15 mice) the interaction error df would be 130 uncorrected, and at the lower-bound correction it becomes df 1 and 13, which gives a derived p of 0.1220; df 1 and 7 gives 0.1421. A printed P = 0.1280 is therefore reachable under a strong sphericity correction on mouse-level df, which the paper neither states nor rules out.

A common epsilon is not fully consistent within the same ANOVA: the time effect F(10,1600) = 3.138, P = 0.007 reproduces at epsilon about 0.53 on the printed df, and at that epsilon the interaction p would be about 0.016 (derived). This inconsistency is recorded, but with the unit of analysis and correction unreported it cannot be resolved from the text, so it does not support a deterministic verdict on this row.

## Falsification Checks & Alternative Explanations

For the sealed one-way ANOVA rows, the Methods and legends name the test ("one-way ANOVA with Tukey's multiple comparisons test"), the df match the printed group structure, and the F statistic is an upper-tail test. No correction applies to a one-way between-subjects ANOVA, so each row was evaluated at its printed df.

For the repeated measures rows, the alternatives tested were: (1) a sphericity correction applied to both df, which reproduces three printed p-values at epsilon values between 0.04 and 0.62; (2) mouse-level error df, which with a strong correction brings the interaction row to a derived p near 0.12; (3) a multiple-comparison factor, which would need to be about 52.8 for the interaction row and is not named in the paper; and (4) a single-digit typo in the printed p, which the legend's "no significant difference" wording does not support. Alternatives (1) and (2) are df and correction choices the paper does not rule out. Under the runbook, a p that can be matched under a different df or correction the paper does not rule out is not a finding, so these rows are described here and left out of `checks`.

An earlier draft of this bundle sealed the interaction row as a provisional finding. Its falsification step scaled only the denominator df, not both df, when testing a sphericity correction, and so it understated how far a correction can move the p-value. Review corrected that step and removed the row from `checks`.

## Limitations & Scope of Verdict

The audit used the JATS full text only. No supplementary source data, analysis code or cell-level data were available. The verdict REPRODUCED_CLEAN covers the five one-way ANOVA results only. It does not clear the repeated measures ANOVA results in the Figure 4 legend: their printed df and printed p-values do not agree, and the df or correction used could not be determined. If the authors report the unit of analysis and the correction for those analyses, the six rows should be recomputed, and the interaction row printed as P = 0.1280 should be the first one checked.

The t-tests in the legends and the percentages were not recomputed, since they lack printed test statistics in the text. No value was read off a figure image. Precheck reported no retractions, no expressions of concern and no external scrutiny.
