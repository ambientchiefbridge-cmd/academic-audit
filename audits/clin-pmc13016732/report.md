# Audit Report: Effects of a leadership-focused implementation strategy on uptake of digital measurement-based care in mental health clinics: a cluster randomized trial.

- Work ID: `clin-pmc13016732`
- Track: `clinical-trials`
- DOI: `10.1093/tbm/ibag007`
- PMCID: `PMC13016732`
- Journal: Translational behavioral medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13016732` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13016732&retmode=xml` (SHA-256: `2154e3692a5f2ccaff126a88ab72a9b223a0bf9a8ea04038d4df53003f88d09d`)

The target is a cluster randomized hybrid type III trial in Translational Behavioral Medicine (DOI 10.1093/tbm/ibag007; PMCID PMC13016732). It tests whether adding the Leadership and Organizational Change for Implementation (LOCI) strategy to standard digital measurement-based care (MBC) training and technical assistance improves clinic-level uptake across 35 months in outpatient mental health clinics serving youth. The JATS editorial metadata gives a received date of 2025-09-18, an accepted date of 2026-02-05, and a published date of 2026-03-13. The trial is registered as NCT04096274. The canonical source is the PMC JATS XML anchor listed above, and its SHA-256 digest is recorded in the source snapshot.

The printed design enrolled 21 clinics, with k = 10 control clinics and k = 11 LOCI clinics in the abstract. The analyses report K = 20 clinics and N = 632 clinic-by-month observations. The automated precheck reported one table, two figures, one supplement file, and one registration identifier. Its text-level scans returned zero flags for NHST, fabrication-lead, fragility, LLM-residue, and timeline patterns, and it scanned zero ratio confidence intervals. No value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

Table 1 prints the clinic sample characteristics for the control arm (MBC TTA only, K = 9) and the LOCI arm (LOCI plus MBC TTA, K = 11). The verified source locator for the state block of the control arm is "Idaho 7 78 7 64", which also contains the LOCI arm counts. The printed counts of the LOCI arm include "Oregon 2 22 3 27" and "Nevada 0 0 1 9". The legal status rows include "Non-profit 3 33 5 45", and the population rows include "Children only 0 0 1 9".

The Methods state: "One clinic permanently closed five months after the trial began for reasons unrelated to the study, resulting in 28 missing clinic-month observations." The same section states that "This extreme clinic outlier was excluded from analysis." The Figure 1 note reads "N=632 observations (K=20 clinics)."

The abstract states the mean-difference estimates and confidence intervals, for example "MYMA_Diff=5.09, 95% CI=[1.63–8.55]" at 3 months, and "MYFV_Diff=8.31 [3.07–13.56]" at 13 months.

The Results report generalized estimating equation (GEE) interaction terms for the slopes. Two examples are "b = 0.38, SE = 0.11, P = .000" for measure administration in the sustainment phase and "b = 0.01, SE = 0.12, P = .947" for feedback viewing in the same phase.

## Deterministic Forensic Verification

Four `contingency` checks were run on Table 1. Each check enters the printed counts as a single-column table, sets the denominator to the arm size, and compares each count's integer-percent rounding to the printed percentage. The four blocks are the control-arm state distribution (7, 2 and 0 of 9), the LOCI-arm state distribution (7, 3 and 1 of 11), the LOCI-arm legal status (5 and 6 of 11), and the LOCI-arm population served (1 and 10 of 11). All four returned REPRODUCED_CLEAN with no percentage mismatch and no total mismatch.

Derived checks not registered in the bundle, because no registered type covers a difference-in-means or a GEE interaction: the remaining Table 1 percentages were also recomputed. The control-arm legal status (3 and 6 of 9, printed 33 and 67) and the control-arm population block (0 and 9 of 9, printed 0 and 100) match at integer percent (derived). All fourteen LOCI and control percentages that were recomputed match their printed values (derived).

The analyzed sample size was recomputed. Twenty clinics multiplied by 33 monthly observations gives 660, and subtracting the 28 missing clinic-month observations gives 632 (derived), which equals the printed N. Twenty-one clinics by 33 months minus 28 missing minus one fully observed outlier clinic also gives 632 (derived), which is the sample described in the Methods. The arithmetic therefore supports the 20-clinic analysis sample, and the table's arm sizes of 9 and 11 indicate that the excluded clinic was in the control arm (derived from the printed arm sizes, not stated in the text).

For the abstract's mean-difference intervals, the midpoint of each printed interval was compared to the printed estimate, with rounding bounds from the half-unit limits. measure administered at 3 months: the printed limits give a midpoint of 5.090, and the rounding bounds on that midpoint are 5.0850 to 5.0950, which contain the printed 5.09. feedback viewed at 3 months: the printed limits give a midpoint of 3.815, and the rounding bounds on that midpoint are 3.8100 to 3.8200, which contain the printed 3.81. measure administered at 13 months: the printed limits give a midpoint of 9.025, and the rounding bounds on that midpoint are 9.0200 to 9.0300, which contain the printed 9.03. feedback viewed at 13 months: the printed limits give a midpoint of 8.315, and the rounding bounds on that midpoint are 8.3100 to 8.3200, which contain the printed 8.31. measure administered at 35 months: the printed limits give a midpoint of 3.820, and the rounding bounds on that midpoint are 3.8150 to 3.8250, which contain the printed 3.82. feedback viewed at 35 months: the printed limits give a midpoint of 1.410, and the rounding bounds on that midpoint are 1.4050 to 1.4150, which contain the printed 1.41. Each printed estimate is consistent with the midpoint of its printed interval at the printed precision (derived). These checks are arithmetic only, because the standard errors and the P values for the abstract estimates are not printed.

