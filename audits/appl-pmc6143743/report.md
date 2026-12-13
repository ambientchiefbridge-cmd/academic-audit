# Audit Report: Genome-Wide Association Study Reveals Genetic Link between Diarrhea-Associated Entamoeba histolytica Infection and Inflammatory Bowel Disease.

- Work ID: `appl-pmc6143743`
- Track: `applied-econ` (see the metadata discrepancy below)
- DOI: `10.1128/mbio.01668-18`
- PMCID: `PMC6143743`
- Journal: mBio

## Target Work & Canonical Source Anchors

- `pmc_pmc6143743` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6143743&retmode=xml` (SHA-256: `b3c2a66d1c915f86632c0de20a15d0be283ee9d849cb6b2a94618510417610e8`)

The target is a genome-wide association study of diarrhea-associated Entamoeba histolytica infection in infants in Dhaka, Bangladesh, published in 2018. It is a nested case-control design drawn from two birth cohorts, the Dhaka Birth Cohort (DBC) and the PROVIDE study, with a fixed-effect inverse-variance meta-analysis of the two. The article prints three tables. Table 1 compares cases and controls on height-for-age Z-score, exclusive breastfeeding days and sex, with DBC totals of 312 children (252 controls, 60 cases) and PROVIDE totals of 432 children (322 controls, 110 cases). Table 2 reports three genome-wide significant SNPs on chromosome 10 with DBC, PROVIDE and meta-analysis odds ratios, 95% confidence intervals and P values. Table 3 lists previously reported inflammatory bowel disease SNPs. The article has four figures. No figure image was read, and no value in this audit was taken from a figure.

Metadata discrepancy: the scaffolded bundle sets the track to `applied-econ` and the subfield to `Economics`, while the article is a human genetic association study. The bundle metadata was left as scaffolded. The review timeline fields are null in the scaffold and were not used.

## Audited Claims & Verbatim Quotes

Claim one is the methods statement in the abstract: "Meta-analyses under a fixed-effect inverse variance weighting model identified multiple variants in a region of chromosome 10 containing loci associated with symptomatic E. histolytica infection." This sentence is the methods anchor for the three arithmetic checks.

Claim two is the meta-analysis column of Table 2. The verbatim row fragments used as source locators are "2.45 [1.83, 3.29] 6.05 × 10 -9 0.95" for rs58000832, "2.36 [1.76, 3.18] 3.89 × 10 -8 0.62" for rs58994923, and "2.24 [1.67, 3.02] 9.64 × 10 -8 0.87" for rs2148483. Each row was located with `desk.py quote` and the locators are in `proof.json`.

Claim three is the abstract sentence "each additional risk allele of rs58000832 conferred 2.42 increased odds of a diarrhea-associated E. histolytica infection." This sentence was not used as a check input because no registered check type compares an abstract value with a table value. It is reported in the discrepancy section below.

## Deterministic Forensic Verification

Three checks were run in the `log_ratio_ci_midpoint` mode of `table_ratio_and_subgroup`. For each SNP, the printed odds ratio was compared with the geometric midpoint of the printed 95% interval, that is the exponential of the mean of the log of the two endpoints. Because the odds ratio and both endpoints are printed to two decimal places, I also computed the range of midpoints allowed by rounding each printed value by up to half a unit in the last place.

Printed values (from Table 2, meta-analysis columns):
- rs58000832: OR 2.45, 95% CI 1.83 to 3.29, P 6.05 × 10^-9.
- rs58994923: OR 2.36, 95% CI 1.76 to 3.18, P 3.89 × 10^-8.
- rs2148483: OR 2.24, 95% CI 1.67 to 3.02, P 9.64 × 10^-8.

Derived values (computed by me, not printed):
- rs58000832: geometric midpoint 2.4537, rounding range 2.4485 to 2.4589. The printed 2.45 is consistent with the interval.
- rs58994923: geometric midpoint 2.3658, rounding range 2.3605 to 2.3710. The printed 2.36 is consistent with the interval.
- rs2148483: geometric midpoint 2.2458, rounding range 2.2405 to 2.2510. The printed 2.24 is consistent with the interval.

All three checks are REPRODUCED_CLEAN. Each printed odds ratio lies inside the set of values allowed by its printed interval after rounding. Because each interval is printed at two decimals, only one two-decimal value fits each interval, and that value is the printed one.

I also derived a Wald z statistic and two-sided P value for each meta-analysis row from the printed interval, using a standard error of (ln upper minus ln lower) divided by 2 times 1.959964, and z equal to ln(OR) divided by that standard error. These are derived values. For rs2148483 the derived P value (about 9.5 × 10^-8, range 6.9 × 10^-8 to 1.3 × 10^-7) brackets the printed 9.64 × 10^-8. For rs58000832 and rs58994923 the derived P values do not bracket the printed values, as described under the falsification section. Those two P values were not counted as a check, because the registered `nhst` check needs a test statistic that the article prints, and Table 2 prints none.

Table 1 sex percentages can be turned into whole counts with the printed group sizes. For example, 56.35 percent of 252 is 142, and 56.67 percent of 60 is 34. Those counts were not tested with a contingency check, because the Methods section does not name the test behind the Table 1 P values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the arithmetic path from the printed interval to the midpoint and then to the printed point estimate. The counterfactual question for each check is which two-decimal odds ratio would have been consistent with the printed interval. For rs58000832 the only such value is 2.45, because the midpoint range 2.4485 to 2.4589 excludes 2.44 and 2.46. For rs58994923 the midpoint range 2.3605 to 2.3710 admits only 2.36, and for rs2148483 the range 2.2405 to 2.2510 admits only 2.24. These are derived sensitivity bounds. Within these windows the printed value is the only two-decimal candidate, so the answer does not depend on which rounding limit is taken.

The abstract value of 2.42 for rs58000832 lies outside the 2.4485 to 2.4589 midpoint range implied by the printed Table 2 interval. This is a derived comparison. It shows that the abstract number cannot be the meta-analysis midpoint of the printed interval, although it does not identify which document is correct.

The two P values that fail the derived Wald check are sensitive to the choice of variance estimator. Across the full rounding window of the printed interval, the derived P value for rs58000832 ranges from 1.5 × 10^-9 to 3.0 × 10^-9, compared with the printed 6.05 × 10^-9. For rs58994923 the derived range is 9.1 × 10^-9 to 1.76 × 10^-8, compared with the printed 3.89 × 10^-8. No rounding window of the printed numbers reaches the printed P values.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check carries the methods quote "Meta-analyses under a fixed-effect inverse variance weighting model identified multiple variants in a region of chromosome 10 containing loci associated with symptomatic E. histolytica infection." The stated method implies that the printed interval, the printed point estimate and the printed P value all come from one fixed-effect Wald-type calculation. Under that model the interval and P value should agree, and they do for rs2148483 but not for the other two SNPs.

Alternative explanations for the P value gap were considered. Rounding cannot explain it, because the full rounding window is shown above. A sample-size-weighted Z-score meta-analysis, which is a different method from inverse-variance weighting, could produce P values that are not implied by the printed interval. The article does not name such a method, so this is an explanation I cannot confirm from the printed text. A second possibility is that the table reports a P value from a different model version, such as the preprint cited in the Results (reference 16), or a different variance estimator than the one used for the interval. The preprint was not in the local cache, so no version comparison was run.

For the abstract value of 2.42, the same two explanations apply. The abstract may come from an earlier analysis, and I could not check that without the preprint.

The Table 1 P values were not tested because the Methods do not name the test. The Table 2 heterogeneity P values were not tested because the Q statistic inputs are not printed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the three arithmetic checks listed in `proof.json`. These checks establish that each printed meta-analysis odds ratio is consistent with its printed 95% interval. They do not establish that the meta-analysis P values are correct, and they do not test the genotype data, which are not in the bundle.

Not counted, and listed here for the reader: (1) the abstract gives 2.42 for rs58000832 while Table 2 gives 2.45; (2) the printed meta-analysis P values for rs58000832 and rs58994923 are about 2.9 and 3.1 times the Wald P values implied by the printed intervals, and the printed P value for rs2148483 is consistent with its interval; (3) the bundle track and subfield describe economics while the article is a genetic association study; (4) the Table 1 P values have no stated test; (5) the supplementary haplotype analysis, which the Methods reference through a figshare link, was not accessed, and the chi-squared enrichment test it describes reports no printed statistics.

No figure was read for any value, so every number in this report is either printed in the article's tables or derived from those printed numbers by the arithmetic described above. Rounding ranges are reported as computed bounds, not asserted results. The verdict is limited to the printed tables and abstract text available in the cached JATS XML on the audit date.
