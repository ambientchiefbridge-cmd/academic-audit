# Audit Report: Exploring the relationship between core stability and vertical jump in recreationally active male college students based on a suite of novel core stability assessments

- Work ID: `educ-pmc10845920`
- Track: `education-policy`
- DOI: `10.1016/j.heliyon.2024.e25236`
- PMCID: `PMC10845920`
- Journal: Heliyon

## Target Work & Canonical Source Anchors

- `pmc_pmc10845920` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10845920&retmode=xml` (SHA-256: `0ce231ab47e9e6ca9436d79a3d3c323f4b21d97c421ced2555de3844ebc9bb3f`)

The target study is a correlation study of 21 recreationally active male college students (Section 2.1; the abstract prints the word "Twenty-one"). It correlates three core-stability measures (the Eight-Level Prone Bridge and Five-Level Side Bridge in seconds, and Y Balance Test reaches and composite scores) with biomechanical variables of the countermovement jump (CMJ, Table 1) and the single countermovement jump (SCMJ, Table 2), both during the propulsive phase. Table 1 has 11 variable rows and Table 2 has 5, each with 10 printed columns, giving 160 printed Pearson r values. 38 of those values carry a star. Section 2.5 states that the Pearson correlation coefficient was used, that significance was set at p ≤ 0.05, and that SPSS 20.0 was used. No supplementary file was found in the cached source. The cached JATS XML is the only source used.

## Audited Claims & Verbatim Quotes

The sealed claim concerns one printed cell in Table 2. The row reads, in the cached XML: "F l e f t z ‾ （N） -0.11 -0.47* -0.51* -0.43 -0.44 -0.20 -0.12 -0.27 -0.30 -0.30". The YBT-UQ medial (M) reach value is -0.44 with no star. The footnote in the same table reads "1) *, p < 0.05; 2) **, p < 0.01". Section 2.5 reads "Statistical significance was set at p ≤ 0.05." The sample-size passage in Section 2.1 reads "After the screening process, 21 recreationally active male college students".

The Results text (Sections 3.1 and 3.2) lists the significant correlations for each reach column. Every r value quoted in that text matches the corresponding printed cell. The Section 3.2 list of significant Table 2 correlations for F left z names the PM and PL reaches only; it does not name the M reach.

## Deterministic Forensic Verification

Derived values were computed from the printed r values and n = 21 (df = 19) with a two-tailed Pearson t-test. Printed values are r, n, the stars and the footnote thresholds. Derived values are t and p. No value was read off a figure image.

Rows run: all 160 printed r values (11 rows in Table 1 and 5 rows in Table 2, 10 columns each) were recomputed. No starred cell is contradicted by recomputation at printed precision; the two-star value -0.55 is a boundary case listed below. One unstarred cell disagrees: Table 2, F left z, YBT-UQ M reach, r = -0.44. Its two-tailed p is 0.046 (t = -2.136), below the stated p ≤ 0.05 threshold. Its one-tailed p is 0.023. This is the only check sealed.

Near the threshold, four printed values cannot be given a verdict from two-decimal r values. They are Table 1, Overall YBT-LQ and SM reaches for ΔD left ankle y (both -0.43, unstarred); Table 2, Overall YBT-LQ for F left z (-0.43, unstarred); and Table 1, ΔF y prone bridge (-0.55, two stars). For r = -0.43 the rounding interval [-0.435, -0.425] gives two-tailed p from 0.049 to 0.055, so the star status depends on the unrounded value. For r = -0.55 the interval [-0.555, -0.545] gives p from 0.0090 to 0.0106, which straddles the two-star cutoff at p = 0.01 (critical |r| = 0.549). These four are listed and not sealed.

The remaining starred cells were also checked at the boundary. Table 1 PM reach for ΔD right ankle y (-0.54, one star) gives p between 0.0106 and 0.0125 across its rounding interval, so one star is correct and two stars would not be. Table 2 NT left ankle z (0.54, PL and Overall YBT-LQ) gives p between 0.0106 and 0.0125, consistent with one star. Table 2 ΔD left ankle y (0.59, two stars) gives p = 0.005 at printed precision.

Claims checked and not sealed. The abstract gives r ranges for the propulsive phase of "vertical jumps", which covers both jump types, so the endpoints were compared with the starred cells of Tables 1 and 2 together. The prone-bridge range (-0.62 to 0.52) matches Table 1 (-0.62) and Table 2 (0.52). The side-bridge range (-0.52 to 0.59) matches Table 1 (-0.52) and Table 2 (0.59). The YBT range (-0.54 to 0.54) matches Table 1 (-0.54) and Table 2 (0.54). All three ranges agree with the tables and were compared by reading, not through a kernel check. A fourth abstract statement, that no significant correlation was found with jumping height, cannot be checked: no jump-height row is printed in either table.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

With n = 21 and df = 19, the printed r = -0.44 gives a two-tailed p of 0.046. Across the printed rounding interval r in [-0.445, -0.435], the two-tailed p runs from 0.043 to 0.049, so the result holds at every value that rounds to -0.44. The one-tailed p is 0.023. The unstarred cell would be consistent with the footnote only if the sample were 20 or smaller (df = 18), and no such n is printed for these analyses. The critical |r| for p < 0.05 with df = 19 is 0.433, and -0.44 exceeds it.

## Falsification Checks & Alternative Explanations

Alternative 1, one-tailed test: the paper names no tail convention. The one-tailed p is 0.023, still below 0.05, so the unstarred cell disagrees with the stated rule under either convention.

Alternative 2, multiplicity correction: the paper names no correction, and the stated rule is p ≤ 0.05. Under a Bonferroni-type correction across the 10 columns of a row, the threshold would be 0.005, which needs |r| of about 0.59 at df = 19. Under that threshold, Table 2 PM reach for F left z at -0.47 (p = 0.032) and most other printed stars would lose their stars. The printed stars therefore follow uncorrected p ≤ 0.05, and this alternative does not explain the missing star.

Alternative 3, different sample size: a sample of 20 (df = 18) would make r = -0.44 unstarred (p = 0.052). The abstract and Section 2.1 print 21, and the paper describes no exclusion after screening.

Alternative 4, typesetting: the Section 3.2 text also omits the M reach from its list of significant Table 2 F left z correlations. The text and the table agree with each other and disagree with the footnote rule. The cached source does not show whether the star was dropped at analysis or at typesetting.

Alternative 5, rounding: the printed value is -0.44. For every value that rounds to -0.44, the two-tailed p is below 0.05, so rounding does not explain the cell.

## Limitations & Scope of Verdict

The verdict rests on the printed r values, the printed n, the footnote thresholds and the stated Pearson method. It does not rest on raw data, which are not in the cache. The three abstract range statements agree with the tables and carry no sealed check; the jumping-height null statement could not be tested. Four near-threshold printed values are listed without a verdict. The verdict concerns one star in Table 2 and does not address whether the correlations themselves are valid measures of core stability or jump performance.