For the GEE interaction terms, the printed b and SE were converted to a z-statistic and a two-sided P-value under the usual Stata convention, which was assumed and not stated in the text. implementation-phase slope difference, measure administered (b = -0.11, SE = 0.08): the printed estimate gives z = -1.375 and a two-sided P of 0.1691, and the rounding bounds on P run from 0.1252 to 0.2167, which contain the printed 0.145. implementation-phase slope difference, feedback viewed (b = -0.05, SE = 0.08): the printed estimate gives z = -0.625 and a two-sided P of 0.5320, and the rounding bounds on P run from 0.4634 to 0.5965, which contain the printed 0.548. sustainment-phase slope difference, measure administered (b = 0.38, SE = 0.11): the printed estimate gives z = 3.455 and a two-sided P of 0.0006, and the rounding bounds on P run from 0.0002 to 0.0011, which contain the printed 0.0. sustainment-phase slope difference, feedback viewed (b = 0.01, SE = 0.12): the printed estimate gives z = 0.083 and a two-sided P of 0.9336, and the rounding bounds on P run from 0.8962 to 0.9681, which contain the printed 0.947. The printed P-values are consistent with their printed coefficients and standard errors within the rounding bounds in each case (derived).

The text describes the sustainment-phase result for measure administration as a "not supported" hypothesis at 24 months after training, while the abstract reports a superior difference at 35 months for the same outcome. These are different time points, so the two statements are not treated as contradictory.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the sample construction. The abstract gives 10 control clinics and 11 LOCI clinics, and Table 1 reports 9 control and 11 LOCI clinics as analyzed. The only arm that differs is the control arm, so the excluded clinic is a control clinic (derived from the printed arm sizes). Had the excluded clinic been a LOCI clinic, the analyzed LOCI arm would be 10 clinics, which the printed Table 1 does not show. The printed control-arm percentages are consistent with a denominator of 9 clinics (derived), and the rounding checks use that denominator.

For the sensitivity of the reported difference to the excluded clinic, the paper's own Pearson residual rule gives a single clinic with a mean absolute residual of 2.4, which is 3.5 times the average for all other clinics (printed). The implied average residual for the other clinics is 2.4 divided by 3.5, which is 0.69 (derived). The article does not report the estimates with that clinic included, so the sensitivity of the abstract estimates to the exclusion cannot be computed from the cached text.

For the GEE slopes, the point value of the two-sided P-value computed from the printed b and SE for the implementation-phase measure administration slope is 0.169 (derived), which differs from the printed 0.145. The printed value lies inside the rounding bounds of 0.125 to 0.217 (derived), so the difference is attributed to rounding of b and SE and is not counted as a discrepancy. The printed b and SE do not reproduce P = 0.145 at a single point value.

## Falsification Checks & Alternative Explanations

The first alternative explanation for the 21 and 20 clinic counts is that the abstract counts all randomized clinics while the analysis counts clinics with usable data. The Methods say that one outlier was excluded and that one clinic closed, so this explanation is consistent with the text. The exclusion was a rule based on a Pearson residual threshold, and the text reports the rule and the value. The exclusion is therefore disclosed, but the estimates with the clinic included are not printed.

The second alternative explanation is that the N of 632 counts observations differently, for example as clinic-months with at least one measure. The arithmetic of 20 clinics times 33 months minus 28 missing gives exactly 632, so this alternative is not needed to reproduce the printed N (derived).

The third alternative explanation concerns the GEE P-values. If the software reported one-sided rather than two-sided values, the printed P-values would be half of the two-sided values. For the feedback-viewed slopes, the printed 0.548 and 0.947 fall inside the rounding bounds for two-sided values and outside the bounds for half those values (derived). The text does not state the tail convention, so the two-sided reading is an inference from the printed numbers and is recorded as such.

The methods quote used for the falsification fields is the Methods sentence describing the permanent clinic closure and the 28 missing clinic-month observations, which is the link used for the 632 arithmetic.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the four registered `contingency` checks on Table 1 of this bundle. The derived arithmetic checks (the 632 sample size, the abstract confidence interval midpoints, and the GEE P-values) support the same reading but are not registered checks. The verdict does not assess the randomization, the intervention, the choice of the GEE model, the outcome measurement, the exclusion rule, or the policy conclusions.

The clinic-level monthly data are described as de-identified and are not in the cached source, so the counts, means and standard deviations in Table 1 could not be verified against the underlying records, and the GEE models could not be re-estimated. The supplement was not read in this run, and the figures were not used as numeric sources.

The abstract's mean differences and confidence intervals could only be checked for midpoint arithmetic, because their standard errors and P values are not printed. The estimates with the outlier clinic included are not reported in the cached text, so the exclusion's effect on the abstract estimates is not quantified here.
