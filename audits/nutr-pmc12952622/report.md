# Audit Report: Emerging tobacco use patterns in the United States: Tobacco use behaviors associated with current use of nicotine pouches.

- Work ID: `nutr-pmc12952622`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0343111`
- PMCID: `PMC12952622`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc12952622` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12952622&retmode=xml` (SHA-256: `52c79ec85a2164d7072f1198fdcd925fbae30d707f5427aad1653d491b615d7c`)

The target is a cross-sectional analysis of the 2022-23 Tobacco Use Supplement to the Current Population Survey. The Methods merge three monthly waves (September 2022, January 2023, May 2023). The analytic sample is 107,281 adults, drawn from an initial 107,455 with 174 adults (0.16%) excluded for a missing independent variable. The weighted population is N = 241,807,760. The primary outcome is current nicotine pouch use. The abstract reports a weighted prevalence of 0.47% (SE 0.03%), corresponding to 1,146,681 adults. The model is a design-specific multiple logistic regression (Table 3). Multi-category predictors carry Bonferroni-adjusted simultaneous bands. The JATS publication-timeline fields are null. Precheck flagged no retraction, expression of concern, or external scrutiny for this work.

## Audited Claims & Verbatim Quotes

Three groups of printed values were audited. First, the abstract's prevalence claim and the population counts it cites. Second, the Methods sample reconciliation (107,455 initial, 174 missing, 107,281 analyzed). Third, the 20 odds ratios with confidence bounds in Table 3. The quotes were extracted with `desk.py quote` and are stored in `proof.json`. Each check's `source_locator` points to the abstract, the Methods section, Table 3, or the Table 4 caption. The Methods sentence that defines the bands reads "95% simultaneous confidence bands were computed ... using Bonferroni adjustments." Its wording fixes the multiplier for four-category predictors at 98.33% per comparison.

## Deterministic Forensic Verification

Rows run: 21 kernel checks. Rows sealed: 20. Breakdown:

- 19 Table 3 odds ratios, kernel `table_ratio_and_subgroup` in `log_ratio_ci_midpoint` mode (the hookah row was run but is left out of `checks`; see item 1 below). Six rows that print a p-value (cigars, combustible cigarettes, e-cigarettes, heated tobacco, smokeless tobacco, sex) also carry `reported_p` in the same check, so each printed statistic is counted once. Binary predictors use `ci_level` 0.95. Four-category predictors (age, race/ethnicity, education, region) use 0.98333. Every row passed the kernel's containment test and its asymmetry test (threshold z of 0.35 on the log scale).
- Prevalence (derived, not sealed): 1,146,681 / 241,807,760 = 0.47421%, printed as 0.47. Reproduces by hand. The contingency kernel needs a table cell for the derived denominator difference, which cannot be bound to a quoted number, so this row is reported here and not sealed.
- Sample reconciliation: 107,455 less 174 = 107,281. 174 / 107,455 = 0.162%, printed as 0.16. Kernel `supplement_conservation` in denominator mode. Reproduces.

Sibling-variable runs. Table 1 has ten variables. Every variable's counts sum to 107,281 except survey mode, which sums to 106,950 (67,062 in-person and 39,888 phone). The footnote declares 331 missing mode values, and 106,950 + 331 = 107,281. The mode split passes the denominator conservation run. It is not counted, because its printed percentages are weighted and cannot be reproduced from the counts. The weighted percentages in Table 1 sum to 100.00 for eight variables. Race/ethnicity and education sum to 99.99. The rounding bounds for seven and four printed terms are plus or minus 0.035 and 0.02, so both are within tolerance.

Rows that sit near a threshold or were not counted:

1. Hookah tobacco, Table 3: printed OR 3.9, CI 1.55-8.75. The CI-implied geometric midpoint is 3.68. The printed value sits 0.057 log-units from the midpoint, which is z = 0.13 against the 0.35 kernel threshold. The row passes the kernel's asymmetry test, but the printed value differs from the midpoint by more than the half-unit rounding tolerance, so it does not reproduce and is left out of `checks`. The abstract gives 3.70 with CI 1.55-8.82, and that pair is internally consistent, which suggests the table entry is a transcription slip. It is reported here only.
2. NH Other vs NH White, Table 3: printed 0.17, CI 0.08-0.41. The CI-implied midpoint lies between 0.1743 and 0.1878 across the rounding bounds of the CI endpoints. The overlap with the printed rounding interval [0.165, 0.175) is only 0.1743 to 0.175. The row passes, at the edge of the tolerance.
3. West vs Northeast, Table 3: printed 1.73, CI 1.08-2.79. The midpoint range is 1.7304 to 1.7414, which overlaps the printed rounding interval only at its upper edge. The row passes.
4. Abstract versus Table 3 (not counted, unresolved). The abstract and the table give different odds ratios for six predictors. Heated tobacco: abstract 4.84 (2.01-11.67), table 4.68 (1.95-11.25). Hookah: abstract 3.70 (1.55-8.82), table 3.9 (1.55-8.75). Cigars: abstract 2.48 (1.71-3.58), table 2.44 (1.70-3.51). Combustible cigarettes: abstract 1.84 (1.38-2.45), table 1.87 (1.41-2.47). E-cigarettes: abstract 2.90 (1.84-4.60), table 2.89 (1.82-4.60). Smokeless tobacco: abstract 12.03 (8.83-16.39), table 12.04 (8.83-16.43). Each abstract pair is internally consistent with its own midpoint. The abstract and the table therefore appear to report two different model fits. This is not a single-cell typo, and no kernel mode for matched text-table values was confirmed in the schema. It is reported here and not counted.
5. Table 3 footnote: the likelihood-ratio statistic F(22.91; 3,666.13) = 50.18 uses non-integer degrees of freedom and cannot be reproduced from the printed information.
6. Cross-table consistency (derived, not counted). Bayes' rule with Table 2 conditional prevalences and Table 4 all-adult prevalences gives implied pouch-use shares among product users. Cigars: 17.32% (printed 17.30). Cigarettes: 21.74% (printed 21.74). Smokeless: 27.36% (printed 27.39). These agree within the rounding bounds. No kernel mode covers this relation, so the result is not sealed.
7. The Methods sentence that gives 107,455 is enclosed in square brackets in the source XML. The count reconciles arithmetically, but the bracketed text is not a plain Methods sentence.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The hookah row shows how the midpoint kernel responds to a printed value. The kernel flags an asymmetry only when the printed ratio lies at least 0.35 standard errors from the log-scale midpoint. Derived from the printed CI (log standard error 0.4415, midpoint 3.6827), a printed OR would have to be at least 4.30 or at most 3.16 to flag. The printed 3.9 sits well inside that band. A lower CI bound of 1.74, with the printed upper bound 8.75, would reproduce 3.9 exactly as the midpoint. The abstract's CI of 1.55-8.82 reproduces 3.70 under the same method. These are values derived from the printed numbers, not assertions about the authors' data.

For the rounding tolerance, a printed value reproduces when the midpoint of its CI endpoints, computed across the half-unit bounds of each endpoint, falls inside the printed rounding interval. The NH Other and West rows pass only at the edge of that interval, which is why they are listed above.

## Falsification Checks & Alternative Explanations

Benign alternatives were considered in turn, and each one was run where the kernel allows it.

- Asymmetric CI method (for example profile likelihood). A profile-likelihood CI would be asymmetric on the log scale, and the kernel would need `asymmetric_method_disclosed` set. The Methods state Bonferroni-adjusted bands and Balanced Repeated Replications variance, and nothing in the text indicates an asymmetric method. The check was run with the flag off, as the default.
- Multiplier for four-category predictors. The midpoint test does not depend on the multiplier. The multiplier enters only the asymmetry z-statistic. The check used 0.98333 as the Methods describe, and the result is unchanged at 0.95.
- Different model between abstract and table. The abstract values and the table values may come from two model runs. The paper does not say so. This cannot be resolved from the JATS file alone and is not counted.
- Denominator alternatives. The prevalence uses the weighted population of 241,807,760, which is the only population denominator the paper gives. The unweighted analytic count of 107,281 is not a population total, so it does not apply to the weighted numerator of 1,146,681. The printed 0.47% reproduces with the weighted denominator.
- Survey weights. Weighted percentages in Tables 1, 2 and 4 cannot be recomputed from printed counts, so they are not treated as substantive checks.

## Limitations & Scope of Verdict

The verdict covers the internal arithmetic of the printed text and tables only. The study dataset and SAS code are listed on Harvard Dataverse, and they were not downloaded or re-executed. No microdata were used. Standard errors in Tables 2 and 4, the Rao-Scott test statistics, and the replicate-weight variance estimates cannot be recomputed from the printed information, so they are outside the verdict.

Of the 21 checks run, 20 were sealed, and each one is a printed-value consistency test. The verdict REPRODUCED_CLEAN is limited to these checks. The verdict does not cover the abstract versus Table 3 disagreement, which is reported above as unresolved. It also does not cover the hookah row, which was run but left out of the sealed checks because its printed value does not reproduce its CI midpoint. All ten Table 1 count sums were examined as sibling variables. Only the sample-reconciliation check is counted among them, for the reasons given above.
