# Audit Report: Impact on mental health and perceptions of psychological care among medical and nursing staff in Wuhan during the 2019 novel coronavirus disease outbreak: A cross-sectional study.

- Work ID: `psyc-pmc7118532`
- Track: `psych-behavior`
- DOI: `10.1016/j.bbi.2020.03.028`
- PMCID: `PMC7118532`
- Journal: Brain, behavior, and immunity

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC7118532, retrieved through the efetch endpoint and recorded in `source_snapshot.json` with SHA-256 `0cda9620133cbe67cf7405827ac31734af50d488cff64f64e9e441e7f8e76e1d`. The paper is a cross-sectional survey published 2020-03-30 in Brain, Behavior, and Immunity. Its Results report 994 medical and nursing staff in Wuhan who completed the survey (183 doctors, 811 nurses). Participants were grouped into four clusters by k-means on PHQ-9, GAD-7, ISI and IES-R scores, and Tables 4, 5 and 7 compare cluster membership against demographic, exposure and service-use variables using chi-square tests.

The precheck found seven tables, one figure, one supplement file reference, no retraction or expression-of-concern flags, no trial registration numbers and no linked code repository. Figure 1 is a structural equation model diagram. It was not read as an image, and no value in this report is taken from it. The paper's structural equation model results appear in Table 6 as printed estimates.

## Audited Claims & Verbatim Quotes

The audited claims are the printed p values attached to the between-cluster comparisons: Table 4 (demographics, seven variables), Table 5 (exposure, infection of others, self-perceived health and service resources, eight variables with printed p values) and Table 7 (content of interest and service type, four variables). The Methods state that the chi-square test was used for categorical variables, and the audit treats that sentence as the methods basis for each comparison. Each check's source locator is a verbatim JATS span generated with `desk.py quote`, and each check's methods falsification field carries the verbatim sentence from the Methods section.

The verbatim table spans used for each check are the Table 4, Table 5 and Table 7 rows that begin with the first category of each variable (for example, the Gender row of Table 4 and the Patient infected row of Table 5). Their anchored numbers are the printed counts and percentages in those rows.

## Deterministic Forensic Verification

Rows run: 18 contingency checks. Rows sealed: 18. Each check takes the printed counts as a rows-by-clusters table, verifies that the column sums equal the printed cluster sizes (367, 342, 223, 62), and compares the kernel's chi-square p value with the printed p value at the printed number of decimals.

Printed values and derived values are separated here. The printed inputs are the cell counts, the cluster sizes and the reported p values. The derived values are the chi-square statistics and degrees of freedom, which the paper does not print, and these were computed from the counts with no continuity correction. For the 18 tests the derived chi-square and p values were: Table 4 gender chi2 5.59, df 3, p 0.1334 (printed 0.133); marital status chi2 5.71, df 3, p 0.1269 (printed 0.127); age chi2 18.52, df 12, p 0.1009 (printed 0.101); department chi2 6.44, df 3, p 0.0920 (printed 0.092); technical title chi2 7.15, df 6, p 0.3070 (printed 0.307); education chi2 3.49, df 3, p 0.3221 (printed 0.322); occupation chi2 2.89, df 3, p 0.4094 (printed 0.409). Table 5 patient infected chi2 31.22, df 3, p below 0.001; own infection chi2 9.53, df 3, p 0.0230 (printed 0.023); colleague infection chi2 18.24, df 3, p 0.0004 (printed below 0.001); self-perceived health chi2 264.85, df 9, p below 0.001; psychological materials chi2 14.98, df 3, p 0.0018 (printed 0.002); media resources chi2 11.12, df 3, p 0.0111 (printed 0.011); counseling chi2 4.46, df 3, p 0.2157 (printed 0.216). Table 7 knowledge of psychology chi2 13.10, df 3, p 0.0044 (printed 0.004); self-rescue skills chi2 45.44, df 3, p below 0.001; help-others skills chi2 13.36, df 3, p 0.0039 (printed 0.004); seek help from psychologists or psychiatrists chi2 21.89, df 3, p 0.0001 (printed below 0.001).

Supporting arithmetic, not counted as checks: all 24 printed percentages in Tables 1 and 2 reproduce at N = 994 to one decimal place, the count columns of Tables 1 and 2 sum to 994, and the Table 3 cluster sizes 367, 342, 223 and 62 sum to 994 with printed percentages 36.9, 34.4, 22.4 and 6.2 that reproduce. The Table 4 to Table 7 column totals reconcile to the cluster sizes in every block that was run.

Substantive checks counted toward the verdict: 18. The regression consistency checks on Table 6 were not run. Table 3 reports group means and standard deviations with p below 0.001, but no test statistic is printed, so no check was run on those rows.

Discrepancies seen but not counted: Section 3.3 gives the first cluster as "thirty-six percent," while Table 3 prints 36.9 percent (367 of 994). This is a printed-truncation pattern and is not a finding. The label "Psychological resources available through media" in Table 7 and Table 2 differs from "Psychological publicity of the media" in Table 5, although the Table 5 counts (493 and 501) match Table 2. This is a labelling difference, not a count finding. The counseling p value (printed 0.216, derived 0.2157) sits within rounding and is recorded here as near the threshold, not as a discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the audit flow from the printed source to the 18 kernel checks and then to the verdict. No counterfactual value was needed because no check failed. Under the kernel tolerance, a row is flagged only when the derived and printed p values differ by more than two half-units at the printed decimal place. None of the 18 rows reaches that threshold. The closest rows are the counseling check (derived 0.2157 against printed 0.216) and the gender check (derived 0.1334 against printed 0.133), and both sit inside the half-unit band.

Because the test statistics are derived and not printed, the sensitivity analysis is limited to the printed p value. The chi-square approximation is the main assumption. Several cells in the own-infection comparison contain counts below five, because only 19 participants reported an own infection. The paper does not state whether an exact test was used for that comparison. The derived p value 0.0230 is reported as computed under the chi-square approximation, and no exact-test version was run.

## Falsification Checks & Alternative Explanations

The uncorrected Pearson chi-square with degrees of freedom equal to (rows minus one) times (clusters minus one) reproduces every printed p value at its printed precision, so no benign alternative was needed for any row. The Yates-corrected and exact-test versions were not run. Because the uncorrected version passes every row, no finding was counted.

A second alternative concerns the clusters themselves. Clusters were formed from the same PHQ-9, GAD-7, ISI and IES-R scores that the paper reports in Table 3. Comparisons of cluster membership against demographic and exposure variables are therefore not independent of the scores used to form the clusters. That dependency does not change whether the printed p values reproduce, but it limits what the comparisons can be read to show.

Missing data and exclusions were checked against the row totals. The Table 1 and Table 2 counts sum to the 994 completed surveys, so no exclusion is visible in the printed denominators. The paper does not describe any missing-data handling beyond the completed-survey count.

## Limitations & Scope of Verdict

The verdict covers the 18 printed chi-square p values in Tables 4, 5 and 7, recomputed from printed counts, and the supporting percentage arithmetic in Tables 1 to 3. It is REPRODUCED_CLEAN for those statements only. It does not assess the study design, the instruments, the cluster solution, the structural equation model in Table 6 or Figure 1. The supplement file listed by precheck was not read, and no raw survey data were available. The Table 6 structural equation estimates use weighted least squares with a Monte Carlo confidence interval and were not recomputed. The derived chi-square statistics are not printed in the paper and are reported as derived values. No value in this report was read off a figure image.
