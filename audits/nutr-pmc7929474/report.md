# Audit Report: Trajectories of Mental Distress Among U.S. Adults During the COVID-19 Pandemic.

- Work ID: `nutr-pmc7929474`
- Track: `nutrition-epi`
- DOI: `10.1093/abm/kaaa126`
- PMCID: `PMC7929474`
- Journal: Annals of behavioral medicine : a publication of the Society of Behavioral Medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc7929474` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7929474&retmode=xml` (SHA-256: `6f33c41b0902fb7e5808fd5cb6b53b53c3a4c6cae494d933e8bd7920a4b8ff7e`)

The audited article is a descriptive longitudinal study in Annals of Behavioral Medicine (2021) of mental distress among US adults in the Understanding America Study during March to August 2020. The analysis sample is 6,901 adults. The audit used the JATS XML full text. The article's two figures (participant flow and predicted probabilities) were not parsed for numbers, and the supplementary files (Supplementary Tables 1 and 2 and the Supplementary Material on sensitivity analyses) were not downloaded, so no check relies on them. The source contains two tables, Table 1 (sample characteristics and odds ratios for mental distress) and Table 2 (odds ratios by survey date, overall and by subgroup).

## Audited Claims & Verbatim Quotes

The Results paragraph on sociodemographic characteristics states: "Hispanic/Latino (OR = 1.78; 95% CI = 1.44-2.19) and other race/ethnicity (OR = 1.36; 95% CI = 1.44-2.19) compared to White respondents." The interval printed for other race/ethnicity is identical to the Hispanic/Latino interval in the same sentence. Table 1 prints "Other 708 (8.7) 1.36 (1.06, 1.73)" and "Hispanic/Latino 1,140 (16.7) 1.78 (1.44, 2.19)".

The same Results paragraph lists further Table 1 odds ratios (female 4.00, 3.47-4.61; living alone 2.81, 2.27-3.48; below the poverty line 4.58, 3.67-5.73; West 1.79, 1.50-2.13; and the age and Black race estimates). Each was compared with the Table 1 row and matches it. The Results paragraph on trajectories states the overall odds ratios of 1.84 (1.65-2.07) on April 1, 1.92 (1.62-2.28) on May 1 and 0.80 (0.66-0.96) on August 1, and the sex-specific odds ratios of 2.29 (1.85-2.82) for females and 1.53 (1.15-2.02) for males on May 1. Each matches Table 2.

## Deterministic Forensic Verification

Log-ratio CI midpoint (table_ratio_and_subgroup, log_ratio_ci_midpoint, ratio_kind OR, two decimals). The text odds ratio for other race/ethnicity (1.36, interval 1.44-2.19) was run. The kernel reports point_outside_ci: the point estimate lies below the lower bound even at the half-unit rounding tolerance of 0.005. The same result was obtained with asymmetric_method_disclosed set to true, because containment does not depend on the interval method. This is sealed as chk-1. The Table 1 row for the same group (1.36, 1.06-1.73) passes and is not flagged.

All 125 printed odds ratios with intervals in Table 1 (15 rows) and Table 2 (110 rows) were run. None was flagged. Four Table 1 rows (chk-2 to chk-5) and five Table 2 rows (chk-6 to chk-10) are sealed as passing checks; these are the estimates the Results text cites.

Count reconciliation (supplement_conservation). The sex rows of Table 1 (2,860 male and 4,041 female) sum to 6,901, matching the Methods and the table title (chk-11). The Table 1 counts for age, race, household structure, poverty status and census region also each sum to 6,901 by hand. Those four blocks were not sealed because count-only sums are not substantive.

Not substantive and not sealed. The Table 1 percentages and the Table 2 prevalences are weighted. The Table 2 overall prevalence of 26.1 percent on March 11 is not reproducible from the subgroup prevalences (for example 20.3 percent for males and 30.2 percent for females) weighted by the Table 1 shares, because survey-weighted values and the March 11 subgroup counts are not printed. Such a comparison is excluded by the survey-weighting rule and is listed here as untested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values: the text odds ratio 1.36 and interval 1.44-2.19; the Table 1 row 1.36 (1.06, 1.73); the Hispanic/Latino row 1.78 (1.44, 2.19). Derived values: the log-scale midpoint of the Table 1 interval, which is 1.35, and the log-scale midpoint of the text interval, which is 1.78. No value was read from a figure.

Counterfactual: under rounding, the printed 1.36 is at most 1.365 and the printed lower bound 1.44 is at least 1.435. For the interval to contain its point estimate, the lower bound would have to be at most 1.365, so the printed lower bound would need to be lower by at least 0.07. The Table 1 interval 1.06-1.73 is consistent with the point estimate, with a log-scale midpoint of 1.35 against 1.36 printed.

Sensitivity: the check was rerun under the two benign alternatives that the paper does not rule out. First, the asymmetric-interval setting (asymmetric_method_disclosed true) still flags point_outside_ci, because containment of the point estimate holds under any interval method. Second, the rounding tolerance was set to its maximum half-unit (0.005 at two decimals) in both directions, and no combination brings the lower bound to the point estimate. A third alternative, that the text reports a different odds ratio for the same group, is not supported: the text gives 1.36 and Table 1 gives 1.36.

## Falsification Checks & Alternative Explanations

Alternative explanation 1: the text interval is correct and Table 1 is wrong. The Table 1 row is internally consistent (its log-scale midpoint is 1.35 against the printed 1.36), and the text interval does not contain its own point estimate, so the text interval cannot be a valid 95% interval for 1.36 under any interval method. The check therefore does not rest on the Table 1 value.

Alternative explanation 2: the interval printed for the other group is the same as the interval printed for Hispanic/Latino. The interval for other race/ethnicity (1.44-2.19) is identical to the interval for Hispanic/Latino (1.78, 1.44-2.19) in the same sentence and in Table 1. The paper does not explain this, and the audit makes no claim about how the sentence was produced.

Alternative explanation 3: a typographical error in the printed bounds. A correct lower bound must be at or below about 1.365, so a one-digit correction to 1.44 would not be enough to make the interval contain 1.36. The paper does not state which value is correct, so the intended interval is not determined by this audit.

Interpretive wording (not sealed). The Results and Discussion describe the overall odds of mental distress by August 1 and June 1 as returned to or comparable to March 11. Table 2 prints June 1 at 0.82 (0.69, 0.96) and August 1 at 0.80 (0.66, 0.96); both intervals exclude 1.00. The numbers are reported here as printed. Whether the wording is appropriate is an interpretive question and is not scored as a numeric discrepancy.

## Limitations & Scope of Verdict

The verdict rests on a single text-versus-table discrepancy in one confidence interval. The effect on the headline findings is recorded as none: the paper's abstract and discussion concern the date trajectory and sex differences, and the other race/ethnicity estimate is not one of them. The audit covers the JATS XML text and the two tables. The figures and supplementary materials were not examined, so no statement is made about them. The odds ratios were checked for internal consistency only; the underlying survey weights, model specification and the mixed-effects estimates were not recomputed from microdata, which were not available.
