# Audit Report: Fine particulate matter exposure and cystic fibrosis morbidity in the age of cystic fibrosis transmembrane conductance regulator modulators, an observational study.

- Work ID: `nutr-pmc13752825`
- Track: `nutrition-epi`
- DOI: `10.1093/annalsats/aaoag124`
- PMCID: `PMC13752825`
- Journal: Annals of the American Thoracic Society

![Audit mechanism diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

- `pmc_pmc13752825` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13752825&retmode=xml` (SHA-256: `11eb5e5a8664f6e34cc653ebe267b20a75ffdf44d644f044f7537c75bb4f1eae`)

The audit used the JATS full text only. The paper's numeric content that could be recomputed from printed values is Table 1 (included and excluded people with cystic fibrosis), Table 2 (spirometry summary), and a few percentages in the Results text. The main regression and survival models were not reproduced, because the cohort data are not available here and the printed estimates carry a confidence interval but no standard error or test statistic.

## Audited Claims & Verbatim Quotes

The abstract gives the cohort as "a retrospective cohort of 5661 from the Cystic Fibrosis Foundation Registry". The Table 1 header prints "No. of people | 5661 | 8553", so the included count matches the abstract. The Results text states that "The cohort was 50% male (2855 patients)", which matches the printed included count and percentage.

The abstract reports a "0.82-point decrease" in FEV1 percent predicted per 10 percentage points of exposure, while the Results text reports "β = -0.81". The two values differ by 0.01, which equals the sum of the two half-units at two decimals, so the gap is inside the kernel's rounding tolerance and is recorded as explained.

The Results text states that "Most (80%) patients were non-Hispanic race", and the Table 1 Hispanic row reads "Patient is of Hispanic Origin, No. (%) | 1333 (19.9) | 1322 (11.4)". The Results text also gives "5560 (4.8%) during ivacaftor use, 9655 (8.3%) with LI, 3355 (2.9%) with TI, and 26 221 (22.6%) during triple therapy with ETI". The Black row reads "Black or African American, yes, No. (%) | 383 (6.8) | 531 (3.2) | .20".

## Deterministic Forensic Verification

Six contingency checks were sealed, covering 11 of the 24 printed rows that were recomputed. Two checks reproduce: chk-1 covers the male row and five race rows (all except Black), and chk-3 reproduces the Black row p-value from the printed count of 531 with a Yates-corrected chi-square (p = 0.197, printed .20). Four checks fail and were sealed as findings: chk-2 (the Black excluded percentage), chk-4 (the Hispanic percentages), chk-5 (the mutation-class excluded column total), and chk-6 (the Native Hawaiian or Other Pacific Islander p-value, printed .37, where the stated Yates-corrected test on the printed counts gives 0.3753, which rounds to .38).

The other printed Table 1 p-values for people were rerun with the same test and reproduce, without separate sealed checks: male 0.119 (printed .12), American Indian or Alaska Native 0.0104 (.01), Asian 0.0009 (.001), and White, some other race, Hispanic origin and mutation class all below .001 as printed.

Thirteen further printed rows were recomputed but not sealed, because their totals are derived from sums of printed rows rather than printed themselves, and the binder cannot bind derived totals. These are the census-region block (5 rows), the RUCA block (4 rows), and the four modulator percentages in the Results text (whose total, 116 082, is printed with a space). The census-region rows reproduce on the derived totals 81,179 and 115,237. The RUCA rows fail the same margin test on those totals: included rows sum to 80,878 (301 short) and excluded rows sum to 114,246 (991 short). The RUCA margin failure is reported here as unsealed.

Sibling splits were tested together: the census region, the mutation class, and RUCA each received a margin test on both columns. Mutation class fails in the excluded column (sealed as chk-5). RUCA fails in both columns (unsealed, reported above). Census region reproduces.

Rows near a rounding threshold were checked by hand. The included Midwest value 17,018/81,179 = 20.964 rounds to 21.0 and sits 0.01 from the boundary at 20.95. The excluded RUCA small-town value 5,421/114,246 = 4.745 rounds to 4.7 and sits 0.005 from the boundary at 4.75. The excluded RUCA micropolitan value 18,571/114,246 = 16.255 rounds to 16.3 and sits 0.005 from the boundary at 16.25. All three reproduce on the stated denominator.

## Counterfactual Mechanism & Sensitivity Analysis

The printed excluded Black percentage would reproduce as 6.2% if the printed value were 6.2 instead of 3.2, a one-digit change. The printed count of 531 and the printed p-value of .20 both support 6.2%. An excluded count consistent with the printed 3.2% would be 270 to 277, and a chi-square test using that count gives p far below .001.

The mutation-class excluded column is short by 111 persons relative to the printed total of 8,553. The printed excluded percentages reproduce on 8,442, not 8,553, so the 111 persons are assigned to no printed class. The gap is 1.3% of the printed excluded total. No single-digit change closes the gap.

The Hispanic percentages cannot be reproduced by any denominator within the printed cohort. The included value 1,333/5,661 = 23.55% differs from 19.9%, and reproducing 19.9% would need a denominator of about 6,698, which is larger than the cohort. Counts from 1,124 to 1,129 would reproduce 19.9% of 5,661. The excluded value 1,322/8,553 = 15.46% differs from 11.4%, and 11.4% of 8,553 corresponds to counts from 971 to 979. The text sentence that 80% of patients were non-Hispanic matches the printed 19.9%, while the printed counts imply 76.5% non-Hispanic (1 - 1,333/5,661 = 76.45%).

For the RUCA block, the printed percentages reproduce on the RUCA row sums and not on the region totals. For example, included Metropolitan 74,920/80,878 = 92.63 prints as 92.6, but 74,920/81,179 = 92.29. Under the region totals the RUCA percentages would not reproduce, and under the row sums the region totals would not match the rows. The two blocks disagree by 301 and 991 persons, which is a discrepancy that stands whichever denominator is taken.

## Falsification Checks & Alternative Explanations

Each sealed finding was rerun under the benign alternatives the paper could support. For the Black row, the alternative denominator of the summed excluded race rows (8,863) gives 6.0%, which still does not reproduce 3.2%. For the Hispanic row, no denominator within the cohort reproduces the printed percentages. For the mutation class, the alternative denominator of the row sum (8,442) reproduces the printed percentages, so the printed percentages are internally consistent with the rows but not with the printed total, and the margin discrepancy remains.

The paper states that P-values come from a chi-square test with continuity correction, and the Black p-value was checked against that method. The paper does not describe a missing-data row or footnote for the mutation class or for RUCA. The Methods state that individuals with more than 33% missing data were excluded, but this does not identify the 111 persons or the RUCA shortfalls, so the mutation-class finding is not cleared by a footnote. Unrecorded mutation class for 111 excluded people is a plausible explanation, and the Methods refer to the supplement for more detail on mutation class. The supplement was not opened.

For the Native Hawaiian or Other Pacific Islander p-value, the uncorrected chi-square (0.279) and Fisher exact test (0.329) do not give .37. Truncation instead of rounding, or an excluded denominator about 10 people smaller, would give .37, and the paper states neither. The miss is 0.0003 beyond the half-unit tolerance, and the row is not significant either way.

The census-region block reproduces on the same column sums, which shows that the excluded and included cohorts are summed consistently in that block. That the RUCA block does not is the reason it is reported as a discrepancy. The abstract and Results FEV1 values (0.82 and 0.81) fall inside the rounding tolerance and are recorded as explained.

## Limitations & Scope of Verdict

Only Table 1, the Table 2 total, and the modulator percentages in the Results were recomputed. Table 2 means and standard deviations cannot be recomputed without person-level data. The regression coefficients and confidence intervals were not tested beyond the CI containment reading, because no standard errors or test statistics are printed. Two printed estimates were noted and not sealed, because the kernels test only containment, ratio midpoint and the significance decision for them, and those pass. The male-sex hazard ratio for *P. aeruginosa* is printed as 0.89 (95% CI, 0.82-0.96; P < .0001), while that interval implies a Wald p near .004. The White coefficient for FEV1 is printed as 11.9 (95% CI, 8.16-14.6), while the midpoint of that interval is 11.38. The one supplement file that the precheck located was not opened, and the registry data are not available here, so the mixed-effects and survival models were not reproduced.

Denominators that are derived rather than printed are the non-Black counts (5,278 and 8,022) and the remaining counts for chk-6 (5,653 and 8,534), all bound as differences of printed totals, the census-region person-year totals (81,179 and 115,237), and the RUCA row sums (80,878 and 114,246). The printed values are the cells of Table 1, the Table 2 total, and the Results percentages. No values were read from a figure image. The verdict covers the printed table arithmetic and the six sealed checks listed above; the thirteen unsealed rows are reported with their recomputed values and are not part of the sealed verdict.
