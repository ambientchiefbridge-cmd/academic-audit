# Audit Report: Drivers of firm-government engagement for technology ventures

- Work ID: `appl-pmc12513645`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0333710`
- PMCID: `PMC12513645`
- Journal: PLOS ONE (published 2025-10-10 according to the cached JATS metadata)

## Target Work & Canonical Source Anchors

This audit covers an applied-economics article on U.S. high-tech ventures founded in 2015 to 2017. The outcome is registration in the federal System for Award Management (SAM) by firm age 3, estimated with logit average marginal effects. The canonical source is the cached PMC JATS XML, with SHA-256 e1c28b6cb111c61e531db2bf539c4ef952c3b371576a7f193000aa9cb9231418, as recorded in source_snapshot.json. No supplementary data files were analyzed. The paper's sample is described as 1,014,868 unique firms, of which 23,603 register in SAM. The 23,603 figure and the 2.3 percent share are both printed in the text, and the printed counts are used throughout this bundle.

Table 1 covers 53 jurisdictions: 50 states, the District of Columbia, Puerto Rico, and the U.S. Virgin Islands. Table 4 reports descriptive statistics for the full sample and for the two subgroups, the 991,265 firms that do not register in SAM and the 23,603 that do. Table 6 reports the primary logit estimates in three columns, with 1,014,868 observations in column 1 and 1,011,391 in columns 2 and 3. Table 7 reports sample splits by URM status, which is the subject of one discrepancy below.

## Audited Claims & Verbatim Quotes

The bundle audits five claims. First, the Table 1 total row reports 8,389,915 NETS ventures, 9,548,898 Secretary of State registrations, 1,014,868 high-tech ventures, and 23,603 SAM ventures. Second, the Methods text states that the population is 1,014,868 unique firms. Third, the Results text states that 2.3 percent of high-tech ventures (23,603 firms) register in SAM in the three-year window. Fourth, Table 4 reports a full-sample mean of 0.02 and standard deviation of 0.15 for the SAM-registration outcome, with subgroup sizes of 991,265 and 23,603. Fifth, Table 6 column 1 reports a URM coefficient of 0.0364 with standard error 0.0008, and column 2 reports an interaction coefficient of 0.0038 with standard error 0.0014. The verbatim locators are stored in proof.json, obtained through desk.py quote.

## Deterministic Forensic Verification

Five checks were run, and all five reproduce.

- c1 (economics_forensics, cross-table sample conservation): the 53 printed state rows in Table 1 sum to 1,014,868 in the high-tech column, which equals the Table 4 unique-firm count of 1,014,868. The same summation reproduces the Table 1 total row for NETS (8,389,915), Secretary of State registrations (9,548,898), and SAM ventures (23,603). Each state-level ratio column also recomputes to its printed value at two decimals. The sums are derived by me from the printed state rows.
- c2 (contingency): 23,603 divided by 1,014,868 is 2.326 percent, which rounds to the printed 2.3 percent. The complement of 991,265 is derived from the printed Table 4 subgroup count.
- c3 (subgroup weighted mean conservation): the SAM-registration outcome is 0 for the 991,265 non-SAM firms and 1 for the 23,603 SAM firms, so both subgroup standard deviations are zero by construction. The pooled mean is 0.02326 (printed 0.02), and the pooled population standard deviation is 0.1507 (printed 0.15).
- c4 (regression consistency): beta 0.0364 and standard error 0.0008 give a t-statistic of 45.5. Rounding the printed inputs to their last decimal gives a t-range of 42.8 to 48.6. The printed three-star code requires |t| above 2.576, and the whole range clears that threshold.
- c5 (regression consistency): beta 0.0038 and standard error 0.0014 give t = 2.714, with a rounding range of 2.586 to 2.852. The printed three-star code is again consistent across the full range.

The regression checks use only the printed coefficient and standard error. No confidence interval or p-value is printed in the tables, so the checks cannot test a reported interval.

As an additional derived test, I checked the other 14 binary rows of Table 4. For each one, the full-sample mean lies inside the range implied by the two printed subgroup means, after allowing for the printed rounding. All 15 rows are consistent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is arithmetic conservation: the printed subgroup counts must sum to the printed total, and the printed full-sample mean must be the weighted average of the printed subgroup means, within rounding. Both conditions hold. The sensitivity analysis asks how much the printed 2.3 percent share constrains the SAM count. Counts from 22,835 to 23,849 all round to 2.3 percent of 1,014,868, so the printed percentage alone identifies the count only to within about 1,000 firms. The exact count of 23,603 comes from the printed table, not from the percentage.

For the regression coefficients, the sensitivity question is whether rounding could move a printed star code. For column 1 and for the column 2 interaction, it cannot: every value within the rounding range gives the printed significance level. A counterfactual coefficient outside those ranges would have changed the printed code.

## Falsification Checks & Alternative Explanations

Each check was run against its required falsification field, methods_quote. The Methods and table-footnote text supports the sample definitions and the estimation method used in c1 through c5.

Two sample-count mismatches appear in the regression tables. Neither is treated as a finding, because a benign explanation is possible and the paper does not state one.

First, the primary regression sample is 1,011,391 (Table 6 columns 2 and 3, and Table 7 column 1), while the population in Table 4 is 1,014,868. The gap is 3,477 observations. The Table 4 footnote reports two smaller counts: 1,014,115 observations for entrepreneurial access and HHI measures, and 1,012,110 for political-factor measures. Those counts are consistent with item-level missingness, but they do not by themselves account for the 1,011,391 estimation sample, and the text does not describe the listwise deletion.

Second, Table 7 splits the primary sample by URM status, with 956,135 observations for URM equal to 0 and 55,196 for URM equal to 1. These sum to 1,011,331, which is 60 fewer than the stated primary sample of 1,011,391. A benign reading is that URM status is missing for 60 observations, but the paper does not say so.

These discrepancies are reported here so that a reviewer can resolve them. They are not counted toward the verdict.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency only. It tests the printed counts, the printed summary statistics, and the algebra of the printed coefficient and standard-error pairs. It does not reproduce the logit average marginal effects, because the replication data and code referenced in the Data Availability statement were not analyzed. The NETS, SAM, PatentsView, and FDIC source data were not examined. The regression checks cannot test confidence intervals or p-values, since neither is printed.

The verdict says nothing about identification or causal interpretation. The paper's design is observational, and the estimates are associations under its stated controls. No value in this report was read off a figure image, and none of the figures were used.
