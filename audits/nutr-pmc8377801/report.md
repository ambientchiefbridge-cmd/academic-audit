# Audit Report: Effectiveness of the CoronaVac vaccine in older adults during a gamma variant associated epidemic of covid-19 in Brazil: test negative case-control study.

- Work ID: `nutr-pmc8377801`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj.n2015`
- PMCID: `PMC8377801`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc8377801` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8377801&retmode=xml` (SHA-256: `88ab1fece0f64cffa931ae38b0b17774db67e3def99158fe78247dd2dd9e3cc6`)

The target is a 2021 matched test-negative case-control study of the inactivated CoronaVac vaccine in adults aged 70 years and older in São Paulo state, Brazil. The study period ran from 17 January 2021 to 29 April 2021, during a gamma-variant epidemic wave. The paper reports 55,519 RT-PCR results from 22,177 people in matched case and control sets, with 13,283 cases and 42,236 control entries. Both of its tables are present as XML tables in the cached full text, so every table value below was read from table text, not from an image. The supplementary file and the linked protocol were not reviewed. The paper lists no ClinicalTrials.gov identifier.

## Audited Claims & Verbatim Quotes

Nine checks were selected. Checks chk-1, chk-2, and chk-3 cover the Table 1 column blocks for age group, vaccination status, and comorbidity. Check chk-4 covers the matched-set counts printed in the Results text. Check chk-5 covers the hospital admission and death fractions in Table 1. Checks chk-6 to chk-9 cover four adjusted Table 2 odds ratios: two doses at 14 days or more against symptomatic covid-19, one dose at 14 days or more against symptomatic covid-19, one dose at 14 days or more against hospital admission, and one dose at 14 days or more against death. Each quoted string was extracted with `desk.py quote`, and the locator for each check is stored in `proof.json`.

## Deterministic Forensic Verification

Nine checks were run. Checks chk-1 to chk-5 used the `contingency` kernel on Table 1 and the Results text. Checks chk-6 to chk-9 used the `table_ratio_and_subgroup` kernel in log-scale midpoint mode on Table 2. All nine passed.

Check chk-1 (age groups). The printed column totals are 17,622 (test negative), 26,433 (test positive), 42,236 (controls), and 13,283 (cases). Each printed age-group count sums to its column total, for example 12,123 + 4,301 + 1,198 = 17,622. All twelve printed percentages reproduce at one decimal. For example, 12,123/17,622 = 68.80%, and 7,045/42,236 = 16.68%, which rounds to 16.7%.

Check chk-2 (vaccination status). The five status rows sum to each printed column total. For the test-negative column, 11,986 + 1,446 + 1,797 + 1,041 + 1,352 = 17,622. The four printed not-vaccinated percentages reproduce: 11,986/17,622 = 68.02%, 17,233/26,433 = 65.20%, 27,994/42,236 = 66.28%, and 8,989/13,283 = 67.67%.

Check chk-3 (comorbidity). The three comorbidity rows sum to the column totals, for example 10,027 + 6,984 + 611 = 17,622. All twelve printed percentages reproduce at one decimal. For the case column, 6,713/13,283 = 50.54%, which rounds to 50.5%.

Check chk-4 (matched-set conservation). The Results text reports 3,881 sets with one control, 1,963 with two, 1,044 with three, 678 with four, and 5,717 with five. Each set has one case, so the case total is 3,881 + 1,963 + 1,044 + 678 + 5,717 = 13,283, which equals the printed case total. Counting control entries with multiplicity gives 1 x 3,881 + 2 x 1,963 + 3 x 1,044 + 4 x 678 + 5 x 5,717 = 42,236, which equals the printed control total. This check reproduced, and it is the most direct arithmetic link between the Results text and Table 1.

Check chk-5 (hospital admissions and deaths). Eight printed fractions were recomputed with their own denominators. Hospital admissions: 4,524/17,484 = 25.88% (printed 25.9); 12,987/26,221 = 49.53% (printed 49.5); 11,020/41,980 = 26.2506% (printed 26.3); 7,043/13,175 = 53.46% (printed 53.5). Deaths: 1,594/16,710 = 9.54% (printed 9.5); 7,054/24,508 = 28.78% (printed 28.8); 4,072/40,134 = 10.15% (printed 10.1); 3,549/12,251 = 28.97% (printed 29.0). The 11,020 fraction is just above the 26.25 boundary and rounds to the printed 26.3.

Checks chk-6 to chk-9 (Table 2). Each check takes the printed odds ratio and 95% confidence interval, computes the geometric midpoint of the interval on the log scale, and compares it with the printed odds ratio. It also compares the printed p value with the decision implied by the interval. Chk-6 is the adjusted two-dose estimate at 14 days or more: 0.53 (0.46 to 0.61), with exact midpoint 0.5297. Chk-7 is the adjusted one-dose estimate at 14 days or more: 0.88 (0.79 to 0.96), with exact midpoint 0.8709. Chk-8 is the adjusted hospital estimate: 0.83 (0.73 to 0.94), with exact midpoint 0.8284 and printed p 0.004. Chk-9 is the adjusted death estimate: 0.69 (0.58 to 0.82), with exact midpoint 0.6896 and printed p below 0.001. Taking the printed bounds as rounded to two decimals, the midpoint can range from 0.8658 to 0.8759 for chk-7, which overlaps the rounding interval [0.875, 0.885) of the printed 0.88. The same overlap holds for the other three rows. All four checks passed with the printed p values.

Discrepancies computed but not counted. The gamma-variant share is printed as 78.4% of 4,887 genotyped isolates (3,834 gamma isolates). The exact share is 3,834/4,887 = 78.453%, which rounds to 78.5%. The printed value misses its rounding interval [78.35%, 78.45%) by about 0.003 points, which is below the 0.2-point threshold for a finding, so it is listed here only. The Results text also reports 2.82 million first CoronaVac doses as roughly 85% coverage of adults aged 70 years and older. Dividing by the printed population of 3.23 million gives 2.82/3.23 = 87.3%. The paper does not state the denominator used for the 85% figure, so this is recorded as an unreconciled value. The second-dose figure of 2.10 million gives 65.0% on the same population, which matches the printed 65%.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram is the generic mechanism template for this bundle. The substantive flow is from the printed set-size counts in the Results text to the case and control totals in Table 1. Check chk-4 is sensitive to any single set-size count. A change of one set in the one-to-five category changes the control total by five entries and the case total by one, so the printed totals are reproduced only with the counts stated in the text. For the percentage checks, a one-unit change in a count shifts its percentage by 100 divided by the denominator. For the Table 1 denominators of 12,251 to 42,236 this is between 0.002 and 0.008 points, which is smaller than the one-decimal rounding interval. A single-cell change of one unit therefore would not necessarily alter a printed percentage, which is why the checks test sums and denominators together rather than single cells. No counterfactual summary was asserted beyond these computed values, and no sensitivity threshold was applied to any row.

## Falsification Checks & Alternative Explanations

One alternative reading of the Table 1 control column is that it counts unique people rather than matched entries. The printed control total of 42,236 equals the multiplicity count implied by the set sizes. The Results text also reports 6,223 participants who contributed more than once as controls, so a unique-person count would be lower than 42,236. The printed total therefore follows the entry-based count.

A second point concerns the hospital and death analyses. The text gives their subsets as n = 30,308 and n = 14,624, and these subsets cannot be reconstructed from the printed Table 1 counts. This does not change the arithmetic results of chk-1 through chk-9, but it limits how far the hospital and death estimates can be tied to the Table 1 counts.

The methods state that the power threshold was met for CoronaVac and not for ChAdOx1, and that the analysis was restricted to CoronaVac accordingly. The text also reports that the matching procedure changed after peer review, from one-to-one to an unbalanced design with up to five controls. The text documents that change, and the printed numbers in the checks follow the unbalanced design. Subgroup and sensitivity analyses are reported in the supplement, which was not reviewed. None of the checks here tests the choice of matching or the model specification.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of nine printed relationships: five Table 1 and Results count and percentage blocks, which include the matched-set conservation check, one hospital and death percentage block, and four Table 2 log-scale midpoint and p-value checks. It does not assess the causal interpretation, the choice of test-negative design, confounding by calendar time, or the adjustment model. The vaccine effectiveness estimates were not recomputed from individual-level data, which are not available. The supplementary tables and the protocol were not reviewed, and the hospital and death subsets are not reconstructable from the printed values. The verdict therefore describes the internal arithmetic of the printed tables and text only.
