# Audit Report: Efficacy of App-Based Cognitive Behavioral Therapy for Body Dysmorphic Disorder with Coach Support: Initial Randomized Controlled Clinical Trial.

- Work ID: `clin-pmc9394457`
- Track: `clinical-trials`
- DOI: `10.1159/000524628`
- PMCID: `PMC9394457`
- Journal: Psychotherapy and psychosomatics

## Target Work & Canonical Source Anchors

- `pmc_pmc9394457` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9394457&retmode=xml` (SHA-256: `ff23cec706491369a0ce600d4195ea8df6c7196956be7a9ed3a79ebfb08df307`)
- `ctgov_nct04034693` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04034693` (SHA-256: `52035288e0304d8fcc1070fe5017e977064971446b74c3b29ccc3fee5d284135`)

The report covers a 12-week randomized, waitlist-controlled trial of an app-based cognitive behavioral therapy program with coach support for adults with primary body dysmorphic disorder (BDD). Eighty participants were randomized, 40 per arm. The primary outcome is the BDD-YBOCS score at week 12 in the intent-to-treat sample. The registered primary outcome, its time frame (weeks 0, 6 and 12) and the enrolment of 80 agree with the ClinicalTrials.gov record. The Table 1 baseline characteristics and the Table 2 symptom, quality-of-life and functioning outcomes were audited, together with the response, remission and dropout counts in the Results.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Claims audited: the Table 1 counts and percentages for each block with a partition of the 40 participants per arm; the Results proportions of responders (21/31 and 5/37), remitters (16/31 and 3/37) and dropouts (9/40 and 3/40); the Table 2 week 12 means, intervals and P values; and the effect sizes quoted in the abstract and Results.

Verbatim quotes used for the text-based counts include "68% (21/31) in Perspectives and 14% (5/37) in the waitlist" and "Dropout was 23% (9/40) in Perspectives and 8% (3/40) in the waitlist". The Table 1 cells are quoted from the table block of the JATS source.

## Deterministic Forensic Verification

Thirteen kernel checks were run and sealed: twelve reproduce (REPRODUCED_CLEAN) and one records a discrepancy (CLAIM_CONSISTENCY_MISMATCH). Of the twelve, nine are contingency checks, one for each Table 1 block that partitions the 40 participants in each arm: sex at birth, gender identity, race, education, marital status, employment, number of comorbid psychiatric disorders, Hispanic ethnicity, and delusional BDD. The Hispanic and delusional BDD blocks are single rows. Multi-select blocks (primary body part of concern, psychiatric diagnoses and psychotropic medication) were excluded because the footnote states that percentages can sum above 100%. Three further contingency checks cover the response, remission and dropout counts in the Results, with the sample sizes taken from the Table 2 week 12 counts (31 and 37) and the 40 per arm.

All printed percentages in the nine Table 1 blocks reproduce at one decimal from the printed counts over 40 per arm, and all three Results proportions reproduce at whole-number precision (68, 14, 52, 8, 23 and 8 percent). The kernel found no percentage, count or total mismatch in any of these twelve checks.

The discrepancy is the quality-of-life effect size at week 12. The Results print "quality of life (p = 0.001, d = 0.77) (Table 2)", and Table 2 prints 0.79 [0.28, 1.30] for the same comparison. The gap of 0.02 is larger than the 0.01 that rounding of two two-decimal values can produce. It is sealed as `chk-13`, tier 3, does_not_affect_headline. The functional-impairment effect size (0.83 in the text, 0.82 in Table 2) differs by 0.01, which is within that tolerance and is not a discrepancy.

No check in this report depends on a choice of test, because no P value is printed in Table 1 and the three Results proportions carry no test.

Rows that were examined but not sealed are listed in the falsification section, with the reason for each.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The randomized flow in the diagram uses only printed numbers: 40 per arm, 31 and 37 completers at week 12, and dropout of 9 and 3. These agree with the Results dropout counts. The response and remission proportions are computed on the 31 and 37 completers and do not depend on the dropouts.

