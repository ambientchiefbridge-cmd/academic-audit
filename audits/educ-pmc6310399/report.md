# Audit Report: Undergraduate research experiences: mentoring, awareness, and perceptions-a case study at a Hispanic-serving institution

- Work ID: `educ-pmc6310399`
- Track: `education-policy`
- DOI: `10.1186/s40594-018-0105-8`
- PMCID: `PMC6310399`
- Journal: International journal of STEM education

## Target Work & Canonical Source Anchors

- `pmc_pmc6310399` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6310399&retmode=xml` (SHA-256: `044ffa96d320d8d55f4c7083fb3c86b2437a237ff7877737de37483bcb84bd26`)

The target is a 2018 case study of 35 undergraduate STEM students who attended an open-house event at a Hispanic-serving institution in Texas. The study used the URE MAPS survey. Four constructs (Experiences, Mentoring, Awareness and Perceptions) were analysed with categorical principal components and categorical regression, and the results text reports crosstabulations of selected items. The canonical source is the JATS XML above. It prints ten tables: a survey item list (Table 1), component loadings (Tables 2 to 5), a gender crosstabulation (Table 6), a Spearman correlation list (Table 7), an ethnicity crosstabulation (Table 8), a first-generation crosstabulation (Table 9), and a mentoring-response table for eight students (Table 10). Figures 1 to 3 are image files and were not retrieved. No supplementary file was identified in the source.

## Audited Claims & Verbatim Quotes

The audited claims are the crosstabulation percentages quoted in the abstract and results, the applicant and participant counts, and the statements about Table 10 and the 80% and 20% split.

- Results, gender: "Seven percent of the female respondents responded that they “somewhat agree” with the statement that research is a lonely activity in comparison with 23% of males (refer to Table 6)."
- Results, ethnicity: "it is important to point out that 60% of all respondents that “strongly agree” were LatinX, compared with 20% each of Black and White students."
- Results, ethnicity: "Eighty percent of the total number of students that answered “somewhat agree” were freshmen, men, and not first-generation and 20% were female, Hispanic or Latina, and first-generation (refer to Table 8 for the crosstabulation results)."
- Results, first-generation: "Sixty percent of first-generation students answered they are aware of their professors’ research “about half the time,” “most of the time,” or “always,” and 80% of these students were female (Table 9)."
- Results, applicants: "Sixty-three out of 67 students (94%) were accepted to participate. The students that were not invited to participate were either already involved in research (3/4), not majoring in STEM fields (1/4), or of junior classification (1/4)."
- Results, mentoring: "Five of the eight mentees also reported active participation in a mentoring relationship specifically fostered a positive attitude and perspective toward their major."

Tables 6, 8 and 9 were tested as complete crosstabulations. Each has printed counts, row totals and column totals, and percentages within each row, within each column and, in Table 9, of the total. The Table 10 population counts were not tested as a substantive check, because they carry no percentages and the indicator columns are multi-select.

## Deterministic Forensic Verification

Five checks were sealed. Three are contingency checks on Tables 6, 8 and 9 (chk-1 to chk-3). Each one passes every printed count and total, and every printed percentage in the table (32, 40 and 54 values, 126 in all), at one decimal. Two checks fail.

chk-4 compares the 80% and 20% sentence with the table it cites. The sentence says that 20% of the students who answered "somewhat agree" were female, Hispanic or Latina, and first-generation. The somewhat-agree row of Table 8 prints counts of 0 (African American), 0 (Hispanic or Latino) and 1 (White), with a total of 1. The Hispanic share is therefore 0.0%, as the table itself prints, not 20%.

chk-5 compares rows inside Table 10. In the positive-attitude column the Male row prints 1. The two rows that make up the males, Black male and Latino males, print 1 and 2, which add to 3. The population counts of the same rows do add up: 4 males, 1 Black male and 3 Latino males.

The kernel binds each count, total and percentage of the contingency checks to a printed token in the source. The binding is to the token, not to a cell position.

Other Table 10 cells do not line up either, but they involve blank cells, so they are listed and not sealed: research and problem solving prints 1 for Male and 2 for Latino males; academic coaching prints 2 for Male with both component cells blank; confidence prints 2 for Male, 1 for Black male and a blank for Latino males; the LatinX positive-attitude cell is blank while Latina female prints 1 and Latino males print 2.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-4, one respondent can only give shares of 0% or 100%. Shares of 80% and 20% need at least five respondents. The strongly-agree row of Table 8 has five, so the sentence may describe that row; the paper does not say so, and it discusses the strongly-agree answers separately in the sentence before. Table 6 has four somewhat-agree respondents for a different item, which also cannot give 80% and 20%.

For chk-5, a Male value of 3 would match the component rows. The text says that all of the males gained a more positive attitude, which would need 4 and matches neither printed value.

Sensitivity of the crosstab reproductions to rounding: the closest printed values to a rounding boundary are the Table 9 column share 17.6% (3 of 17 is 17.647%, 0.003 below 17.65), the Table 6 row shares 44.4% and 55.6% (4 of 9 and 5 of 9, 0.006 from the boundary), and the Table 6 column shares 7.1% and 32.1% (0.007 from the boundary).

Table 7 Spearman approximations: at n = 28 the t approximation gives two-tailed p values of 0.0281, 0.0662, 0.0269, 0.0349 and 0.00754 for the five printed correlations. These reproduce the printed values 0.028, 0.066, 0.027, 0.035 and 0.008 by hand. The sample size of each correlation is not printed, so these values were not sealed as checks.

## Falsification Checks & Alternative Explanations

For chk-4, missing data were considered. The crosstabulations cover 28 of the 35 participants, so some answers may be left out of Table 8. That does not help the sentence: the students in the 20% group have a stated ethnicity and a stated answer, so they belong in the Hispanic or Latino cell of the somewhat-agree row, and that cell is 0.

For chk-5, students can appear in more than one column of Table 10, but the comparison stays within one column. Two students are undetermined in both the sex block and the combined block, so no male is missing from the combined block.

The applicant paragraph gives reasons of 3/4, 1/4 and 1/4 for the four students who were not invited, which add to five. A student can hold two reasons, for example a junior who was already involved in research. The fractions share the denominator 4 and the paper does not say that the reasons are exclusive, so this is explained by overlap and is not a finding.

The statements about gender and first-generation status (80% of first-generation students were female; 50% of non-first-generation students were female) cannot be recomputed, because Table 9 does not cross gender with first-generation status. The regression F tests (p = 0.001, 0.006, 0.03) and the beta of 0.490 with p = 0.078 have no printed degrees of freedom or standard error, so they are listed as untested. The sentence "two thirds (24 out of 35)" describes 68.6%, which fits the rounded description. No significance test is printed for Tables 6, 8 or 9, so none was recomputed.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on two checks: one Results sentence against Table 8, and one column of Table 10. It is not a finding about the regression results or the headline. The three crosstabulations reproduce, but the survey data were not retrieved, so the counts themselves were not verified. The sample is small (35 participants, 28 in the crosstabulations of Tables 6 and 8), so the tables describe this group only. Figures 1 to 3 were not retrieved, so no value was read off a figure. No supplementary file was identified in the source.
