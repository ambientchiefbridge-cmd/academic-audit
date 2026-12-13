# Audit Report: The Effects of the Constructivist Learning Approach on Student's Academic Achievement: A Meta-Analysis Study

- Work ID: `educ-ej1077612`
- Track: `education-policy`
- DOI: ``
- PMCID: ``
- Journal: Turkish Online Journal of Educational Technology - TOJET

## Target Work & Canonical Source Anchors

- `pdf_educ-ej1077612` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ1077612.pdf` (SHA-256: `e905d6146c8104b138b8f166343597507c5cf9036e3f8f88615d247436d55d52`)

The target is a 14-page meta-analysis by Ayaz and Sekerci, published in TOJET volume 14, issue 4 (October 2015). It pools 53 study effects from theses and journal articles dated 2003 to 2014, comparing a constructivist learning approach with traditional teaching on academic achievement. The printed summary sample total is 3271 across control and experimental groups. The study-level inputs are the 53 rows of the forest plot in Figure 1 (page 6). These rows were read from the PDF text layer, not from a figure image. Each row prints a standardized mean difference, a standard error, a variance, 95% bounds, a Z value and a p value.

The printed overall estimates are a random-effects value of 1.156 (SE 0.125, 95% CI 0.910 to 1.402) and a fixed-effects value of 0.927 (SE 0.038, 95% CI 0.852 to 1.002), both in Table 1 on page 5. The paper uses the random-effects value as its headline result.

## Audited Claims & Verbatim Quotes

Five claims were audited. The first two are pooled-estimate claims that were recomputed. The third is a homogeneity statement that was checked and did not reproduce. The fourth is a count of study directions. The fifth is a cross-section consistency check between a moderator table and the conclusions.

1. Random-effects pooled effect, page 5, Table 1 REM row: "REM 1.156 52 62.440 69.832 0.125 0.910 1.402". The same page states that "the average effect size value was found to be 1.156 with a standard error of 0.125."
2. Fixed-effects pooled effect, page 5, Table 1 SEM row: "SEM 0.927 52 531.540 69.832 0.038 0.852 1.002".
3. Homogeneity of the random-effects model. The paper states that "the value of homogeneity found by the random effects model seems not to exceed the critical value" of 69.832, with the printed value 62.440. The methods section (page 5) states that "the fixed effects model (SEM) and a random effects model (REM) is required for testing the homogeneity of the study."
4. Direction count, page 6: "we see that 50 of the 53 studies showed a positive effect size and 3 of them have negative effects."
5. Moderator consistency. The Table 2 row on page 8 reads "Master's thesis 25 1.341", while the conclusions on page 9 state "The highest effect size values are found in the thesis (ES=1.419)."

## Deterministic Forensic Verification

Row integrity was checked first. For each of the 53 forest-plot rows, the squared printed standard error matches the printed variance to within 0.0015, the printed bounds equal the effect plus or minus 1.96 times the standard error to within 0.002, and the printed Z equals effect divided by standard error to within 0.02. No row failed. The row count is 53. Of the rows, 50 have positive effects and 3 have negative effects, with a minimum of -0.194 and a maximum of 4.946. These match the text on page 6.

Check chk_re_pooled_effect ran the meta_analysis_recalculation mode with the random model and the printed values 1.156, 0.910 and 1.402. The recomputed DerSimonian-Laird pooled effect is 1.15603 with SE 0.12535 and 95% CI 0.91034 to 1.40171. The Z value is 9.2224, derived by dividing the pooled effect by its SE. The printed Z of 9.222 matches. Verdict: REPRODUCED_CLEAN.

Check chk_fe_pooled_effect ran the same mode with the fixed model and the printed value 0.927. The recomputed fixed-effect pooled value is 0.92657 with SE 0.0384 and CI 0.85132 to 1.00183. The printed SE of 0.038 and CI of 0.852 to 1.002 agree with the printed mean at printed precision, because 0.927 minus 1.96 times 0.038 is 0.852 (derived). Verdict: REPRODUCED_CLEAN.

Derived values not printed in the paper are the DerSimonian-Laird tau-squared of 0.7325, the I-squared of 90.2 percent, and the fixed-effect Q of 531.70. The printed fixed-effect Q is 531.540. The difference is within the sampled rounding bounds described below.

Sampled rounding bounds were computed by drawing 20,000 perturbations, each printed effect and standard error shifted uniformly within plus or minus 0.0005. These bounds are sampled, not analytic. Fixed-effect Q ranges from 530.74 to 532.78 and contains the printed 531.540. Fixed-effect mean ranges from 0.9254 to 0.9277 and contains 0.927. Random-effects SE ranges from 0.12521 to 0.12548 and contains 0.125. Random-effects Z ranges from 9.2135 to 9.2312 and contains 9.222.

The printed random-effects Q of 62.440 was recomputed and did not reproduce. Under the same random weights used for the pooled estimate, the statistic is 80.83, with a sampled range of 80.70 to 80.98. The fixed-effect Q is 531.70. A tau-squared of about 0.994 would be needed to produce 62.44 under random weights, compared with the DerSimonian-Laird value of 0.7325. No tested scheme returned 62.440. This value is reported here and is not counted as a finding; see the falsification section.

Table 2 moderator sample counts were summed as a consistency check. Publication type sums to 53 (25, 9 and 19), courses sum to 53, educational level sums to 53, sample size sums to 53 (30 and 23), practice time sums to 53 (31 and 22), and method sums to 53. All are consistent with the 53 included studies.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The random-effects estimate is a weighted mean with weights 1 divided by the sum of the squared standard error and tau-squared. With tau-squared at 0.7325 (derived), the 53 random-effects weights fall between 1.56 and 2.11 percent of the total (derived), so the weights are close to uniform. The pooled value moves from 0.927 under fixed weights to 1.156 under random weights. The difference is the mechanism the paper's headline depends on. It therefore matters which heterogeneity estimator is used, and the printed text does not name one.

For the printed homogeneity value of 62.440, the value that would reproduce it under random weights is a tau-squared of about 0.994 (derived). That is not the DerSimonian-Laird value, so the printed Q is not a random-weights statistic computed on the same estimator as the printed pooled value. Under the paper's own critical value of 69.832, the printed 62.440 lies below the critical value, while the recomputed random-weights value of 80.83 lies above it. The fixed-effect Q of 531.70 is far above the critical value under either reading.

The printed values used here are the 53 study rows, the pooled estimates in Table 1, the Q values in Table 1, and the critical value of 69.832. The derived values are the DerSimonian-Laird tau-squared, the random-effects SE, the Z values, the sampled rounding ranges, and the alternative Q values.

## Falsification Checks & Alternative Explanations

The methods quote on page 5 states that the fixed-effects and random-effects models are both required for testing homogeneity. That quote was used as the methods quote for both pooled-estimate checks.

Alternative explanation 1 is that the printed random-effects Q uses a different denominator. Four schemes were tested: random weights with the DerSimonian-Laird tau-squared (80.83), fixed weights (531.70), a Hedges-type tau-squared of (Q minus df) divided by k (Q of 7.82), and the tau-squared needed to hit 62.44 (about 0.994). None returned 62.440. An exclusion that the paper does not disclose could change Q, but no exclusion is printed, so none was tested.

Alternative explanation 2 is that the fixed-effect Q of 531.540 is a rounding artifact. The sampled bounds of 530.74 to 532.78 contain the printed value, so this is not counted.

Alternative explanation 3 is that the fixed-effect lower bound of 0.852 disagrees with the recomputed 0.8513. The printed SE of 0.038 and the printed mean of 0.927 reproduce the printed bound at printed precision, so this is not counted.

Discrepancy 4 is the Table 2 Master's thesis value of 1.341 against the conclusions' 1.419 for the same category. A single printed value that the text contradicts falls in the class of discrepancies that are not counted. It is reported here and left out of the checks.

Discrepancy 5 is the printed random-effects Q of 62.440, discussed above. Because the paper does not state the formula for its random-effects Q, and no tested scheme reproduces it, it is reported here and not counted as a confirmed finding. A reader who needs a verdict on this statistic should obtain the authors' analysis file.

Not recomputed: the power value of 0.972, the trim-and-fill count of 12 studies, the 4860-study figure in the conclusions, and the moderator Q values (7.437, 9.838, 40.167, 1.007, 0.173 and 11.416). The forest plot does not print the moderator label for each study, so the moderator groupings cannot be mapped to the 53 rows.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on two verified checks, both covering the pooled effects and their confidence intervals. The audit covers the 53 study rows, the printed pooled and fixed-effect results in Table 1, and the printed Q values. It does not cover the moderator analyses in Table 2 beyond the sample-count sums, the publication-bias analyses, the power analysis, or the coding of the individual studies.

The study inputs were read from the PDF text layer. The figure image was not inspected separately. The Table 1 homogeneity statistic for the random-effects row (62.440) is not reproduced under any tested scheme, and the verdict does not treat it as a confirmed defect because the paper does not state how that statistic is computed. The rounding ranges are sampled rather than analytic bounds. The Table 2 versus conclusions discrepancy is reported but not counted. No intent is inferred from any of these discrepancies, and the verdict describes only the printed numbers and what they reproduce.
