# Audit Report: Characterization of Instructor and Student Behaviors in CURE and Non-CURE Learning Environments: Impacts on Student Motivation, Science Identity Development, and Perceptions of the Laboratory Experience

- Work ID: `educ-pmc8697643`
- Track: `education-policy`
- DOI: `10.1187/cbe.19-04-0082`
- PMCID: `PMC8697643`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc8697643` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8697643&retmode=xml` (SHA-256: `0b0fe8a8509a14611efeccb3e4fe1816bd31f5ca6fc462143b5e2e9137b0d031`)

The study is a mixed-methods comparison of four course-based undergraduate research experience (CURE) and four non-CURE introductory cell and molecular biology laboratory sections at one institution. Classroom video was coded with the Laboratory Observation Protocol for Undergraduate STEM, and pre and post semester surveys measured motivation, science identity and perceptions. The source is the JATS full text. The supplementary files were not retrieved, so the regression model files in the supplement were not checked.

## Audited Claims & Verbatim Quotes

The audit covers the sample description in the Methods, Tables 1 to 5, and the abstract's section counts. Table 1 gives the class sizes of the eight sections, which sum to 47 CURE students (12, 14, 8 and 13) and average 16 per non-CURE section, or 64 across four sections. The Methods state that the student sample is N = 107 and then give n = 47 for CURE and n = 64 for non-CURE. Table 3 reports student percentages by class standing, major, gender, minority status, first-generation status and high school biology, for both groups. Table 4 reports medians and Mann-Whitney p values for 23 behaviors, and Table 5 reports unstandardized regression estimates with standard errors and p values.

## Deterministic Forensic Verification

The bundle seals three checks. Two are GRIM-type checks on Table 3 non-CURE percentages with a printed n of 64: the Junior share of 1.5 and the Non-STEM share of 43.3. The third is a count-sum check: the printed N of 107 against the subgroup sizes 47 and 64, which sum to 111.

Of the 28 Table 3 cells (14 rows, two columns), 26 reproduce at one decimal from integer counts out of 47 or 64, and the Senior row is 0.0 in both columns. Only the two non-CURE cells above fail. Table 5 p values were recomputed from each beta and standard error over the rounding bounds, with df equal to N minus the number of listed predictors minus one, for N = 107 and N = 111. Every printed p lies inside the range the rounding bounds allow, so none fails. Those rows are not substantive, because they print beta and SE without a t value or interval, and no check was sealed for them.

Table 4 is not recomputable. The Mann-Whitney U values and p values depend on group sizes the paper does not state, and the printed values are medians of six session percentages. Table 2 means and SEMs need the individual scores. These are listed as inconclusive, not as passing.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Junior share, 1/64 = 1.5625 (derived), which rounds to 1.6 at one decimal. A printed 1.5 requires a denominator between 65 and 68 (derived), while the same column sums to 64 with the printed Freshman and Sophomore values (46 plus 17 plus 1, derived). The difference from the printed value is 0.06 points.

For the Non-STEM share, no whole count out of 64 gives 43.3 (derived: 27/64 = 42.2, 28/64 = 43.8). The printed STEM share of 54.7 corresponds to 35 of 64 (derived), so the complement is 29 of 64, or 45.3 (derived). The printed 43.3 is one digit (5 changed to 3) from that value. The smaller denominators that reproduce 43.3 are 30 with 13 and 60 with 26 (derived), and neither is compatible with the printed STEM share at the same total.

For the sample size, 47 + 64 = 111 (derived) differs from the printed N of 107 by 4. No one-digit change to 107 gives 111, because two digits would differ. Both subgroup sizes reproduce the Table 1 class sizes and the Table 3 percentages, so the disagreement is in the printed total.

## Falsification Checks & Alternative Explanations

For each GRIM-type failure, the alternative explanations were tested: a different instrument scoring (the percentages are single categorical indicators, so items per score is 1), a weighted sample (the paper describes a convenience sample and reports no weights), and an unstated missing category. The Major block has no unknown row, and footnote a says majors were assigned by a published guideline, so an unclassified student is not ruled out by the table alone, but the printed STEM and non-STEM shares are both stated as shares of the same group. The count-sum failure was tested against the statement that all enrolled individuals in the eight sections form the sample. The same paragraph adds that only first-time students who completed all aspects of data collection were included in the analyses, and it gives no number excluded. An analyzed sample of 107 is therefore possible, but the paper does not say so: it prints N = 107 and the two group sizes in one sentence as the same sample, and the text shares (62% female, 68% STEM) and Table 3 fit 47 and 64.

The abstract's four CURE and four non-CURE sections agree with the class sizes in Table 1. The Results comparison of medians was not sealed, because it depends on the unstated group sizes for the Mann-Whitney tests.

## Limitations & Scope of Verdict

The verdict is limited to the printed tables, the Methods sample description, and the abstract's section counts. The Table 4 behavior comparisons and Table 5 regression models were not sealed as substantive checks. The supplement was not retrieved. The Bonferroni thresholds in Table 4 footnote b (0.0042 for 12 student behaviors and 0.0045 for 11 instructor behaviors) match the printed row counts, but the text describes 13 LOPUS instructor actions, and the paper does not say which two were not analyzed. That point is recorded as unexplained and was not sealed. The findings are descriptive: they concern Table 3 values and the total sample size, and they do not test the behavior or regression conclusions that the abstract emphasizes.
