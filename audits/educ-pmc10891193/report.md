# Audit Report: Systemic advantage has a meaningful relationship with grade outcomes in students' early STEM courses at six research universities

- Work ID: `educ-pmc10891193`
- Track: `education`
- DOI: `10.1186/s40594-024-00474-7`
- PMCID: `PMC10891193`
- Journal: International journal of STEM education

## Target Work & Canonical Source Anchors

The audited article is a multi-institution quantitative study published in the International Journal of STEM Education in 2024. It defines a systemic advantage index (SAI) from four binary characteristics (sex, race/ethnicity, income and generation status) and examines how SAI relates to course grades and to a grade anomaly, defined as course grade minus the student's grade point average in other courses (GPAO). The sample covers the ten largest STEM courses at each of six research universities, labelled A to F.

The canonical source is the PMC JATS XML record for PMC10891193, retrieved from NCBI E-utilities and pinned by the SHA-256 hash in the source snapshot (source id `pmc_pmc10891193`). The record contains eight tables. Tables 1 to 8 were used as follows: Table 1 gives the discipline distribution of the sampled courses, Table 3 gives SAI shares by institution, Table 5 gives course-grade means and group sizes, Table 6 gives grade-anomaly means and group sizes, and Table 8 gives Welch two-sample t tests. Table 2 (grading scales), Table 4 (subgroup shares) and Table 7 (regression estimates) were not used as counted checks. The record refers to an additional file of pairwise statistical tests, which is not in the cached record and was not used.

No value in this report was read off a figure image. The record lists no trial registration identifiers and no linked code repository.

## Audited Claims & Verbatim Quotes

The audit recomputes the counts, shares and test statistics printed in the tables. Fourteen checks were run. Two are count and share reconciliations (Table 1 margins and Table 3 shares against Table 5 group sizes). Six check the pooled SAI 0 to 3 grade-anomaly means in Table 8 against the group means and sizes in Table 6. Six check the Welch t statistics in Table 8 against their printed degrees of freedom and p values.

The Table 1 locator is the discipline row for Biology, verbatim: "Biology 1 3 1 1 1 1 8". The Table 3 locator is the printed note, verbatim: "As an example, 6% of students at Institution A had an SAI of 0". The Table 8 locator is the caption, verbatim: "for differences in grade anomaly for SAI = 0, 1, 2, or 3 versus SAI = 4 at each institution".

The methods locators are three sentences. The courses are defined as "the 10 largest STEM courses at each university". The percentages of students by SAI group are described as "the percentage of students in each SAI group by institution". Grade anomaly is defined as "the difference between course grade and GPAO". The Welch-test checks use the Results sentence "grade anomaly in these early STEM courses was significantly greater for the most advantaged group of students (SAI = 4)".

## Deterministic Forensic Verification

Printed values are the counts, shares, means, standard deviations, degrees of freedom, t statistics and p values in Tables 1, 3, 5, 6 and 8, plus the printed text values. Derived values are the institution totals used as denominators in Table 3 (the sum of the five Table 5 group sizes for each institution), the pooled SAI 0 to 3 group sizes (for example 3455 + 8018 + 14095 + 20845 = 46413 for Institution A), and the pooled means obtained as size-weighted averages of the Table 6 group means. No value was read off a figure.

Checks and kernel verdicts (all REPRODUCED_CLEAN):

- chk-1 (contingency, Table 1): the six-by-six discipline by institution counts reproduce the printed row totals 8, 12, 1, 32, 4 and 3, which sum to 60, and each institution column sums to 10.
- chk-2 (contingency, Table 3 against Table 5): using the Table 5 group sizes as counts, each printed SAI share in Table 3 reproduces at integer precision for every reported cell. The one cell printed as "< 1" (Institution E, SAI 0) was not checked as a number. Its exact share is 21 / 47,373 = 0.04%, consistent with the printed "< 1".
- chk-3 to chk-8 (subgroup weighted mean, Table 8): for each institution the size-weighted mean of the SAI 0 to 3 grade-anomaly means reproduces the printed Table 8 value to two decimals. Exact weighted values: A -0.6017 (printed -0.60), B -0.6233 (printed -0.62), C -0.4547 (printed -0.45), D -0.2948 (printed -0.29), E -0.5514 (printed -0.55), F -0.3685 (printed -0.37).
- chk-9 to chk-14 (Welch t, Table 8): each printed t statistic, with its printed degrees of freedom, gives a two-sided p that matches the printed p. For Institution A the two-sided p for t = 3.18 with 21,006 degrees of freedom is 0.0015, which rounds to the printed 0.001. For Institutions B to F the printed p is "< 0.001", and the recomputed p values are below that bound.

