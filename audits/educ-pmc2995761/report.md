# Audit Report: Just the facts? Introductory undergraduate biology courses focus on low-level cognitive skills

- Work ID: `educ-pmc2995761`
- Track: `education-policy`
- DOI: `10.1187/cbe.10-01-0001`
- PMCID: `PMC2995761`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc2995761` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2995761&retmode=xml` (SHA-256: `da6256428ae969f330f1472034c3527e90cccbb1b830e844751099002761d561`)

Momsen et al. (2010), published in *CBE Life Sciences Education* (received 2010-01-04, accepted 2010-04-14, handling editor Robert DeHaan), evaluated the cognitive levels targeted by introductory undergraduate biology course goals and assessments. The sample comprised 50 faculty across 44 U.S. institutions categorized under the 2000 Carnegie classification (Associate, Baccalaureate, Masters, and Doctoral), covering 77 introductory courses (100- and 200-level), 379 high-stakes assessments (exams and quizzes), 9,713 assessment items, and 250 syllabus learning goals collected within four semesters of faculty participation in FIRST II or Summer Institutes (SI) professional development workshops. Two scientists independently rated each goal and assessment item on Bloom's 1-to-6 cognitive taxonomy (Cohen's kappa = 0.65 for objectives, 0.64 for assessments), and item scores within each assessment were weighted by item point value relative to total assessment points (`w / V`). All reported statistical tests were performed in R (2009).

## Audited Claims & Verbatim Quotes

Four verifiable statistical and tabular claims were anchored directly to `pmc_pmc2995761`:

1. **Class-size correlation (`chk-1`, Results, `.//body`)**:
   > "correlation between syllabus goals and assessment items (one-way interclass correlation, p = 0.92). Cognitive level of assessments was unaffected by class size (n = 57; r = -0.097, p = 0.47; Figure 3 ) with both large- and small-enrollment courses focusing"

2. **Institution-type Kruskal-Wallis test (`chk-2`, Results, `.//body`)**:
   > "institution types ( p < 0.05), indicating a statistical effect due to institution type (χ 2 = 38.7794, df = 3, p < 0.0001; Table 1 ). However, the mean Bloom's level of assessments from Baccalaureate"

3. **Table 1 institutional totals (`chk-3`, `.//table-wrap[@id='T1']`)**:
   > "Associate 5 11 8 39 923 1.53 ± 0.09 Baccalaureate 4 12 7 26 601 1.95 ± 0.10* Masters 9 11 9 25 883 1.43 ± 0.05 Doctoral 26 43 26 289 7306 1.38 ± 0.02 Total 44 77 50 379 9713 1.45 ± 0.02"

4. **Table 2 course demographics (`chk-4`, `.//table-wrap[@id='T2']`)**:
   > "Cell and molecular biology 11.7% 144 ± 37 9 Environmental science 10.4% 70 ± 15 6 Ecology 5.2% n.d. 0 General biology 55.8% 253 ± 20 34 Genetics 3.9% 70 ± 10 3 Other b 13% 81 ± 37 5"

## Deterministic Forensic Verification

All four independent checks in `proof.json` executed through the forensic verification kernel and returned `REPRODUCED_CLEAN`:

