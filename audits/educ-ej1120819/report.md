# Audit Report: The Brief Symptom Inventory: A Validity-Reliability Study of a Sample from Azerbaijan

- Work ID: `educ-ej1120819`
- Track: `education-policy`
- DOI: ``
- PMCID: ``
- Journal: Journal of Education and Training Studies (Vol. 4, No. 12, December 2016)

## Target Work & Canonical Source Anchors

The canonical source is the open-access PDF `pdf_educ-ej1120819` (`oa_pdf`) at `https://files.eric.ed.gov/fulltext/EJ1120819.pdf` (SHA-256: `bedfa0a8793bffd809bc63d46097d64e0e5b3acbb5b5b57e7172b8f729a45cc8`). The PDF has seven pages. Its title and authors on the first page match the cached record (Melek Kerimova and Nermin Osmanli, Khazar University). The study adapts the 53-item Brief Symptom Inventory (BSI) to Azerbaijani, reports 309 university students (104 men, 205 women, one table of gender means), subscale alpha values, a correlation matrix among nine subscales and the global severity index, and a nine-factor confirmatory factor analysis. No supplementary file was retrieved. The precheck flagged no retraction, correction or public scrutiny.

Some page text in the PDF is column-interleaved. Table values and the Table 3 matrix were read from page renderings and checked against the extracted text; they are printed values, not derived ones.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 gender means (total, male and female, with the printed n of 309, 104 and 205), the male and female shares in Section 2.1 and Section 4.1, the Table 3 correlation matrix, and the CFA fit statistics in Section 4.3. Quotes were extracted with the routine quote tool. Section 2.1 reads: "Out of 309 participants men consist of (N=104) 37.7%, women (N=205) 66.3%." Table 1 reads "Male ( N=104, 33.7%)" and "Female (N=205, 66.3%)". Table 3 places .56 in row SOM, column IS, and .46 in row IS, column SOM. The Table 1 values for the Anxiety row are ".96 .76 1.39 .89 1.55 .95", and the Somatisation row is "1.28 .65 0.80 .65 1.03 .79".

The alpha values in the abstract match Section 4.2 exactly (GSI .95; subscales .80, .70, .65, .81, .82, .81, .60, .61, .65), so they agree with each other.

## Deterministic Forensic Verification

Thirteen checks were sealed. Eleven are FINDING_CONFIRMED and two are REPRODUCED_CLEAN. All ten subgroup rows of Table 1 were run through the weighted-mean and pooled-SD conservation kernel with n = 104 and 205, because the printed n of 309 equals 104 + 205 exactly. Eight rows fail. Two rows (Interpersonal sensitivity and Depression) reproduce and are sealed as passing checks.

Derived weighted means (printed means weighted by n, computed here) and the printed totals are:

- Somatisation: derived 0.9526, printed 1.28, gap 0.327. The total lies above both group means (0.80, 1.03).
- Obsessive-compulsive: derived 1.5397, printed 1.55, gap 0.0103. This is just above the kernel tolerance of 0.01 (two half-units at two decimals). Rounding-bound intervals for the derived mean [1.53471, 1.54471] and the printed total [1.545, 1.555) do not overlap; the closest gap is 0.00029. It is sealed as tier 3.
- Anxiety: derived 1.4961, printed 0.96, gap 0.536. The printed total lies below both group means (1.39, 1.55). Because the groups partition the sample, no weights can produce it.
- Hostility: derived 1.4428, printed 1.50, gap 0.057.
- Phobic anxiety: derived 0.8667, printed 1.45, gap 0.583. The total lies above both group means (0.88, 0.86).
- Paranoid ideation: derived 1.5462, printed 0.87, gap 0.676. The total lies below both group means (1.46, 1.59).
- Psychoticism: derived 1.1935, printed 1.55, gap 0.357. The total lies above both group means (1.22, 1.18).
- GSI: derived 1.2796, printed 1.20, gap 0.080.
- Interpersonal sensitivity: derived 1.4393, printed 1.44, gap 0.0007 (reproduces).
- Depression: derived 1.3133, printed 1.31, gap 0.0033 (reproduces).

The pooled-SD identity was also run for each row. For eight rows the printed total SD lies outside the feasible range the kernel derives from the group means and SDs (for example Phobic anxiety: feasible 0.691 to 0.701, printed 0.99). Interpersonal sensitivity and Depression fall inside it.

Three further checks were sealed. First, the male share: Section 2.1 prints 37.7% for N = 104, but 104/309 = 33.66%, which Table 1 prints as 33.7%. The difference is 4.0 percentage points against a matched-claim tolerance of 0.1. Second, Table 3: the SOM-IS correlation is printed as .56 in one cell and .46 in its mirror cell, a difference of 0.10 against a tolerance of 0.01. Third, Section 4.1 prints 37.7% for 105 men and 66.3% for 204 women; the counts give 34.0% and 66.0% of 309, and the two printed percentages add to 104.0%.

Counts: the subgroup kernel was run on 10 rows of one table (10 run, 10 sealed: 8 failing and 2 passing). The matched-claim kernel was run on 2 comparisons (male share; SOM-IS correlation), both failing and both sealed. The contingency kernel was run once, on the Section 4.1 counts and percentages, and fails. The CFA RMSEA was recomputed by hand and is not sealed (see below).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the two group rows of Table 1 and the weight each contributes. Its arithmetic reproduces the derived means above. For the five rows whose total lies outside its two group means (Somatisation, Anxiety, Phobic anxiety, Paranoid ideation and Psychoticism) no non-negative weights can produce the printed total. The rounding bounds of the printed means do not reconcile any of the eight failing rows; the closest is Obsessive-compulsive, 0.00029 apart.

