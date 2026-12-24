# Audit Report: Surfactant proteins A and D nucleotide variants: association with retinal vascular disease.

- Work ID: `nutr-pmc12600029`
- Track: `nutrition-epi`
- DOI: `10.1038/s41390-025-04435-w`
- PMCID: `PMC12600029`
- Journal: Pediatric research

## Target Work & Canonical Source Anchors

- `pmc_pmc12600029` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12600029&retmode=xml` (SHA-256: `47bd92c018baaee94ef1b45ede8eb48dcab03eb8c6f8e72662fb88cd33ecdee4`)

The target is a pilot, prospective case-control study of SFTPA1, SFTPA2 and SFTPD variants and retinopathy of prematurity (ROP) in infants born below 32 weeks or under 1500 g at one center, enrolled 2014 to 2022, with a second group of ten infants from a biorepository (2022 to 2023). The analysed cohort is 59 infants, 42 of whom had bronchopulmonary dysplasia (BPD). The audit used the cached JATS full text only. The printed values in Table 1 and in the Results text were the inputs. Every percentage, sum and difference below was recomputed by the auditor from those printed counts. No value was taken from the supplement, which the paper cites for SNP-level and genotype-level tables and which was not available to this audit.

## Audited Claims & Verbatim Quotes

Four printed claims were compared with the tables:

1. Enrollment. The Methods state: "After enrollment of 50 infants in total, an interim analysis found several significant SNP associations." They then state: "This was followed by enrollment of 10 additional subjects to ensure the rigor of the analysis." The Results state: "A total of 59 subjects were enrolled in the study."
2. Treatment rate. The Results state that "four infants underwent treatment (6% of total subjects and 17% of those with ROP."
3. Table 1 counts and percentages for all infants (n = 59) and the BPD subset (n = 42). The table caption reads "Demographic and Clinical Characteristics of Subjects".
4. Table 1 ROP-stage block, labelled "ROP stage (n = 23)", with BPD counts that sum to 21.

The Abstract's SNP claims concern odds ratios in Tables 2 and 3 and the supplement. They were checked only where the printed p-values could be reproduced from printed values (see the falsification section).

## Deterministic Forensic Verification

The audit ran 27 printed rows of Table 1 across eight independent blocks (sex, gestational age, race, BPD, days on oxygen, ROP, ROP treatment, ROP stage), in two columns where the paper prints both cohorts. It recomputed 52 Table 1 percentage cells and one text percentage. It also ran the enrollment flow in the Methods against the Results total. In all, 12 checks were sealed: 8 contingency checks that reproduce (REPRODUCED_CLEAN) and 4 that do not (FINDING_CONFIRMED). The eight passing checks each reconcile counts to their printed denominator and reproduce every printed percentage, so they are substantive.

Rows that miss or sit near a rounding boundary:

- ROP stage, Z2S2, all infants: count 10 of 23 printed as 44%. Exact value 43.48%, which rounds to 43. The exact value sits 0.02 points below the rounding boundary of 43.5 (sealed as chk-t1-rop-stage-z2s2-all, rounding scale).
- ROP stage, Z2S2 pre plus, BPD infants: count 2 of 21 printed as 9%. Exact value 9.52%, which rounds to 10. The exact value sits 0.02 points above the boundary of 9.5 (sealed as chk-t1-rop-stage-pre-plus-bpd, rounding scale).
- Results text: four treated infants of 59 printed as 6%. Exact value 6.78%, which rounds to 7 (sealed as chk-text-treatment-6pct, rounding scale).
- Enrollment: Methods state 50 plus 10 additional subjects, which sums to 60. Results state 59 enrolled (sealed as chk-enrollment-flow-50-plus-10-vs-59, table arithmetic tier).
- Near-boundary cells that reproduce: all-infant days on oxygen, 18 of 59 printed as 31% (exact 30.51%, 0.01 above the 30.5 boundary); BPD days on oxygen, 18 of 42 printed as 43% (exact 42.86%).

The two stage misses share one pattern. Each printed stage column (4, 35, 44, 9, 4, 4 for all infants; 5, 33, 43, 9, 5, 5 for BPD infants) sums to exactly 100, and each equals largest-remainder rounding of the exact column. Half-up rounding of the same exact values gives 99 and 101. The paper does not state which rounding convention it used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for each stage miss is the printed percentage that the exact count would give. For the all-infant Z2S2 cell, a count of 10 out of 23 gives 43%, and a printed 44% would need a count whose percentage falls between 43.5 and 44.5. No integer denominator produces 44% from a count of 10: the denominator would have to lie between 22.5 and 23.0. For the BPD pre-plus cell, a printed 9% of 21 needs an exact value of at least 8.5 and below 9.5. The count 2 of 21 gives 9.52%. It matches 2 of 23 (8.70%, prints as 9) and 2 of 22 (9.09%, prints as 9), but the BPD column total is 21 and the paper states no other denominator for that row.

Rounding bounds, all derived by the auditor: the counts are integers and carry no rounding uncertainty. The percentages carry a half-unit of 0.5 points at whole-percent precision. The two stage misses lie 0.022 and 0.024 points outside that half-unit, so they fall outside the kernel's tolerance. The treatment-text miss is 0.28 points outside the half-unit (6.78 against a printed 6). The enrollment miss is 1 patient (60 against 59), which is an integer difference with no rounding component.

The sensitivity of the headline associations to the enrollment count cannot be assessed here. The Methods do not state which infant, if any, was excluded, and the analysed denominators of all tables are 59 and 42. The printed Table 1 denominators are 59 and 42, and the audit used them as printed.

## Falsification Checks & Alternative Explanations

Every failing check was re-run under each benign alternative the paper does not rule out. The alternatives were: another rounding convention (largest-remainder rounding to 100), another denominator for the same count, and an excluded infant for the enrollment count. Largest-remainder rounding reproduces both stage columns exactly. It is a rounding convention, not a difference inside the half-unit tolerance, so it does not clear the checks and the two cells stay sealed as tier-3 findings. A different denominator explains the BPD pre-plus cell only if the all-infant denominator (23) was used instead of 21, which the paper does not state, so it does not clear the check either. An unstated excluded infant would reconcile 60 to 59, but the Methods state no exclusion, so the enrollment mismatch stays sealed as a tier-2 finding with headline impact marked does_not_affect_headline, because every table uses 59 and 42 consistently.

Items the audit examined and did not seal:

- Table 2 and Table 5 odds-ratio p-values. The paper labels these as Wald tests. Computed from the printed odds ratios and 95% intervals, the z-based p-value lies within rounding bounds for 13 of 14 rows. The one exception, Table 2 all-infant gestational age (printed p = 0.0019), has a z-based range of 0.00058 to 0.00159, but a t-based range with 55 degrees of freedom of 0.00111 to 0.00258 includes the printed value. The model degrees of freedom are not stated, so this is an unstated-df result and not a finding.
- Table 3 p-values. The paper labels these as likelihood-ratio tests, which cannot be reproduced from the printed odds ratios and intervals. Not checked.
- Pearson correlation for gestational age and days on oxygen, printed as rho = -0.56 with 95% CI [-0.74, -0.31]. The printed interval reproduces with n = 42 (Fisher z gives -0.738 to -0.309) and not with n = 59 (-0.714 to -0.355). The paper does not state which cohort the correlation uses, so the result is not deterministic and is not sealed.
- Haplotype p-values in the whole-cohort Results (Additive 0.068, Dominant 0.059) and in the BPD-cohort Results (Additive 0.083, Dominant 0.11, which match Table 5). The whole-cohort values have no printed table, and the populations differ, so they were not compared.
- Table 1 labels. The stage rows are labelled "Z2 S2" and "Z2S2" as separate lines. This is a label question only, not a count question.
- Likelihood-ratio p-values for rs1965707 against the Table 4 AIC values. If AIC is the usual -2 log-likelihood plus twice the parameter count, the codominant versus dominant statistic is 2 + 55.96 - 56.44 = 1.52, giving p = 0.22 where the text prints 0.15, and the codominant versus additive statistic is 2 + 54.83 - 56.44 = 0.39, giving p = 0.53 where the text prints 0.52. The paper does not state the AIC formula, the parameter counts, or whether covariates are in these models, so this is not deterministic. Neither p-value crosses 0.05.
- The SNP-level counts in Table 3, the genotype incidences quoted in the Results, and the supplementary tables. These were not recomputable from the printed values.

No check was released. The verdict is FINDING_CONFIRMED because the failing checks are kernel-level misses, although all four are of small magnitude and none changes a significance decision that the paper reports.

## Limitations & Scope of Verdict

The audit is limited to the cached PMC JATS full text. The supplement, which holds the SNP-level genotype tables, was not available, so the abstract's whole-cohort SNP claims were not checked against data. The odds-ratio and p-value checks were restricted to values printed in the main text. The audit did not check the genotyping methods or the laboratory assays.

The verdict covers 12 sealed checks: 8 that reproduce and 4 that do not. Those 4 are rounding-scale misses in Table 1 and the text and a count mismatch in the enrollment flow. The verdict makes no claim about how these misses arose or about the study's conclusions. It states only what the printed numbers recompute to, under the stated conventions.
