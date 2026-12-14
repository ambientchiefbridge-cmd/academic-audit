# Audit Report: Adoption of virtual reality technology in higher education: An evaluation of five teaching semesters in a purpose-designed laboratory

- Work ID: `educ-pmc8265284`
- Track: `education-policy`
- DOI: `10.1007/s10639-021-10653-6`
- PMCID: `PMC8265284`
- Journal: Education and information technologies

## Target Work & Canonical Source Anchors

- `pmc_pmc8265284` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8265284&retmode=xml` (SHA-256: `de97414ce8e90d7779fc2efda74d88d1b912e5d24c8e3c233e6f6261a5d799cb`)

The target article describes a virtual reality teaching laboratory opened in semester 2 of 2017 at The University of Sydney, and reports five teaching semesters of use. The article contains five tables. Table 1 lists hardware and signage costs, Table 2 lists the annual operating budget, Table 3 lists the content used by seven engineering units, Table 4 summarises an online survey of 295 engineering undergraduates, and Table 5 cross-tabulates reported discomfort against two survey outcomes (learning outcomes and future use) with odds ratios and p-values. The text also reports subgroup totals for student visits by faculty, with a stated total of n = 7952.

The canonical source is the PMC JATS XML listed above, retrieved into the local cache and hashed as shown. No value in this report was read from a figure image. The precheck found no clinical trial registration, no retracted references, no linked code repositories and no correlation matrices. The JATS editorial metadata lists received 2021-03-15, accepted 2021-06-23 and published 2021-07-08, a 100-day turnaround. These dates were not used as a check.

## Audited Claims & Verbatim Quotes

Claim 1 concerns the association between discomfort and learning outcomes. The text states: "Calculated odds ratio (OR) gave near equivalence (OR = 0.96, 95% CI = 0.57-1.63, p = 0.89), which indicates that discomfort did not have a significant effect on learning outcomes." The matching cells in Table 5 are printed as "Did you experience VR discomfort? Yes 76 (25.8%) 31 (10.5%) 0.96 (0.89) 81 (27.5%) 26 (8.8%) 1.73 (0.05) No 135 (45.8%) 53 (18.0%) 121 (41.0%) 67 (22.7%)", with the table footnote "p-values from the Fisher exact test for the contingency table".

Claim 2 concerns the association between discomfort and future use. Table 5 prints an odds ratio of 1.73 with p = 0.05 for this pairing. The text describes a higher proportion of discomfort among students who answered yes to future use. The same table locator supports this claim.

Claim 3 concerns subgroup totals for visits. The text states: "Of all the student visits, 53.0% (4212 students, 20 units) were from engineering units, 23.8% (1894 students, 16 units) arts & social sciences units, ..." and, in the same section, "Individual students were recorded ( n = 4833) and the total laboratory visits ( n = 7952)". The text labels the subgroup counts as students. The subgroup counts sum to the total visit count, not to the individual-student count, so this audit reads them as visits.

## Deterministic Forensic Verification

Three checks were run with the kernel. Each claimed verdict is REPRODUCED_CLEAN.

- chk-1, `contingency`, Table 5 learning-outcome pairing. The 2x2 table is [[76, 31], [135, 53]]. Derived row totals are 107 and 188, and derived column totals are 211 and 84, matching the printed margins. The derived odds ratio is (76 x 53) / (31 x 135) = 0.96249, which lies inside the rounding interval for the printed 0.96, namely [0.955, 0.965). The derived two-sided Fisher exact p is 0.894, which lies inside the interval for the printed 0.89, namely [0.885, 0.895). All four printed cell percentages reproduce at one decimal over the denominator 295.
- chk-2, `contingency`, Table 5 future-use pairing. The 2x2 table is [[81, 26], [121, 67]]. Derived row totals are 107 and 188, and derived column totals are 202 and 93. The derived odds ratio is 1.72505, which lies inside the rounding interval for the printed 1.73, namely [1.725, 1.735). The margin on that bound is 0.00005, so the reproduction is close to the edge of the interval. The derived two-sided Fisher exact p is 0.0507, which lies inside the interval for the printed 0.05, namely [0.045, 0.055). All four printed cell percentages reproduce at one decimal over the denominator 295.
- chk-3, `supplement_conservation` in `denominator_conservation` mode. The main-text total is 7952 and the three subgroup counts are 4212, 1894 and 1846. Their sum is 7952, with no declared exclusions. The printed percentages 53.0, 23.8 and 23.2 correspond to derived values 52.97, 23.82 and 23.21, each within its one-decimal rounding interval.

Values are labelled as follows. The counts, the odds ratios and p-values as printed, the total n = 295, and the total n = 7952 are printed. The odds ratios, Fisher exact p-values, cell percentages, margins, subgroup sums and the derived Wald interval for the learning-outcome odds ratio are derived by me from the printed counts. No value was read from a figure image.

Two further derived observations were not counted as checks. The Wald 95% interval for the learning-outcome odds ratio, computed on the log scale from the same 2x2 counts, is 0.569 to 1.627, which rounds to the printed 0.57 to 1.63. The paper does not state its interval method, so this is an observation only. The Wald 95% interval for the future-use odds ratio is 1.012 to 2.94; no interval is printed for that pairing. Table 4 percentages (for example 84/295 = 28.47 and 107/295 = 36.27) also reproduce at one decimal.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a set of integer 2x2 counts. The printed percentages, odds ratios and Fisher p-values all derive from those counts without adjustment, so no counterfactual count was needed to reproduce them.

The kernel's tolerance for a percentage is half a unit in the last printed decimal, which is 0.05 points at one decimal. A printed percentage would flag only when the derived and printed values differ by more than 2 x 0.05, that is 0.1 points. The largest gap between a derived and a printed percentage in this paper is 0.04 points, so no percentage would flag under that rule.

Sensitivity is asymmetric across the checks. Changing one respondent's count in a cell shifts that cell's percentage by about 0.34 points (100 / 295), which is above the 0.1-point flag threshold. A single-count change would therefore be visible in the printed percentages. The future-use odds ratio sits 0.00005 above the lower bound of its rounding interval, so any change of one count in that table moves the odds ratio outside the printed interval. I checked all eight one-count moves (each cell up or down by one) and each yields a value other than 1.73 at two decimals. The learning-outcome p-value of 0.894 is far from the 0.05 decision boundary.

## Falsification Checks & Alternative Explanations

The only methods statement for the tests in Table 5 is the footnote naming the Fisher exact test. Both printed p-values match the two-sided Fisher exact variant. The kernel also computes chi-square variants and accepts a match to any of them, so the reproduction does not depend on which test the authors ran.

For the subgroup totals, the text labels 4212, 1894 and 1846 as students, while the same section reports 4833 individual students. The three subgroup counts sum to 7952, the visit total, and do not sum to 4833. The visit reading is therefore the one that reconciles, and it is the reading used here.

The Table 5 rows and columns reconcile to Table 4. The discomfort-yes subtotal of 107 matches the printed Table 4 count. The learning-outcome subtotals of 211 and 84 match the Table 4 yes and no counts for the question on improved learning. The future-use subtotals of 202 and 93 match the Table 4 counts for the future-use question. Row whole-duplication was checked and none was found. The precheck reported no cloned tuples.

Two text statements were not counted as discrepancies in the checks. The first is the total cost. The text gives AU$ 191 145 for set-up plus 2.5 years of operations. The printed Table 1 total of AU$ 117 540 and the printed Table 2 total of AU$ 29 550 give 117,540 + 2.5 x 29,550 = 191,415, a difference of 270. The second is the phrase "a 250% increase in individual students taught". The printed individual-student counts are 658 in S2 2017 and 1674 in S2 2019, a ratio of 2.54. That ratio corresponds to a 154% increase, or to 254% of the baseline, so the wording is ambiguous.

## Limitations & Scope of Verdict

The verdict covers the printed contents of Tables 1, 2, 4 and 5, the test statistics printed in Table 5, and the faculty subgroup totals stated in the results. Three checks were substantive. The REPRODUCED_CLEAN verdict is limited to those three checks and does not extend to the rest of the article.

Not audited: the survey instrument in the supplementary material (Online Resource 1, one supplement file was detected by the precheck and was not retrieved), the qualitative quotations, the figures (Figures 2 and 3 were not used for any value), and the cost-per-visit arithmetic beyond the two checks described above. The Table 3 content listing has no printed statistic and was not checked. No value depends on a figure image.

The two text statements described under the falsification section are noted as discrepancies that were not counted. Neither changes any verified check. No inference about the authors' intent is drawn from them.
