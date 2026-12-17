# Audit Report: Behavioral moderators of In-utero superstorm sandy exposure and fronto-limbic cortical development, potential role of adaptiveness in clinical intervention strategies, a pilot study

- Work ID: `psyc-pmc12312225`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyt.2025.1481347`
- PMCID: `PMC12312225`
- Journal: Frontiers in psychiatry (2025)

## Target Work & Canonical Source Anchors

- `pmc_pmc12312225` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12312225&retmode=xml` (SHA-256: `09259f5a63457e48363ff491d54fb3b8c3d453417e439582ff1e849d90822509`)

The target is a pilot study of 30 children. Nine were exposed in utero to Superstorm Sandy and 21 were not. Parents completed the BASC-2 at about age 5, and brain MRI was obtained at about age 8. The paper prints three tables and reports three figures, which were not read in this run. Table 1 gives demographic and exposure-group characteristics with group means, SDs, counts, percentages, and test statistics. Table 2 gives Wald chi-square tests and adjusted p values for behavior and brain-volume outcomes. Table 3 gives interaction coefficients (B, SE, p) for behavioral phenotypes moderating exposure effects on brain volume.

The automated precheck counted three tables, three figures, one supplement, one funding group, and two test-statistic candidates, with zero flagged leads. Its retraction, external-scrutiny, fabrication, and correlation-matrix screens all returned zero. No NCT identifier is recorded.

Every value below is either printed (counts, means, SDs, statistics, p values, and B and SE values) or derived (recomputed sums, weighted means, percentages, chi-square and F p values, and rounding bounds). No figure image was read, so no value was taken from a figure.

## Audited Claims & Verbatim Quotes

The audit tested the printed Table 1 counts, percentages, and group means; the Table 1 test statistics; the Table 2 Wald chi-square tests for three outcomes; and the group sizes stated in the abstract. Source locators are attached to each sealed check in `proof.json`.

- Abstract and Table 1 header: the 9 exposed and 21 non-exposed children, which sum to the stated 30.
- Table 1, sex at birth: counts of 8 and 14 in the female row and 1 and 7 in the male row, with the printed X2(1) = 1.59, p = .21.
- Table 1, child age at MRI: total 8.50 with group means 6.64 (exposed) and 9.30 (not exposed), and F(1,28) = 18.04, p less than .001.
- Table 2, externalizing behavior (Wald 6.75, p = .009), left amygdala (Wald 10.19, p = .001), and left medial orbitofrontal cortex (Wald 6.02, p = .01).
- Abstract statement that the exposed group had enlarged bilateral amygdalae. The right amygdala row is discussed in the Falsification section.

## Deterministic Forensic Verification

Rows run: every printed subgroup count and percentage in Table 1 (60 percentage cells, all reproduced within 0.005 of the derived value); nine categorical chi-square tests in Table 1; five two-group F tests in Table 1; five subgroup mean conservation checks in Table 1; seven Wald rows in Table 2; and twelve Table 3 coefficient rows screened against rounding bounds. Rows sealed: seven. Substantive checks: seven, which exceeds the two-check minimum for REPRODUCED_CLEAN.

Sealed checks: chk-1 is a 2 x 2 contingency check on sex at birth (uncorrected Pearson, p = .21). chk-2 through chk-6 are raw-mean conservation checks for child age at MRI, child age at BASC-2, maternal parity, objective challenge, and maternal age. Each uses the printed exposed mean (n = 9), the printed not-exposed mean (n = 21), and the printed total mean (n = 30). The table_ratio_and_subgroup check applies a half-unit rounding bound to each printed mean and reproduces each printed total. Child age at MRI gives a weighted mean of 8.502 against the printed 8.50. Maternal age gives 25.915 against the printed 25.91; the printed means' rounding bounds allow weighted means from 25.910 to 25.920, so the printed total is reachable only at the lower end of that range. chk-7 is the F test for child age at MRI (F = 18.04, df 1 and 28, p below .001). The Table 2 Wald rows for externalizing behavior, left amygdala, and left medial orbitofrontal cortex were recomputed and reproduce within printed precision, but they were not sealed: the degrees of freedom for a Wald test are not printed, and the implied df of 1 cannot be bound to a printed token, so no sealed check was written for them.

Sibling runs: the raw-mean conservation check was run on all five Table 1 mean variables, and every one reproduces. The covariate-adjusted Table 2 values were not used in any conservation check. The categorical chi-square tests in Table 1 were run on all nine variables, and all reproduce their printed p values at printed precision under the uncorrected Pearson statistic. The two-group F tests for the four non-MRI continuous variables also reproduce.

