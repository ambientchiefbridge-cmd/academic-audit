# Audit report: nutr-pmc5743454

## Target Work & Canonical Source Anchors

The target is a 2017 Environmental Health Perspectives article (DOI 10.1289/ehp261, PMC5743454) on ambient PM2.5 exposure windows, maternal prepregnancy body mass index, and childhood overweight or obesity (COWO) in a Boston Medical Center birth cohort. The audit relies on the PubMed Central JATS full text cached for this run. Tables 1, 2 and 3 were read from their table-wrap elements, and the exclusion counts were read from the Results section text. Figure S1, the supplemental flow chart, was not available in the cache and was not read.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The main claims tested are the sample arithmetic in the abstract and Results, and the printed counts and percentages in Tables 1 to 3. The Results text states that of 2,891 children followed up, 1,446 were included, with six reasons for exclusion. Table 1 reports 832 children without COWO and 614 with COWO. Table 2 reports body mass index categories with COWO counts and percentages, together with PM2.5 quartile sizes for six exposure windows. Table 3 reports joint-effect percentages by body mass index and PM2.5 group. Each claim was anchored to a locator returned by the desk quote tool, and the verbatim quote for each check is stored in the proof file.

## Deterministic Forensic Verification

Twenty-eight checks were sealed: 26 reproduced (REPRODUCED_CLEAN) and two are findings. Sixteen of the reproducing checks recompute each printed percentage as a count divided by its printed denominator, rounded to one decimal place with half-up rounding. For example, the normal-weight COWO count in Table 2 is 218 of 657, which is 33.2 percent when derived, matching the printed value. The other ten confirm that subgroup counts sum exactly to the stated group size. The exclusion flow sums to 2,891, which equals 1,446 analysed plus 84, 630, 438, 73, 9 and 211 excluded, with no declared missing or excluded group. The Table 1 and Table 2 body mass index categories sum to 832 plus 614 and to 657 plus 434 plus 355, both equal to 1,446. Every sealed table block reproduced.

The two findings compare the Results text with Table 1. The text reads "The prevalence of COWO in 1,446 children in the study population was 42.46% (41.36% for boys and 43.57% for girls)". Table 1 gives 408 boys without COWO and 315 with COWO, so the rate for boys is 315 of 723, or 43.57 percent. Subtracting from the group totals leaves 424 girls without COWO and 299 with COWO, so the rate for girls is 299 of 723, or 41.36 percent. The two printed values are exactly the two computed values with the labels exchanged. The boys value was sealed. The girls value was computed by hand, because its counts are not printed and need more than one subtraction.

The text also states "Breastfeeding was practiced by 63.37% of the mothers". Table 1 gives 546 plus 380, or 926 of 1,446, which is 64.04 percent. This was sealed as the second finding.

Seven other text percentages reproduce from the tables: 42.46 (614 of 1,446), 54.56, 30.01 and 24.55 for maternal weight, 66.25 for African/African American, 28.49 for college or above, and 4.63 for gestational diabetes.

The eighteen crude p-values for the PM2.5 quartiles in Table 2 were recomputed by hand from the printed counts with a Wald test on the log risk ratio. All eighteen agree with the printed values to three decimals.

The Table 1 chi-squared p-values were also recomputed by hand. Those for body mass index, education, season, low birth weight, preterm birth and child sex reproduce. Seven do not: race/ethnicity (printed 0.523, computed 0.095), marital status (0.837, 0.590), smoking (0.792, 0.391), gestational diabetes (0.002, 0.031), birth in the United States (0.141, 0.051), parity (0.808, 0.618) and breastfeeding (0.104, 0.143). The text shows that at least one variable had more categories than Table 1 prints, since it reports other diabetes types separately. The categories used in each test are not stated, so these recomputations are not deterministic and were not sealed.

Printed values for the PM2.5 quartile sizes in each exposure window were compared with the 1,446 analysed. The preconception windows sum to 1,394, the first trimester to 1,413, the second trimester to 1,429 and the third trimester to 1,418. The cached text does not state a window-level missing count that would explain these gaps, so the gap is recorded in the examination inventory as inconclusive. The Methods say that quartiles were "determined separately for each pregnancy period from the distribution of individual participant exposures during that period", which allows a different n in each window. The Table 3 group sizes for the preconception window also sum to 1,394, so the smaller base is used consistently. The whole-pregnancy and first-two-years windows sum to 1,446 and were sealed.

## Counterfactual Mechanism & Sensitivity Analysis

Exchanging the words boys and girls in the Results sentence makes both printed rates reproduce to two decimals. For breastfeeding, no whole-number count over 1,446 gives 63.37 percent: 916 gives 63.35 and 917 gives 63.42. The printed value therefore needs a different base or a different count from the ones in Table 1.

If the printed window-level quartile sizes were correct, a window with fewer than 1,446 children would imply that some children lacked an exposure value in that window. The Methods describe missing covariates as a separate category, which concerns covariates rather than the exposure quartiles, so the Methods text does not resolve the gap. Under this reading the headline conclusions are unaffected, because the sealed checks concern descriptive counts and the risk-ratio estimates depend on the adjusted model, which cannot be rebuilt from printed values. The headline finding impact is recorded as does not affect the headline, with the caveat that the window-level gap remains unresolved from the cached text.

## Falsification Checks & Alternative Explanations

Each sealed check could in principle have failed. Two text percentages did fail. For the boys rate, missing data was considered: Table 1 gives no missing value for child sex, and its boys percentages reproduce on the full groups of 832 and 614. For breastfeeding, missing answers would shrink the denominator and raise the share, so they do not explain a printed value below 64.04 percent. A narrower definition of breastfeeding in the text is possible, but the paper does not state one. The alternative explanation for the window-level gap is a missing-exposure count that appears in the full text or the supplement but not in the cached tables. Confirming that would require the full supplement, which was not available. Risk ratios and confidence intervals in Table 2 and Table 3 were not recomputed, because the printed values do not include standard errors and the adjusted models cannot be reproduced from counts alone. The untested risk-ratio claims are listed in the examination inventory with that reason.

## Limitations & Scope of Verdict

The verdict covers only the checks sealed in this run. It does not assess the causal interpretation, the choice of covariates, the modified Poisson estimates, or the MOVER interval for the joint effect. The quartile windows could not be reconciled with the analysed sample from the cached text. The supplemental flow chart was not read, so the exclusion categories are verified only as printed in the Results text. Any resolution of the window-level gap would need the full supplement or the authors' missing-data counts. The verdict is FINDING_CONFIRMED on two descriptive percentages in the Results text. Neither one enters the risk estimates.
