# Audit Report: Multifaceted empathy differences in children and adults with autism.

- Work ID: `psyc-pmc8484273`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-021-98516-5`
- PMCID: `PMC8484273`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

The target is a single-cohort case-control study in Scientific Reports (published 2021-09-30) that compares autistic and neurotypical participants on a juvenile adaptation of the Multifaceted Empathy Test (MET-J), separating cognitive empathy, emotional empathy and arousal ratings across positive and negative facial stimuli. The canonical source is the PubMed Central JATS full text listed below, retrieved with the SHA-256 shown. The printed analysis sample is 184 participants: 45 autistic children and adolescents, 43 neurotypical children and adolescents, 38 autistic adults and 58 neurotypical adults. Model estimates are hierarchical Bayesian (generalized) linear mixed models with Bayesian model averaging, reported as posterior medians with 95% credible intervals. The JATS file's Supplementary Information section contains only a heading, so the Supplemental Methods describing the Bayesian t-test and chi-squared analogues were not available to this audit.

- `pmc_pmc8484273` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8484273&retmode=xml` (SHA-256: `093e5046e07c5b9ab390128e4ca1d95ef09cc49498b98a0721e2b872945909e3`)

## Audited Claims & Verbatim Quotes

The audit tested four groups of printed numbers. The first group is the sample composition in the Results. The verbatim source reads: "In total, 184 participants were included in the analysis sample: 45 children and adolescents (35 male; mean age = 11.53) with autism, and 43 neurotypical children and adolescents (34 male; mean = 11.86), 38 adults with autism (21 male; mean age = 27.65), and 58 neurotypical adults (36 male; mean age = 32.69)."

The second group is the diagnosis effect on cognitive empathy. The verbatim source reads: "(OR = 0.726, 95% CrI [0.587, 0.906], BF ROPE = 3.70)."

The third group is the age-by-valence interaction on arousal. The Results text reads: "a statistically and practically significant interaction between age and valence (β = - 0.269 [- 0.390, - 0.149], BF ROPE = 16.3)." The Table 1 row for this term reads: "Age group x Valence - 0.206 [ - 0.390, - 0.149] 89.300 147 16.3 0.005."

The fourth group is the simple valence effects reported for child and adult arousal and for the emotional-empathy diagnosis contrast. The verbatim sources read: "( d = 0.403 [0.195, 0.609])" for children, "( d = 0.137 [- 0.071, 0.342])" for adults, and "( d = 0.647 [0.489, 0.800]) than the autism group ( d = 0.459 [0.315, 0.614])" for emotional empathy.

Spacing inside numbers and minus signs follows the flattened JATS text, and the quotes are reproduced as the verified locator returned them.

## Deterministic Forensic Verification

Check 1 (`regression_consistency`) tested the Table 1 point estimate for the age-by-valence arousal term, beta = -0.206, against its printed 95% credible interval [-0.390, -0.149]. The point estimate lies inside the interval and no impossibility was found. Verdict: REPRODUCED_CLEAN. This check tests containment only and is weak for this row. The midpoint of the printed interval is -0.2695 (derived: (-0.390 + -0.149) / 2), which matches the Results-text coefficient of -0.269, while the Table 1 value of -0.206 sits 0.057 from the upper limit and 0.184 from the lower limit. A credible interval need not be symmetric, so this asymmetry is not counted, but the interval agrees with the text value rather than the table value, and the clean result for this check should not be read as confirming the Table 1 cell.