Table 2 Wald rows: six of seven rows reproduce at printed precision and are listed as recomputed, not sealed. The right amygdala row does not (see Falsification).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reconciliation path for the sealed checks: printed counts, means, statistics and p values are recomputed, rounding bounds are applied, and each result is compared with the printed value.

Sensitivity thresholds are derived from the kernel tolerance rule, under which a printed p value flags only when it differs from the recomputed value by more than twice the half-unit of its printed precision. The right amygdala row is the only Table 2 row outside that tolerance. Its printed p of .00004 would require a Wald statistic near 17.0, while the printed 13.62 gives .00022. The significance decision is unchanged, since both values are below .05.

Table 3 was screened by normal-reference rounding bounds, because degrees of freedom are not printed. Four rows fall outside the normal-reference bounds for their printed p values: externalizing by left amygdala (printed .13, bounds .437 to .649), externalizing by right amygdala (printed .18, bounds .475 to .739), internalizing by left amygdala (printed .19, bounds .475 to .739), and internalizing by left medial orbitofrontal cortex (printed .07, normal bounds .049 to .069, t(28) bounds .058 to .079). In the first three rows, the printed p is smaller than the normal-reference bounds; the bounds are the recomputed range from the printed B and SE rounding. Each row keeps its significance decision across the bounds. The internalizing by left medial orbitofrontal cortex row straddles .05 only under the normal reference, and the t(28) bounds keep it above .05.

## Falsification Checks & Alternative Explanations

The following discrepancies were seen and deliberately not counted as findings.

1. Table 2, right amygdala: printed Wald 13.62 with p .00004. Recomputed p is about .00022. The decision is unchanged, so the row is listed and not counted.
2. Table 1, maternal ethnicity: the counts (22 and 8 by 9 and 21), the 2 x 2 cells (8, 14, 1, 7), and the statistic X2(1) = 1.59, p = .21 are identical to the sex-at-birth row. This is a whole-row repeat that may be a copy-paste error. Under the runbook a repeated tuple with its test statistic is not a finding, so it is not counted. The sex row is sealed, and the ethnicity row is not sealed separately, to avoid counting the same statistic twice.
3. Table 1 and abstract, age at MRI: the abstract says MRI was at age 8. Table 1 prints mean ages of 6.64 for exposed and 9.30 for not-exposed children, with a total of 8.50. The printed means reconcile to the total, so the table is internally consistent. The single-age statement is nominal. Not counted.
4. Table 1, alcohol row: the expected count in the exposed cell is below 5. The printed p of .12 matches the uncorrected Pearson statistic (2.41), not Fisher's exact test (about .30). The alternative test is not named in the paper. Not counted.
5. Table 3, four rows outside normal-reference bounds: listed in the Sensitivity section. None changes a significance decision. Not counted.
6. Table 2 adjusted p column: the correction method is not named, so the adjusted values were not tested against Holm or Benjamini-Hochberg. This is an untested item, not a discrepancy.
7. Table 1, label typo: "Maternal Martial Status" is printed for marital status. Not counted.
8. Alternative explanations for REPRODUCED_CLEAN: the printed sums, means, and tests are consistent with one sample of 30 children split 9 and 21. The Table 2 statistics are covariate-adjusted model outputs, so only their chi-square-to-p conversion was recomputed, not the model itself.

## Limitations & Scope of Verdict

The verdict covers only the recomputable printed counts, percentages, means, the sealed F test, and the sealed contingency check. The Table 2 Wald conversions were recomputed but not sealed. Three figures were not read. The supplement counted by precheck was not opened. Table 2 values come from covariate-adjusted models, so they were not reproduced from the printed means. Table 3 coefficients were screened but not sealed, because the degrees of freedom are not printed and the B-to-SE-to-p relation cannot be tested exactly without them. No raw MRI or behavioral data were available.

The sealed checks are internal-consistency checks on printed values. They do not test the sample design, the BASC-2 scoring, the MRI processing pipeline, the choice of covariates, or the interpretation of the interaction effects. A clean result does not confirm or refute the moderation conclusions.

The verdict is REPRODUCED_CLEAN on seven substantive checks. The discrepancies in the Falsification section are reported under the runbook's non-finding rules. The classification of the maternal-ethnicity row as a copy-paste candidate, and the treatment of the Table 3 rows, are judgment calls that the reader may wish to review.