The quality-of-life effect size is the one printed value where two printed numbers disagree. The Results give d = 0.77 and Table 2 gives d = 0.79 for the same week 12 comparison. Computed from the printed means and standard deviations (66.5 with SD 16.4, n = 28, against 55.2 with SD 12.4, n = 37), the n-weighted pooled standard deviation gives d = 0.79, with bounds from the printed rounding of 0.78 to 0.80. The equal-weight average of the two variances gives d = 0.78, with bounds 0.77 to 0.79, so the Results value of 0.77 lies inside those bounds. A second pooling convention could therefore produce the text value. The Table 2 footnote gives one definition (Cohen's d based on raw means) and the sentence cites Table 2, so the text and the table should agree, and the pair is sealed as a small discrepancy.

The age summary in the Results (mean 27, SD 9.6) is a pooled value across the two arms. Pooling the printed arm means and SDs gives a point value of 9.67 with bounds of 9.62 to 9.73 from printed rounding. The printed SD of 9.6 is reachable only at the lower end of those bounds. This is within the rounding tolerance and is not listed as a finding.

## Falsification Checks & Alternative Explanations

Items examined but not sealed, with the reason for each:

- Week 12 P values for the five outcomes in Table 2 (BDD-YBOCS, BABS, QIDS-SR, SDS, Q-LES-Q-SF). Computed by hand from the printed intervals with a normal reference, the implied P values are below 0.001 for BDD-YBOCS (z of about 6.3), BABS (z of about 4.2) and SDS (z of about 3.5), 0.0016 for QIDS-SR (printed 0.002) and 0.0007 for Q-LES-Q-SF (printed 0.001). These are consistent with the printed values. No printed standard error or test statistic exists, so no kernel check was run, and these values are not counted.
- Cohen's d of 1.44 for BDD-YBOCS. The n-weighted pooled SD gives bounds of -1.48 to -1.43, and the equal-weight average gives -1.46 to -1.41. Both include the printed value. No kernel check takes a standardized mean difference, so this is not counted.
- Dropout odds ratio 3.53 [0.79, 22.01] with P = 0.11. The unadjusted odds ratio from the printed counts is 3.58, and the two-sided Fisher exact P is 0.115. The main text states only that logistic regression was used, and the interval method is not stated, so the printed odds ratio and interval cannot be recomputed deterministically. The printed P value agrees with the unadjusted Fisher test, but that is not the stated method, so it is not counted.
- Non-Hispanic participants, printed in the text as 70 (88%). 70 of 80 is 87.5% (derived), so the percentage fits. Table 1 prints 3 and 6 Hispanic participants, which leaves 71 of 80 (derived), because its footnote assigns the one participant with missing ethnicity to non-Hispanic for calculations. The footnote explains the difference, so no discrepancy is recorded.
- The per-protocol and sensitivity analyses (d = 1.49 and d = 0.74 to 1.09), the eligibility criteria, the adverse events and the dropout model were not in the main text and were not retrieved.
- The sample size calculation (d = 0.90, 90% power, 15% dropout, 64 participants) is not reproduced by the printed tables. A standard two-group calculation before attrition gives 26 per group. The stated total depends on the attrition and rounding conventions, which are not given, so it is not counted.
- Registry comparison. The registered primary outcome (BDD-YBOCS at end of treatment, with time points at weeks 0, 6 and 12) and the enrolment of 80 match the paper. A full registry-diff check was not run.

Alternative explanations for the quality-of-life difference were considered. The 0.77 value is reproduced by the equal-weight pooling convention, and the 0.79 value by the n-weighted convention. The paper does not mention a second convention, so this remains a possible cause and does not clear the mismatch. The audit does not declare which value was intended, although the printed means and standard deviations agree with Table 2 under the usual n-weighted formula.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in the JATS full text and the registry record for the primary outcome. The individual trial data are not public, and no model was refitted. The supplementary material was not retrieved and was not downloaded, so the per-protocol analysis, sensitivity analyses and adverse event tables are outside the scope of this audit. The Cox or mixed-model estimates behind the Table 2 means were not recomputed, and the P values in Table 2 were checked only by hand from the printed intervals. The verdict is FINDING_CONFIRMED on one of thirteen sealed checks, a secondary-outcome effect size that differs by 0.02 between text and table; the other twelve reproduce, and the primary outcome is unaffected. The unsealed rows above are reported with their reasons and do not establish that the paper is free of error in those places.
