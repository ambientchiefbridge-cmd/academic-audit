# Audit Report: A description of classroom help networks, individual network position, and their associations with academic achievement

- Work ID: `educ-pmc6300215`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0208173`
- PMCID: `PMC6300215`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The audited paper reports help networks among adolescents in 54 classrooms of one Dutch school, drawn from the SNARE project, with 1,144 students enrolled at the start of the sample. It relates four classroom network indices (density, proportion of isolates, segmentation and inequality) and three individual indices (number of helpers, isolation and centrality) to academic achievement, measured as the average of grades in Dutch, English and mathematics. The canonical source is the PMC JATS XML, source `pmc_pmc6300215` (`jats_xml`, SHA-256 `8cf5322aa0d23470b74983229143f1f673bf90db6c34f3a3bd8cce96d7387658`). The cached text contains the abstract, two tables and three figure references. The figures are not included as images, so nothing was read from them; the text describes the scatterplot and sociograms only in words.

Table 1 gives means, standard deviations, ranges, sample sizes and bivariate correlations. Its sample sizes are 54 classrooms for the classroom indices, 1,127 students for achievement and the isolation row, and 1,074 students for the number of helpers and centrality. Table 2 gives multilevel coefficients for an intercept-only model and a full model, with footnote a stating that the analytical sample of 1,056 students is smaller than the 1,144 students because of missing values.

## Audited Claims & Verbatim Quotes

Two printed descriptive values fail an integer-count test and are sealed as findings. The first is the isolation percentage in Table 1, printed as 5.40 with N = 1,127. The text says: "There were 61 isolates in the sample (5.4%), spread out over 32 classrooms." Sixty-one isolates out of 1,127 students is 5.41 percent, and no whole-number count out of 1,127 rounds to 5.40 at the printed precision; the nearest counts give 5.32 (60) and 5.41 (61). The text count of 61 and the printed 5.40 agree only with a base of 1,129 or 1,130, and neither number is printed in the paper. The difference from the printed value is 0.013 percentage points, about two and a half times the rounding half-unit.

The second is classroom size. The paper says: "The study sample contained 54 participating classrooms ( M classroom size = 21.27 students, SD = 4.69)." Table 1 gives N = 54 for this row, so the mean is over classrooms. Integer class sizes averaged over 54 classrooms give a sum of 1,148 or 1,149 students, which produce means of 21.26 and 21.28; 21.27 at two decimals requires a sum between 1,148.31 and 1,148.85 and so cannot be produced. The Methods state that students who joined or left between December and April were removed from the sample, and it is not stated whether class sizes were counted before or after that removal. This does not explain the value: class sizes are whole numbers either way, so no count over 54 classrooms gives 21.27.

Several result statements were compared with Table 2. The paper reports that inequality is associated with achievement (b = -2.67, SE = 0.98, p = .01). Reproducing the p value from the printed coefficient and standard error over their rounding bounds gives 0.0061 to 0.0068, which rounds to .01. The text states that density, proportion of isolates and segmentation were not associated with achievement (Hypotheses 1 and 2 rejected); their printed p values of .33, .87 and .55 reproduce within rounding. Centrality has b = 0.51, SE = 0.29 and p = .08; the text says the hypothesis "had no strong support", while the abstract states that "the centrality of individuals in the help network was linked to higher achievement". That difference in wording is recorded as inconclusive and is not sealed.

The text states: "The result indicates that achievement decreased by about one point if inequality increased by one third of the range of inequality." The printed inequality range is -0.02 to 0.30, a width of 0.32; one third of that is 0.107; multiplied by -2.67 this is about -0.28 achievement points. The stated one-point change is therefore not reproduced by the printed coefficient and range. Derived effects are not sealed by a kernel check, so the statement is recorded as inconclusive.

The text also states that decreasing achievement by 0.5 point "would thus 'require' an increase of 17 in classroom size". With the printed coefficient of -0.03 per student, 17 students give -0.51 points, which matches.

The remaining statements match the printed values at the stated precision: the achievement mean of 6.88 and SD of 0.93; the density range (.03 to .29, mean .12); the segmentation range (.33 to .98, mean .69); the inequality range (-.02 to .30, mean .11); the helper count (mean 2.59, SD 2.66, range 0 to 14); the centrality range (0 to .86, mean .39); and the classroom-level correlations quoted in the text (density with isolates r = -.47, with inequality r = .62, with segmentation r = -.74; segmentation with isolates r = .50 and with inequality r = -.67).

## Deterministic Forensic Verification

The kernel checks used the printed values in Tables 1 and 2 and the cluster descriptions in the text.

Two GRIM-type checks on printed means and percentages fail. The isolation percentage (5.40 with N = 1,127) is sealed as chk-1. The classroom-size mean (21.27 with N = 54) is sealed as chk-2. Two further printed means pass: the helper mean (2.59 with N = 1,074) and the sex percentage (49 with N = 1,138, entered as 0.49).

Ten classroom-level correlations were run through the r-test kernel with N = 54 and df = 52, using the printed stars as thresholds (** as p < .01, no star as p > .05). All ten reproduce. Starred values are significant and unstarred values are not; for example, the isolates and inequality correlation of -.23 gives p = .094, and the size and density correlation of -.20 gives p = .147. The likelihood-ratio test (chi-square = 56.3, df = 9, p < .001) reproduces with a recomputed p of about 1e-8.

Subgroup weighted means were checked for the three clusters of classrooms (26, 22 and 6 classrooms, summing to 54) against the Table 1 means for density, isolates, segmentation and inequality. The cluster values given in the text give implied weighted means of 0.122, 0.062, 0.693 and 0.113, against printed means of .12, .06, .69 and .11. All four pass.

The ICC of 14 percent is reproduced from the printed intercept-only variances (0.12 and 0.74): 0.12 / 0.86 = 13.95 percent. The classroom variance explained of 33.3 percent reproduces from 0.12 and 0.08 ((0.12 - 0.08) / 0.12). The individual variance explained of 3.7 percent is not the point value from the printed variances (0.74 and 0.72 give 2.7 percent), but it lies inside the range produced by rounding the printed variances (1.4 to 4.0 percent).

Individual-level correlations have no printed pairwise N. One starred value sits close to the threshold: r = .08 between helpers and achievement. At N = 1,074 this gives p of about .009, so its star holds for that sample size; for other sample sizes it may not. No kernel check was sealed for it because it is consistent with the printed stars.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the isolation row, the printed percentage is 5.40. Over the printed bases, no whole-number count reproduces 5.40 except 58 of 1,074 and 57 of 1,056; neither matches the text count of 61 isolates. With a base of 1,127 the largest rounding-consistent value is 5.405 percent, which requires 60.9 isolates. A base of 1,129 or 1,130 is needed for 61 isolates to give 5.40. The Methods state that 35 students were absent in December and that absences "affected only the information on their individual network position." Isolation is an individual network index, so if those 35 students were removed from its base, the base would be 1,109, and 61 isolates would give 5.50 percent, which does not match the printed 5.40.

For the classroom-size mean, the counterfactual is a different number of classrooms. For example, 1,106 students over 52 classrooms gives 21.27. Table 1 and the text both print 54 classrooms, and neither mentions a classroom with no recorded size.

The inequality effect is recomputed from the printed values (coefficient -2.67, range 0.32, one third of the range 0.107), giving about -0.28 points rather than the stated one point. The class-size effect is recomputed as 17 times -0.03, giving -0.51, which matches the text.

## Falsification Checks & Alternative Explanations

For the isolation discrepancy, the simplest explanation is that the text value of 5.4 was copied into the table with a zero added. That would be a rounding slip in the table, and the printed 5.40 still does not match the count. The printed bases were also tested (1,144, 1,138, 1,127, 1,074 and 1,056). Only 1,074 (with 58 isolates) and 1,056 (with 57) reproduce 5.40, and neither agrees with the text count of 61. The December absences, which the paper says affected only individual network data, would give a base of 1,109 and a value of 5.50 percent, so they do not reconcile the printed figure. The 30 students whose outgoing nominations were recoded as missing keep their incoming nominations, so recoding would not be expected to change the isolate count in a way that reconciles 5.40.

For the classroom-size mean, counting before or after the removal of joiners and leavers was considered. It changes the total but not the fact that the total is a whole number, so it cannot give 21.27 over 54 classrooms. A classroom left out of the average would explain it, but none is mentioned. The paper states that the mean was computed over "54 participating classrooms", so a mean over students would have a different denominator and is not the same quantity.

The inequality statement of about one point was not sealed because a derived effect of this kind is outside the kernel's scope. It was checked directly against the printed coefficient and range and is recorded as inconclusive.

The wording difference between the abstract and the text about centrality is a wording question, not a numerical one. The printed p of .08 and the text's statement that the hypothesis had no strong support are both recorded as inconclusive.

## Limitations & Scope of Verdict

The verdict is limited to the printed contents of the cached JATS XML. The figures are not included as images, so nothing was read from them. No supplementary material was retrieved. The cached text contains no data or code availability statement. Table 2 prints standard errors and p values, but no confidence intervals or test statistics for most coefficients, so those p values were checked by hand within rounding and not sealed. The multilevel degrees of freedom are not stated. Cluster achievement means cannot be weighted because the number of students per cluster is not printed. Individual-level correlations have no printed pairwise sample sizes. The verdict concerns only the printed numbers and does not assess the paper's conclusions about network structure beyond them.