Rounding and derived consistency. The Table 3 shares for Institutions B and F sum to 101 as printed. This is within the rounding allowance for five integer shares, and the shares recomputed from the Table 5 group sizes sum to 100 for each institution. The Table 8 confidence intervals were also checked. Each printed t is consistent with its printed interval, within the rounding of the interval bounds. For example, for Institution D the interval half-width is 0.0165 (from 0.035 and 0.068) and the implied t is about 6.1 against the printed 5.96. The Table 7 estimate divided by its standard error of the mean lies inside the rounding bounds for all twelve printed t values (for example Institution D SAI: 0.044 / 0.005 = 8.8, bounds 7.9 to 9.9, printed 9.67). These Table 7 and interval checks are reported but are not counted as separate checks.

Discrepancies seen but not counted. These are recorded for the record and were not treated as findings:

- The Table 3 column for Institution B sums to 101 and for Institution F sums to 101 as printed. As noted above, this is a rounding artefact and is not counted.
- The Table 4 subgroup shares for SAI group 1 sum to 99 at Institutions B, C and E. This is consistent with rounding and was not examined further.
- The Table 6 grade-anomaly means cannot be checked against the Table 5 course-grade means, because the anomaly is a student-level difference from GPAO and GPAO is not printed. No constraint between the two tables was tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested here is the reproduction of each printed quantity from the other printed quantities in the same paper. For the Table 3 shares, the relevant counterfactual is the group size that would reproduce each printed share. Using the Table 5 group sizes, every printed share is reproduced at integer precision, so no alternative sizes are required. For the Table 8 means, the relevant sensitivity bound is the rounding of the printed Table 6 means, which is 0.005 for each group. Because the weights sum to one, the weighted mean of rounded group means can differ from the exact weighted mean by at most 0.005. Each computed weighted mean lies within 0.005 of its printed Table 8 value.

For the Welch statistics, the sensitivity comes from the rounded interval bounds. A change of 0.0005 in a printed interval bound moves the implied t by about 1.8 to 3.8 percent across the six institutions, which covers the gap between the implied and printed t values. No counterfactual value was needed to reproduce a printed statistic.

No finding was confirmed, so no counterfactual summary is reported.

## Falsification Checks & Alternative Explanations

Each check carries a methods locator as its falsification field. The locators state that the sample is the ten largest STEM courses at each university, that the SAI group percentages are computed by institution, that grade anomaly is the difference between course grade and GPAO, and that the Welch comparisons are between SAI 4 and the other groups. These statements match the denominators and comparisons used in the checks.

Alternative explanations were considered. First, the Table 3 denominators are not printed; they were taken as the sum of Table 5 group sizes. The exact agreement of every printed share with those sums supports that choice, but it is an inference from the printed values. Second, the pooled means in Table 8 were checked as size-weighted averages of Table 6 means. Third, the Welch degrees of freedom are printed as integers. They were not recomputed from the standard deviations of the pooled groups, because the pooled standard deviations are not printed. Fourth, no whole row of Table 5 or Table 6 duplicates another row across all of its values, and no cloned value tuple was flagged by the precheck.

## Limitations & Scope of Verdict

The verdict of REPRODUCED_CLEAN covers fourteen recomputed checks on printed counts, shares, means and test statistics. It does not evaluate the construction of the SAI, the coding of the four characteristics, the choice of GPAO as a control, the regression specification in Table 7, or the pairwise tests reported in the additional file. That additional file is not in the cached record and was not retrieved. The Table 7 note states that the model was run separately at each institution because of restrictions on sharing student-level data. That choice is not evaluated here.

The verdict also does not establish the accuracy of the underlying student-level data, which the authors state were held locally and not shared across institutions. The checks confirm that the printed summaries agree with each other within their stated precision. They do not confirm the data behind them, and the discrepancies listed above remain open items for the authors to address.
