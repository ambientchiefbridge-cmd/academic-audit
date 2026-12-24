# Audit Report: Cross-sectional comparison of sociodemographic and tobacco use characteristics of U.S. adults who regularly use leading electronic nicotine delivery system (ENDS) products.

- Work ID: `psyc-pmc12699319`
- Track: `psych-behavior`
- DOI: `10.18332/tid/209827`
- PMCID: `PMC12699319`
- Journal: Tobacco induced diseases

## Target Work & Canonical Source Anchors

- `pmc_pmc12699319` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12699319&retmode=xml` (SHA-256: `a695992b5bef4655ccab02cb8609bea6de54e7af2448070cea50a255929a7c05`)

The study is a 2022 to 2023 cross-sectional survey of U.S. adults who regularly used Juul or Vuse Alto. The analytic sample is N=503: Juul N=224 and Vuse Alto N=279. Four tables in the JATS source carry the counts, percentages, and p-values used here: Table 1 (participant characteristics, N=503), Table 2 (cigarette dependence and quit attempts among current smokers, N=187), Table 3 (use patterns, N=503, with row-level subsets of 502, 500 and 221), and Table 4 (harm perceptions and reasons for use, N=187). Every value audited here is printed in those tables. No figure image was used, so no value was read off a figure. Precheck reported no t, F, chi-square or z statistics in the running text (nhst_scanned=0), so the table contents were opened and reviewed before any check was drafted. Precheck reported zero retracted references and zero external checks.

## Audited Claims & Verbatim Quotes

The audited claims are the printed category counts, the printed row totals, the printed percentages that follow from them, and the printed omnibus p-value for each categorical block (14 blocks). Nine group-mean rows were also audited for weighted-mean conservation against their printed subgroup means and printed total.

The paper's footnote states that the bold p-values come from chi-squared tests of association, or from Fisher's two-sided exact test for binary variables. The methods section states the same split. Each block was therefore tested with the test its variable type calls for: Fisher's exact test for two-category variables (age, education, sexual orientation, distress, flavor, concurrent use) and uncorrected chi-squared for multi-category variables. The two methods quotes used are "chi-squared tests (Fisher's two-sided exact test for binary variables) were used for proportions" (methods section) and "ANOVAs conducted for means" (methods section). The first anchors each contingency row; the second anchors each mean row. The Table 1 age row, quoted with `desk.py quote`, reads "Age (years) <0.001" and carries the printed p-value 0.001 as its anchored token.

## Deterministic Forensic Verification

Row counts: 23 rows were run and 23 were sealed. Fourteen rows are `contingency` checks, one per categorical block. Nine rows are `table_ratio_and_subgroup` checks in the `subgroup_weighted_mean_conservation` mode, one per raw group-mean row. All 23 returned REPRODUCED_CLEAN and the bundle was accepted by the seal gate. Each contingency row carries every printed row total, every printed count and its printed p-value as bound inputs.

Contingency rows, with the test used, the printed p-value, and the value the kernel computed for that test:

| Row | Block | Test used | Printed p | Kernel value | Result |
| --- | --- | --- | --- | --- | --- |
| chk-t1-age | Table 1, age (2 categories) | Fisher | <0.001 | 0.00029 | clean |
| chk-t1-gender | Table 1, gender (3 categories) | chi-squared | 0.25 | 0.25396 | clean |
| chk-t1-race | Table 1, race/ethnicity (4 categories), N=502 | chi-squared | 0.018 | 0.01839 | clean |
| chk-t1-education | Table 1, education (2 categories) | Fisher | <0.001 | 8e-08 | clean |
| chk-t1-sexual-orientation | Table 1, sexual orientation (2 categories), N=502 | Fisher | 0.023 | 0.02270 | clean |
| chk-t1-distress | Table 1, distress (2 categories), N=499 | Fisher | 0.38 | 0.37693 | clean |
| chk-t1-cigarette-smoking | Table 1, cigarette smoking status (4 categories) | chi-squared | 0.008 | 0.00821 | clean |
| chk-t2-quit-efficacy | Table 2, quitting efficacy (4 categories), N=187 | chi-squared | 0.29 | 0.29052 | clean |
| chk-t3-first-use | Table 3, time since first use (4 categories), N=502 | chi-squared | <0.001 | 1.2e-06 | clean |
| chk-t3-nicotine | Table 3, nicotine content (4 categories), N=500 | chi-squared | 0.010 | 0.01044 | clean |
| chk-t3-flavor | Table 3, flavor (2 categories) | Fisher | 0.010 | 0.01001 | clean |
| chk-t3-concurrent | Table 3, concurrent ENDS use (2 categories) | Fisher | 0.93 | 0.92854 | clean |
| chk-t3-places-smoke | Table 3, use where smoking is prohibited (4 categories), N=221 | chi-squared | 0.029 | 0.02927 | clean |
| chk-t4-perceived-harm | Table 4, perceived comparative harm (6 categories), N=187 | chi-squared | 0.33 | 0.32988 | clean |

Mean rows, with subgroup Ns (Juul, Vuse Alto), the implied weighted mean derived by hand from the printed subgroup means, and the printed total:

| Row | Subgroup Ns | Implied weighted mean | Printed total | Gap | Result |
| --- | --- | --- | --- | --- | --- |
| chk-t2-cig-dependence | 97, 90 | 11.852 | 11.9 | 0.048 | clean |
| chk-t2-readiness-to-quit | 97, 90 | 6.085 | 6.1 | 0.015 | clean |
| chk-t3-days-per-month | 224, 279 | 28.199 | 28.2 | 0.001 | clean |
| chk-t3-volume-ml | 224, 279 | 5.309 | 5.3 | 0.009 | clean |
| chk-t4-affordable | 95, 90 | 1.216 | 1.22 | 0.004 | clean |
| chk-t4-places-allowed | 96, 90 | 1.652 | 1.65 | 0.002 | clean |
| chk-t4-less-harmful-self | 97, 88 | 1.358 | 1.36 | 0.002 | clean |
| chk-t4-less-harmful-others | 97, 90 | 1.496 | 1.50 | 0.004 | clean |
| chk-t4-help-quit | 96, 89 | 1.468 | 1.46 | 0.008 | clean |

The kernel tolerance is 0.10 for a one-decimal mean and 0.01 for a two-decimal mean. Under that tolerance every mean row passes. The one-decimal rows are coarse tests, because a tolerance of 0.10 is wide relative to the values being compared.

Rows near a threshold, listed so that they can be checked by someone else:

- chk-t1-sexual-orientation: the Fisher value 0.02270 rounds to 0.023. It sits 0.0002 above the 0.0225 rounding edge.
- chk-t3-flavor: the Fisher value 0.01001 rounds to 0.010. It sits 0.0005 above the 0.0095 rounding edge.
- chk-t1-distress: the Fisher value 0.37693 rounds to 0.38. It sits 0.0019 above the 0.375 rounding edge.
- chk-t2-cig-dependence: the implied weighted mean 11.852 sits 0.002 above the lower edge 11.85 of the interval that rounds to 11.9.

Subgroup percentages whose column denominator is not printed were not sealed. These are the Juul column for race (implied N 223), distress (implied N 220) and time since first use (implied N 223); the Vuse Alto column for sexual orientation (implied N 278) and nicotine content (implied N 276); and both columns for the past-30-day use table (implied Juul N 115 and Vuse Alto N 106). Each reduced denominator is explained by the printed row-level N, and the printed percentages reproduce against it by hand. A separate exploratory run with those implied denominators also reproduced every one of them. They were left out of the sealed params because the binding gate requires every denominator to be a printed token, and these denominators are not printed. The total-column percentages and all printed column percentages with printed denominators were sealed.

Sibling rule: all nine mean rows were run, including every sibling row in Table 2, Table 3 and Table 4. No sibling failed.

Rows not run as kernel checks: the binary Table 2 row "Past year serious cigarette quit attempt" (54.0% overall, 101 of 187), and the Table 4 binary row "Using Juul/Alto to quit" (74.1%, 240 of 324). The first row's printed counts reproduce by hand: 48/97 = 49.5%, 53/90 = 58.9%, 101/187 = 54.0%. For the Table 4 row, 101/148 = 68.2%, 139/176 = 79.0% and 240/324 = 74.1%, but the 148 and 176 denominators are implied and not printed, so that row was not used as a check. Odds ratios with confidence intervals, bootstrapped proportion intervals, and the Brown-Forsythe mean-difference tests were not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the set of printed counts. Each count is linked to its printed percentage, its block total, and its printed p-value. If one count in a Juul or Vuse Alto column were changed, its percentage would move. One Juul count out of 224 moves that percentage by 0.45 points, and one Vuse Alto count out of 279 moves it by 0.36 points. A row flags only when the derived and printed values differ by more than 0.10 points, which is two half-units at one decimal. A one-count change of this size would therefore be flagged in a sealed percentage. The sealed percentages reproduce within that threshold for every row in the sealed set.

For the nine means, a one-decimal printed mean flags only if the implied weighted mean and the printed total differ by more than 0.10. A two-decimal mean flags above 0.01. The largest gap observed is 0.048, for the Table 2 dependence row, which is below the one-decimal threshold. No value in this report was read off a figure image. Every number in this section is either printed in the source or derived from printed values by the arithmetic shown above.

## Falsification Checks & Alternative Explanations

The paper states which test applies to which variable type, and the sealed contingency rows use that test. Two-category blocks use Fisher's exact test, and the printed p-values match it. Multi-category blocks use uncorrected chi-squared, and their printed p-values match that test as well. The same two-category blocks do not match the uncorrected or Yates chi-squared variants at the printed precision. For example, the flavor block gives 0.00912 uncorrected and 0.01189 with Yates, against the printed 0.010, and the distress block gives 0.34235 uncorrected and 0.40150 with Yates, against the printed 0.38. So the stated test is the one that reproduces, and no alternative test was needed to explain a printed value.

A second alternative is a denominator other than the printed one. Every sealed percentage uses a printed denominator. Every unprinted subgroup denominator is explained by a printed row N, as described above, so no denominator was inferred from the same sum it was meant to test.

A third alternative is that the group means were adjusted or weighted. The methods section states unadjusted odds ratios and ANOVAs for means, and the text states no weighting. The mean rows were therefore treated as raw means. The paper's bootstrapped intervals for proportions were not recomputed and were not used in any sealed check.

No multiplicity correction is stated for the comparisons across the four tables. The printed p-values are used as printed, and no adjustment was applied in either direction.

## Limitations & Scope of Verdict

The verdict covers the 23 rows listed above, drawn from the four tables of the JATS source. It does not cover the running text, the odds ratios, the bootstrapped confidence intervals, the Brown-Forsythe mean-difference tests, or the supplementary Table S1, which is listed in the PMC manifest but was not retrieved. No raw survey data were available, so no check could test whether the printed counts came from the survey itself. The verdict REPRODUCED_CLEAN means that the sealed printed counts, row totals, percentages, and omnibus p-values are arithmetically consistent with one another. It does not assess the study's design, sampling, measurement, or interpretation.