A shifted Total column fits most of the failures. If the printed Total means and SDs are read in the order GSI, Obsessive-compulsive, Interpersonal sensitivity, Depression, Somatisation, Anxiety, Hostility, Phobic anxiety, Paranoid ideation, Psychoticism, then the derived means agree within tolerance for every row except Obsessive-compulsive: GSI 1.2796 against 1.28, Somatisation 0.9526 against .96, Anxiety 1.4961 against 1.50, Hostility 1.4428 against 1.45, Phobic anxiety 0.8667 against .87, Paranoid ideation 1.5462 against 1.55 and Psychoticism 1.1935 against 1.20. The SDs follow the same order. This points to one row-order slip in the Total column, not to seven separate errors, and it leaves the male and female columns intact. The paper does not state such an order, so the rows as printed remain sealed.

Two other alternatives were rerun. First, the Section 4.1 sentence prints 105 men and 204 women, not 104 and 205. Under that split the derived means move by less than 0.01 (for example Somatisation 0.9520, Anxiety 1.4960, GSI 1.2790), and the same eight rows still fail; Interpersonal sensitivity and Depression still reproduce. Second, swapping the sexes (205 men, 104 women) breaks Interpersonal sensitivity and Depression as well, so the printed assignment is the one that the kernel finds consistent. Neither alternative explains the failures. No missing-data disclosure exists for Table 1, so the complete-case branch of the kernel was not applicable.

For the male-share comparison, the alternative denominator is the text's own count of 105, which gives 34.0%, also not 37.7%. For the correlation pair, no footnote or separate sample explains a second value. Under a correct value of .56 the .46 cell is a transcription error; under .46 the .56 cell is. The printed matrix is asymmetric in that pair either way.

## Falsification Checks & Alternative Explanations

Sample size: 104 + 205 = 309 matches the printed total, so the table partitions the sample and the impossibility of the Somatisation, Anxiety, Phobic anxiety, Paranoid ideation and Psychoticism totals does not depend on rounding or missing data.

Significance: Section 4.1 states that only Somatisation differs significantly by sex. Recomputing the Somatisation t from the printed group means, SDs and n (difference 0.23, pooled SD about 0.75, t about 2.6) gives p below .05, consistent with the statement. The other nine rows, tested the same way from the group columns, all give p above .05 (the smallest is Interpersonal sensitivity, about .06), consistent with the printed "ns".

Correlation matrix: all 36 subscale pairs were compared by hand. 33 agree exactly. Three differ: SOM-IS by 0.10 (sealed), ANX-HOS (.66 vs .65) and HOS-PSY (.55 vs .54), which differ by one hundredth and are inside the two-half-unit tolerance, so they are not sealed.

Chi-square and fit: the text prints chi-square 1930.52 and df 952, and Figure 1 prints chi-square 1930.53 and df 952. The 0.01 difference in chi-square is inside rounding. RMSEA computed from the printed values is 0.0578, which rounds to the printed .058. The printed chi-square/df of 2.02 does not reproduce: 1930.52/952 = 2.0279, which rounds to 2.03. No kernel mode tests chi-square/df, so this is not sealed. The degrees of freedom are not sealed either. A nine-factor, 53-indicator model with one loading per item, nine factor variances fixed at 1 and free factor covariances has 1431 - 142 = 1289 degrees of freedom. The figure draws no residual covariances, and df 952 would require about 337 further free parameters that the paper does not describe. The RMSEA check depends on the df, so it is not sealed as a clean result either.

Gender split and counts: Section 4.1 prints 105 men and 204 women. These differ from Table 1 (104 and 205) by one count each. The kernel's tolerance for whole counts passes that difference, so the count difference itself is not sealed. The percentages printed beside those counts do fail and are sealed (see above).

Sampling description: Section 2.1 states "random cluster sampling", while Section 5 states that students "were randomly selected ... through stratified sampling". This is a difference in method wording with no numeric consequence, and it is not a kernel check. It is noted as unresolved.

## Limitations & Scope of Verdict

The verdict covers arithmetic and internal consistency of the printed tables and text. It does not evaluate the translation, the sampling design, the psychometric conclusions, or the claims about other countries' samples in Table 2, none of which can be recomputed from the paper. No item-level data were available, so the alpha values and CFA fit statistics were checked only for their internal arithmetic, not reproduced. The supplementary material was not downloaded. The PDF text is column-interleaved, so the table cells were checked against page renderings. Kernel tolerances used: two half-units at the printed precision for means and correlations; one count for whole numbers.

The FINDING_CONFIRMED verdict is provisional. Its defects are in printed table values, not in the psychometric headline, and the defects would need correction by the authors to be settled. The headline_finding_impact is recorded as does_not_affect_headline because the adaptation, internal-consistency and factor-structure claims in Sections 4.2 and 4.3 are not recomputed from Table 1. The gender-difference statements in Section 4.1 and the conclusion rely on the male and female columns of Table 1, and those columns reproduce the printed significance labels.
