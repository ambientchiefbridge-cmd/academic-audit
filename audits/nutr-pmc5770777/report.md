# Audit Report: Age-associated microRNA expression in human peripheral blood is associated with all-cause mortality and age-related traits.

- Work ID: `nutr-pmc5770777`
- Track: `nutrition-epi`
- DOI: `10.1111/acel.12687`
- PMCID: `PMC5770777`
- Journal: Aging cell

## Target Work & Canonical Source Anchors

- `pmc_pmc5770777` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5770777&retmode=xml`

The study measured whole-blood microRNA expression in 5221 Framingham Heart Study participants: 2295 from the offspring cohort and 2926 from the third generation cohort. It identified 127 microRNAs associated with chronological age, built a microRNA age predictor from 80 microRNAs, and tested the difference between microRNA age and chronological age (microRNA delta-age) against mortality, prevalent coronary heart disease, diabetes, hypertension and cardiometabolic traits. The audited printed content is Table 1 (characteristics by cohort), Table 2 (top 25 age-associated microRNAs), Table 3 (delta-age associations), and the results text that quotes counts and percentages. The supplementary tables and figures were not downloaded.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audited claims are the count and percentage pairs in Table 1 (for example "Current smokers, n (%) 147 (6) 341 (12)"), the direction split of the 127 age-associated microRNAs ("Of the 127 age-associated miRNAs, 103 (81%) miRNAs were negatively correlated with age and 24 (19%) miRNAs were positively correlated"), and the Table 3 estimated beta, SE and T-value triples (for example "CHD 15.28 0.84 18.20 8.72E-72"). Text statements that can be matched to printed values were compared by reading: the 250 CHD cases, the 164 untreated diabetes cases and the 379 untreated hypertension cases equal sums of Table 1 rows, the mortality hazard ratio of 1.10 per year lies inside its printed interval, and the Bonferroni thresholds equal 0.05/150 and 0.05/10.

## Deterministic Forensic Verification

Twenty-three contingency and regression checks were sealed. Each of the 20 Table 1 percentage cells (10 offspring cells against N = 2295 and 10 third generation cells against N = 2926) was recomputed as count divided by the printed cohort N and rounded to integer percentages. All 20 reproduce. The 127-microRNA direction split reproduces at 81.1% and 18.9%, printed as 81% and 19%. The 20 Table 3 rows were checked for algebraic consistency between beta, SE and the printed T-value, using the decimal places printed in each cell. All 20 T-values lie inside the rounding range of beta divided by SE. The widest rounding range belongs to the delta-age total cholesterol row, where the rounded beta and SE give a magnitude between 0.60 and 0.85 for T, against the printed 0.82, which is inside that range.

Counting the checks after the final seal: 23 checks were run and all 23 verified clean (3 contingency checks and 20 regression checks). Rows run for Table 1: 20 percentage cells. Rows passing: 20. Rows sealed as failing: 0. Table 3 rows run: 20, passing: 20.

The Table 3 P-values were tested separately, not sealed. Each P-value was compared with the range of two-sided tail probabilities that its printed T-value gives over rounding bounds and every degrees of freedom from 1 to infinity. All 20 printed P-values fall inside that range. The analysis N for Table 3 is not printed, so degrees of freedom are not fixed by the paper. For the CHD row the printed P-value corresponds to a t reference near 5,160 degrees of freedom, which is close to the total sample minus model parameters, but the paper does not state this.

Table 2 rows give beta, SE, R-squared and P, but no T-value or CI. Under the kernel rule, beta and SE with P test nothing, so the 25 Table 2 rows were not sealed. The R-squared values of the top 25 rows run from 0.15 to 0.05, which is consistent with the results text range of 0.002 to 0.15 for all 127 microRNAs, since the top row is the maximum printed value.

## Counterfactual Mechanism & Sensitivity Analysis

For the cohort percentages, no alternative denominator was needed because every printed percentage reproduces at the printed N. For the direction split, the denominator 127 is printed in the same sentence, and the two counts 103 and 24 sum to it, so no alternative denominator was needed. The threshold for a miss is half a unit in the last printed digit, which is 0.5 percentage points for the integer percentages printed here.

For Table 3 the sensitivity is set by the rounding of beta and SE. The smallest interval of T-values from beta and SE is wide for the small rows, for example the triglyceride delta-age row (printed T of -1.36 against a range of -1.48 to -1.30), so rounding alone can explain most differences in those rows. The P-value analysis reaches the same conclusion across all degrees of freedom.

## Falsification Checks & Alternative Explanations

Three alternatives were considered. The first is that the Table 1 percentages use a different denominator, such as the number of participants with data. The printed percentages reproduce at the printed cohort N, so a smaller denominator is not needed and would require a second explanation for every row. The second is that Table 3 P-values reflect a different reference distribution. The printed P-values are inside the all-degrees-of-freedom range, so the reference cannot be excluded or confirmed from print. The third is a multiple-testing correction. The paper applies a Bonferroni threshold of 0.005 for Table 3 and marks significant P-values in bold, and this threshold does not change any printed P-value.

The following were compared with printed values but not sealed, with reasons. The mortality hazard ratio of 1.10 (95% CI 1.05 to 1.14) and the fully adjusted ratio of 1.15 (1.08 to 1.22) are stated only in the text; their CI-derived P-values lie inside the rounding range, but the Cox analysis N and model are not printed. The correlations of microRNA age with chronological age (r = 0.70 and 0.65) and the cohort-specific correlations (0.50 and 0.36) are reported with P-values but the analysis N for each set is not printed. The Table 2 rows and the Table 1 mean and SD summaries have no kernel mode under the printed information.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 count and percentage pairs, the 127-microRNA direction split, and the Table 3 beta, SE and T-value triples. It does not cover the Cox survival analyses, the elastic net prediction model, the genome-wide association results, or the supplementary tables, which were not downloaded. It also does not test the P-values of Table 3 against a specific degrees-of-freedom value, because the analysis N is not printed. The verdict does not evaluate the choice of covariates or the study design.
