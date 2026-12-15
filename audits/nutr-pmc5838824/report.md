# Audit Report: Genome-Wide Association Study of Serum 25-Hydroxyvitamin D in US Women.

- Work ID: `nutr-pmc5838824`
- Track: `nutrition-epi`
- DOI: `10.3389/fgene.2018.00067`
- PMCID: `PMC5838824`
- Journal: Frontiers in genetics

## Target Work & Canonical Source Anchors

- `pmc_pmc5838824` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5838824&retmode=xml` (SHA-256: `dcc25d23cc2dd41aec4d6d0879737ca2a18f9b131c350ada8c280cbd3f309fbd`)

The paper reports a genome-wide association study of serum 25-hydroxyvitamin D in women from the Sister Study. The primary analyses use baseline 25(OH)D measurements from a randomly selected sub-cohort (n = 1,829), with a second blood draw 3 to 10 years later in a follow-up set of breast cancer cases and non-cases. The JATS source contains three tables: Table 1 (sample description), Table 2 (SNPs with p < 5 x 10^-8 in the sub-cohort, with pooled-sample estimates), and Table 3 (haplotype analysis). The source contains three figures, including the Manhattan and quantile-quantile plots; no figure values were used in this audit.

## Audited Claims & Verbatim Quotes

Table 1 prints a count and a whole-number percentage for each race and ethnicity category in four columns: the sub-cohort (n = 1,829), baseline cases (n = 1,534), second-draw non-cases (n = 780), and second-draw cases (n = 811). The table footnotes state that the 67 sub-cohort women who later developed breast cancer are included in the sub-cohort column, that cases selected into the sub-cohort are excluded from the baseline cases column, and that one case is missing race/ethnicity. The verbatim table text used as the source locator for all four checks is: "Sub-cohort ( n = 1,829) b Cases ( n = 1,534) c , d Non-cases ( n = 780) Cases ( n = 811) d". The methods sentence used for the falsification field is: "Primary analyses used the baseline 25(OH)D measurements from the randomly selected sub-cohort."

Text and table agree on the single-SNP p-values cited in the Results. The text gives rs4588 at p = 6.8 x 10^-23 and rs117913124 at p = 1.3 x 10^-10 in the sub-cohort, matching the sub-cohort column of Table 2. This agreement was read from the source and is not counted as a check.

## Deterministic Forensic Verification

Rows run in total: 4 Table 1 denominator reconciliations (sealed), 32 Table 2 pooled-sample rows (analysed outside the kernel, not sealed), and 4 Table 3 frequency columns (summed, not sealed). Rows sealed: 4. Each Table 1 reconciliation covers four printed race/ethnicity counts and the four printed percentages. Each reconciliation was run as a `supplement_conservation` denominator check with the declared missing or excluded count from the footnotes.

Printed values: the four counts and the printed n in each column, and the printed whole-number percentages.

Derived values: the column sums and the recomputed percentages. Sub-cohort: 1576 + 134 + 81 + 38 = 1829, with percentages 86.17, 7.33, 4.43 and 2.08. Baseline cases: 1307 + 120 + 59 + 47 = 1533, which is one below n = 1,534; footnote d accounts for the one missing case, so the gap is zero after the declared count. Recomputed percentages on 1533 are 85.26, 7.83, 3.85 and 3.07. Non-cases: 693 + 46 + 27 + 14 = 780, with percentages 88.85, 5.90, 3.46 and 1.79. Second-draw cases: 722 + 38 + 27 + 23 = 810, one below n = 811; footnote d is attached to this column header and accounts for the one missing case. Recomputed percentages on 810 are 89.14, 4.69, 3.33 and 2.84.

Rounding bounds: each printed whole-number percentage lies within 0.5 of the recomputed value in all 16 category cells (4 columns x 4 categories). The cell with the largest deviation from its printed integer is the non-cases Hispanic cell, where the recomputed 3.46 is printed as 3 (deviation 0.46); no cell reaches the 0.5 bound.

Values read off a figure image: none.

Table 2 (pooled sample, 32 SNP rows) was examined but not sealed. For each row, the two-sided Wald p-value implied by the printed beta and 95% CI was computed with the standard error taken from the CI width (width / 3.92), and the bounds were taken over one-decimal rounding of beta and of both CI limits (plus or minus 0.05 each). Every one of the 32 printed pooled p-values falls inside its rounding-bounded range. Example: rs4588-A has printed beta -3.5 (-4.1, -3.0) and printed p = 4.5 x 10^-38, within a bounded range of 5.1 x 10^-44 to 1.9 x 10^-29; the point estimate from the printed values is 1.05 x 10^-35. The range for rs117913124-A is 1.7 x 10^-11 to 6.2 x 10^-10 against printed p = 1.2 x 10^-10. These checks are not sealed because the kernel regression_consistency check tests CI-SE algebra only, and an SE derived from the same CI would make that test circular; without a printed t statistic or SE, the p-value comparison is not a kernel-supported check.

Table 3 haplotype frequencies were summed as a consistency read, four columns in total. Non-Hispanic white frequencies sum to 0.99 for chromosome 4 (8 entries) and 1.00 for chromosome 11 (8 entries). African-American frequencies sum to 1.00 for chromosome 4 (10 entries) and 1.02 for chromosome 11 (5 entries). Allowing the maximum rounding deviation for each column (0.04, 0.04, 0.05 and 0.025), every sum is consistent with a true total of 1.00. These sums are not counted and are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The four sealed checks would change verdict only if a column's recomputed count sum differed from its printed n by more than the declared missing count. For the sub-cohort and non-cases columns, the declared missing count is zero and the sums equal n exactly, so no change in the verdict follows from rounding. For the two case columns, the one-case gap is equal to the footnote-declared missing count, so a gap of two or more would fail the reconciliation regardless of the declared missing count. No such gap is present.

The Table 2 rounding-bounded analysis is the only place where a rounding interval could alter a conclusion. Its bounds were derived from the one-decimal printed values; none of the 32 printed pooled p-values falls outside its bounds, so no row would be flagged under the bounded analysis. The point estimate for rs4588-A (1.05 x 10^-35) lies above the printed p (4.5 x 10^-38) but inside the bounds, so the rounding of beta and the CI limits accounts for the difference.

Discrepancies seen and not counted: none of the four Table 1 reconciliations is flagged. The case-column gaps of one are not counted as anomalies because footnote d declares the missing case in both columns. The Table 2 point-estimate offsets are rounding-explained and are not counted.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the one-case gaps in the two case columns could reflect a typo rather than a missing value. The footnote declares a missing case, and the gap matches that declaration in both columns, so the typo explanation is not needed to account for the gap.

Alternative explanation two: the percentages could be computed on a different denominator. The percentages reproduce on the observed sums (1533 and 810) and also on the printed n values (1534 and 811) at whole-number rounding. Both denominators give the same printed integer in every cell, so the choice of denominator does not change any reconciliation.

Alternative explanation three: the sub-cohort column could be inflated by the 67 breast cancer cases the footnote describes. Footnote b states that the sub-cohort includes these 67 women, which is the disclosed design. The sub-cohort sum of 1829 matches its printed n without any further adjustment, so the disclosed inclusion does not create an unexplained gap.

No retraction, registry, supplement, or code check was run for this paper beyond the precheck output; the precheck reported zero retracted references and zero trial identifiers.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers only the four Table 1 denominator reconciliations. These checks test arithmetic conservation of printed counts and whole-number percentages. They do not test the association estimates, the p-values, the genotype quality control, or the population stratification statistic (lambda = 1.007), none of which was recomputed as a sealed check.

The supplementary data and the individual-level Sister Study data were not available, so the Table 2 and Table 3 estimates could be checked only for internal consistency within rounding bounds. Those bounded checks are reported above and are not counted toward the verdict. The sub-cohort means of age and 25(OH)D were not recomputable from the printed mean and standard deviation alone and were not checked.

Figure values, including the Manhattan and quantile-quantile plots, were not read and no value from a figure image is used in this report. The precheck found 53 reference DOIs in the source; citation resolution was not completed because the citation service returned HTTP 429 during precheck.