Check 2 (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`) tested the diagnosis odds ratio 0.726 with interval [0.587, 0.906]. The log-scale midpoint of the interval is -0.31572, which exponentiates to 0.7293. The log of the printed ratio is -0.32021, a difference of 0.00448 on the log scale, and the check returned no impossibility. Verdict: REPRODUCED_CLEAN. Posterior medians need not coincide with the midpoint of a credible interval, so this check tests internal consistency only.

Check 3 (`contingency`) tested the sex composition derived from printed group counts. Autistic participants include 56 male and 27 female participants (83 total), and neurotypical participants include 70 male and 31 female participants (101 total). The table totals 184, matching the stated analysis sample, and the row totals match the group sizes. The paper prints no p-value for this comparison, so none was recomputed. Verdict: REPRODUCED_CLEAN.

Further arithmetic was done by hand from printed values. The four group sizes sum to 184. The ASEBA subset of 90 participants equals 24 autistic plus 66 neurotypical. Ten of 38 autistic adults is 26.3% and ten of 45 autistic children is 22.2%, matching the printed 26% and 22%. Male percentages are 67.5% in the autistic group and 69.3% in the neurotypical group. The frequency odds ratio for male sex from these counts is 1.0887 (neurotypical relative to autistic), compared with the printed posterior-median OR of 1.091. These estimands differ, so the agreement is noted for context only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the coding implied by the text. The valence main effect for arousal (-0.137) applies to the adult reference group, and the age-by-valence interaction is added to obtain the child-group valence effect. With the text value of the interaction (-0.269), the child-group effect is -0.137 + (-0.269) = -0.406, which differs from the printed magnitude 0.403 by 0.003. With the Table 1 value (-0.206), the same calculation gives -0.343, which differs from 0.403 by 0.060. The interaction coefficient that would reproduce the printed child effect exactly is -0.403 - (-0.137) = -0.266, which lies inside the printed interval [-0.390, -0.149].

Rounding bounds: each printed coefficient is given to three decimals, so each term carries a bound of ±0.0005 and the sum carries ±0.001. The 0.003 gap between -0.406 and 0.403 is therefore larger than rounding alone would explain, and it is consistent with the use of standardized coefficients for the interaction and Cohen's d for simple effects. The table-versus-text difference of 0.063 in the interaction coefficient is not a rounding difference. Both values lie inside the printed interval, so the interval-based conclusions for this term do not change.

The emotional-empathy values are also internally consistent under the same coding. The autistic-group valence effect equals the main effect plus the diagnosis-by-valence interaction: -0.647 + 0.188 = -0.459, equal in magnitude to the printed d = 0.459 to the precision printed.

A separate, non-verdict-bearing discrepancy concerns the diagnosis Bayes factor for cognitive empathy. Table 1 prints BF ROPE = 3.677, while the Results text prints 3.70. At two decimals the table value is 3.68, so the text value differs by 0.023.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN verdict is supported by a methods quote describing the posterior summaries or the Bayesian analogue of the chi-squared test, as the required falsification fields specify. No check returned an impossibility or a decision-level mismatch.

The age-by-valence discrepancy has two candidate explanations that this audit cannot separate. One is a transcription error in the Table 1 cell, in which case the text value -0.269 is the intended coefficient. The other is a text error, in which case the table value -0.206 is intended. The derived child-group effect favors the text value, since -0.406 is closer to the printed 0.403 than -0.343 is. Neither explanation changes the verdict, because the check counts only impossibilities and both values lie inside the printed interval.

The sex-ratio odds ratio is printed without a stated direction, so the derived frequency odds ratio of 1.0887 was computed in the direction neurotypical relative to autistic. A reversed direction would give 0.9185, and the comparison to the printed value would then be inconclusive.

No raw trial data, posterior draws, or code outputs are available in the JATS file, so no value outside the printed numbers was tested.

## Limitations & Scope of Verdict

This audit checks only the printed numbers in the main text and Table 1. The Supplemental Methods and any supplementary tables were not available, and the Bayesian posterior summaries cannot be recomputed from printed values. The three verified checks test arithmetic consistency and interval containment; they do not assess the choice of model, the priors, the MET-J adaptation, or the measurement of empathy. The verdict REPRODUCED_CLEAN applies to these three checks within this scope. The age-by-valence table-versus-text discrepancy and the Bayes factor rounding difference are reported above and are not counted as defects. Sample-size and demographic claims were checked only for internal arithmetic, not against recruitment records.