- **`chk-1` (`nhst`)**: For `test_type = "r"`, `stat = -0.097`, `df1 = 55` (`n = 57`, `k = 2`), and two-tailed `alpha = 0.05`, the exact t-transformation yields `t = -0.722806` and `recomputed_p = 0.472863`. The absolute deviation from the reported `p = 0.47` (`0.002863`) falls inside the two-decimal rounding bound (`0.005`), and `df1 = 55` matches `n - 2 = 57 - 2`.
- **`chk-2` (`nhst`)**: For `test_type = "chi2"`, `stat = 38.7794`, and `df1 = 3` (four institution types, `k - 1 = 3`), the chi-square survival function gives `recomputed_p = 1.93e-08`, confirming `p < 0.0001`.
- **`chk-3` (`contingency`)**: Table 1 column counts sum identically to the reported `Total` row across all five columns: `5 + 4 + 9 + 26 = 44` institutions, `11 + 12 + 11 + 43 = 77` courses, `8 + 7 + 9 + 26 = 50` instructors, `39 + 26 + 25 + 289 = 379` assessments, and `923 + 601 + 883 + 7306 = 9,713` items.
- **`chk-4` (`contingency`)**: All six course-type percentages in Table 2 match exact integer course counts over `N = 77` (`9/77 = 11.69% -> 11.7%`, `8/77 = 10.39% -> 10.4%`, `4/77 = 5.19% -> 5.2%`, `43/77 = 55.84% -> 55.8%`, `3/77 = 3.90% -> 3.9%`, `10/77 = 12.99% -> 13%`; sum = `77`). Courses reporting class size sum to `9 + 6 + 0 + 34 + 3 + 5 = 57`, matching `n = 57` in Figure 3. In addition, the count-weighted mean of the five reported Table 2 class-size means (`(9*144 + 6*70 + 34*253 + 3*70 + 5*81) / 57 = 10,933 / 57 = 191.81`) matches the Methods text mean of `192` students.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under two-decimal rounding of the Pearson correlation `r = -0.097` (`[-0.0975, -0.0965]`), the exact two-tailed p-value at `df = 55` spans `[0.4704, 0.4754]`, every value of which rounds to `0.47`. Flipping the null conclusion at `alpha = 0.05` (`df = 55`) would have required `|r| >= 0.2609` (`|t| >= 2.0040`), nearly three times the observed correlation magnitude. For the four-group Kruskal-Wallis test (`df = 3`), crossing the `p = 0.0001` threshold would require `chi2 < 21.1075`, whereas the reported `chi2 = 38.7794` exceeds that threshold by `17.67` units. For Table 2, every reported percentage corresponds to a unique integer numerator out of `77` courses within one-decimal (or zero-decimal for `13%`) rounding tolerances, leaving zero hidden denominator slack.

## Falsification Checks & Alternative Explanations

Before finalizing `REPRODUCED_CLEAN`, we tested potential discrepancies across units of analysis, prose taxonomy labels, and subgroup means:

1. **Table 1 pooled weighted mean (`1.45` vs `1.44`)**: Pooling Table 1 row means by assessment counts (`(39*1.53 + 26*1.95 + 25*1.43 + 289*1.38) / 379`) yields `1.4378` (`1.44` rounded), and pooling by item counts yields `1.4341`, whereas pooling by instructor counts (`(8*1.53 + 7*1.95 + 9*1.43 + 26*1.38) / 50`) yields `1.4530` (`1.45` rounded). Because Table 1 reports point-value-weighted Bloom means (`w / V` per item within each assessment) and the unit of aggregation for the `Total` cell is not specified as assessment-weighted versus course- or instructor-weighted, the `0.01` difference cannot be classified as an arithmetic impossibility.
2. **Syllabus-goal subgroup means (`1.40` and `1.43` vs `1.45`)**: The Results text reports weighted means of `1.40 (±0.04)` for faculty who included syllabus goals and `1.43 (±0.02)` for those without goals or without a syllabus, both slightly below `1.45`. Without subgroup sample sizes (`N`) or raw point-weighted assessment scores, different weighting units (e.g., course-level vs assessment-level averages or syllabus subsets) remain plausible explanations and cannot be falsified by GRIM/GRIMMER.
3. **Prose level numbering**: The Methods section writes `3 = analysis, 4 = application`, whereas the Bloom's Taxonomy section and Figure 1 caption use the standard order (`3 = application, 4 = analysis`; Figure 1 also labels level 1 "comprehension" and level 2 "understanding"). Because the audit's primary quantitative finding combines levels 1 and 2 (`93%` of items), this labeling transposition does not alter any statistical result.

## Limitations & Scope of Verdict

This audit verified canonical JATS XML metadata, Table 1 and Table 2 integer conservation and percentage denominators, and two NHST calculations where both test statistics and degrees of freedom were reported. Several analytical components could not be independently recomputed because raw item-level ratings, point weights (`w`, `V`), and code or data deposits were absent from the published record: the `n = 26` one-way intraclass correlation (`p = 0.92`, no ICC or F statistic reported), the Wilcoxon rank-sum test comparing syllabus-goal groups (`p = 0.03`, no W or Z statistic reported), post-hoc pairwise Wilcoxon comparisons (`p < 0.05`), Cohen's kappa inter-rater values (`0.64`, `0.65`), and scatter-plot geometry in Figures 1 to 3 (available only as raster JPEG images). Reference metadata checks recorded 13 extracted reference DOIs and zero retracted citations in the precheck profile. Within the verified scope of published statistics and tables, all audited figures reproduced cleanly with zero discrepancies.
