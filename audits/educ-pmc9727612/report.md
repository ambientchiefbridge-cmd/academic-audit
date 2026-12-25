# Audit Report: Learning Introductory Biology: Students' Concept-Building Approaches Predict Transfer on Biology Exams

- Work ID: `educ-pmc9727612`
- Track: `education-policy`
- DOI: `10.1187/cbe.21-12-0335`
- PMCID: `PMC9727612`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc9727612` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9727612&retmode=xml` (SHA-256: `2e0cbd8f28db355967c7441572873e82f11745df1984ef826904e1a27864ead1`)

The study classifies introductory biology students as abstraction or exemplar learners from a laboratory function-learning task (Frey et al. concept-building paradigm), then compares their midterm performance on transfer and retention questions, with ACT and RAPM scores as covariates. The printed samples are 219 students in two courses (BIOL 1107, 142 students; BIOL 1108, 77 students), 208 consenters, a concept-building sample of 155 (110 and 45), of which 67 met the learning criterion (46 abstraction, 21 exemplar) and 88 did not. The cached source is the JATS full text. Supplementary files and figure images were not read.

## Audited Claims & Verbatim Quotes

The central claim is that abstraction learners outperformed exemplar learners on transfer questions but not on retention questions, with the learner-by-question-type interaction reported as F(1, 62) = 16.58, p < 0.001. The Results report the simple contrasts as t(96) = 0.60, p = 0.550 (retention) and t(96) = 4.51, p < 0.001 (transfer).

The ability comparisons are the claim that learner groups did not differ on ACT or RAPM. The verbatim text reads: "Abstractor and exemplar learners did not statistically differ on either composite ACT scores, Ms = 28.75 and 27.71, respectively; t(145) = 1.28, p = 0.408; or RAPM scores, Ms = 6.52 and 5.67, respectively, t(127) = 0.99, p = 0.587." Footnote 2, attached to this sentence, adds: "The p values are Tukey adjusted."

The sample-flow claim is in the Methods: "12 students from the first semester and six students from the second semester were removed from the ACT sample for not completing the RAPM task." Table 1 prints ACT samples of 106 and 42 and RAPM samples of 100 and 30.

The Discussion gives percentages (retention 83% and 81%; transfer 82% and 68%) that match the Results means of 0.83, 0.81, 0.82 and 0.68.

## Deterministic Forensic Verification

Rows run: 15 test statistics and one sample-flow comparison. Sealed: 14 checks. Thirteen nhst checks reproduce their printed p value from the printed statistic and degrees of freedom (F tests on 1 and 62 or 1 and 53 df, and t tests on 96 and 81 df). One claim_consistency check in flow mode fails.

Discrepancy sealed. For the first semester, Table 1 goes from an ACT sample of 106 to a RAPM sample of 100, a loss of 6. The text says 12 first-semester students were removed at that step, and 100 + 12 = 112, not 106. The second semester shows the mirror image: Table 1 goes from 42 to 30, a loss of 12, and the text says six. The second comparison is not a separate sealed check because the text prints "six" as a word, which cannot be bound to a numeric input.

Ability comparisons, explained. An ordinary two-tailed t test gives p = 0.203 for t(145) = 1.28 and p = 0.324 for t(127) = 0.99, against the printed 0.408 and 0.587. The paper states that these p values are Tukey adjusted. The degrees of freedom equal 148 - 3 and 130 - 3, which matches a model with three groups (abstraction, exemplar and non-learner). The Tukey-adjusted p for three groups is 0.409 (0.406 to 0.412 over the rounding of t) and 0.585 (0.581 to 0.588). Both ranges contain the printed values, so the printed p values reproduce. The nhst kernel has no studentized-range option, so these two rows were recomputed by hand.

Near threshold, reproduced. F(1, 62) = 4.17 with printed p = 0.046: the statistic's rounding interval gives p between 0.04528 and 0.04553, which rounds to 0.045 or 0.046, so this was sealed as consistent. F(1, 53) = 8.71 with printed p = 0.005 gives 0.0047 (consistent). t(81) = 1.66 with printed p = 0.10 gives 0.1008 (consistent).

Derived, not sealed. The 67 learners and 88 non-learners in the text agree with the Table 1 cells read as total then counts (abstraction 46, exemplar 21, non-learner 88, total 155). The 7.5% and 67% low-effort figures in Limitations reproduce from 5 of 67 learners and 59 of 88 non-learners.

Table 1 was also added up by hand. Every printed sample equals its three learner-type counts (for example 28 + 12 + 60 = 100 and 14 + 3 + 13 = 30), and every total equals its two courses.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the text read "six students from the first semester and 12 students from the second semester", both semesters would close: 100 + 6 = 106 and 30 + 12 = 42. No other single change does this. Changing Table 1 instead would require RAPM samples of 94 and 36, and the learner-type counts printed in those cells (28, 12, 60 and 14, 3, 13) would then not add up. The text is therefore the more likely location of the error, although the paper does not say so.

The combined counts do not depend on which version is right. Eighteen students leave between the ACT sample of 148 and the RAPM sample of 130 in both versions. The covariate analyses pool the two courses, and their degrees of freedom (62 with 65 learners, 53 with 57 learners) agree with the pooled Table 1 counts.

## Falsification Checks & Alternative Explanations

For the sealed discrepancy, one alternative is that Table 1 describes a different step than the text. The Table 1 note rules this out: it says the RAPM sample includes all students in the ACT sample who also completed the matrices test, which is the same removal the text describes. A second alternative is that "first semester" and "second semester" refer to different courses than the table columns. The text defines the first semester as BIOL 1107 with 142 students and the second as BIOL 1108 with 77, matching the table. The earlier removals in the same paragraph also match in that order: 133 - 23 = 110, 75 - 30 = 45, 110 - 4 = 106 and 45 - 3 = 42.

For the two ability comparisons, the footnote on Tukey adjustment accounts for the gap between the printed p values and an unadjusted t test, so no discrepancy is claimed there.

The Results also say that the 67 learners were 43% of the students who participated. 67 of 155 is 43.2%, but 67 of 208 consenters is 32%. The base is not defined consistently, so no check was sealed.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED at tier 2 with headline impact recorded as does_not_affect_headline, as set in proof.json. The one sealed discrepancy concerns how 18 removed students are divided between two semesters, and it does not change any pooled sample or test. The supplementary materials, the item-level scores behind Table 2, and the figure images were not available, so the classification materials and the proportions correct were not recomputed. This audit states what the printed numbers show and makes no claim about intent. The conclusions about transfer performance rest on test statistics that reproduce, but the item-level data needed to verify the means were not available.
