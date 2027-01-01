# Audit Report: Personal use of permanent hair dyes and cancer risk and mortality in US women: prospective cohort study.

- Work ID: `nutr-pmc7463170`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj.m2942`
- PMCID: `PMC7463170`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc7463170` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7463170&retmode=xml` (SHA-256: `a6a9491d106f86a6d52587ecd62a652c4e3c4637111e43a894a591bcd1fc92e9`)

The target is a prospective cohort analysis of the Nurses' Health Study, published in the BMJ in 2020. It follows 117 200 women from 1976 for 36 years and compares ever users of permanent hair dyes with non-users for 20 805 solid cancers, 1807 hematopoietic cancers, 22 560 basal cell carcinomas and 4860 cancer related deaths. The article prints five tables. Table 1 gives baseline characteristics, and Tables 2 to 5 give Cox hazard ratios with 95% confidence intervals by use, cumulative dose and natural hair color. The cached source is the PMC full-text XML. Supplementary tables were not retrieved.

## Audited Claims & Verbatim Quotes

- Abstract: "hematopoietic cancers overall (n=1807; 1.00, 0.91 to 1.10) compared with non-users". Table 2 prints "All hematopoietic cancers 1807 1.00 (0.91 to 1.10)".
- Table 2, any hair color: "Brain cancer 277 0.72 (0.56 to 0.93)" and "Chronic lymphocytic leukemia or small lymphocytic lymphoma 272 0.69 (0.53 to 0.89)".
- Table 2, dark hair color, Hodgkin lymphoma: "24 3.89 (1.61 to 9.40)".
- Table 1 footnote: "Denominators for percentage calculations are of non-missing values. Percentages may not sum to 100% after rounding."
- Methods: hazard ratios "were estimated by using Cox proportional hazard regression models conditioning on age (in months) and questionnaire cycle".

## Deterministic Forensic Verification

The precheck and the lead script reported no leads. All 435 hazard ratios with intervals in Tables 2 to 5 were run by script through the log-scale midpoint check (`table_ratio_and_subgroup`, log_ratio_ci_midpoint), which tests whether an estimate sits at the centre of its interval within rounding. None failed. Five checks are sealed as REPRODUCED_CLEAN, chosen for wide intervals, where the test can detect an error:

- `chk-t2-hematopoietic-hr-midpoint`: 1.00 (0.91 to 1.10), derived midpoint 1.000.
- `chk-t2-brain-hr-midpoint`: 0.72 (0.56 to 0.93), derived midpoint 0.722.
- `chk-t2-brain-light-hr-midpoint`: 0.53 (0.35 to 0.82), derived midpoint 0.536.
- `chk-t2-cll-hr-midpoint`: 0.69 (0.53 to 0.89), derived midpoint 0.687.
- `chk-t2-hodgkin-dark-hr-midpoint`: 3.89 (1.61 to 9.40), derived midpoint 3.890.

Checks by script that are not sealed: the four estimates in the abstract that are printed in the same form all equal Table 2, and every event count compared between Table 2 and Tables 3 to 5 agrees. Solid and hematopoietic cancers sum to all cancers in each hair color group (20 805 + 1807 = 22 612, 7648 + 741 = 8389, 8708 + 709 = 9417). The two exposure groups sum to the cohort (79 430 + 37 770 = 117 200). Table 1 has 32 count and percentage cells in the race, hair color, smoking and pack year blocks; 29 reproduce as count over column size and three do not, as described below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed hazard ratios, each printed estimate agrees with the centre of its interval, so no printed value needs to change. The three Table 1 cells are blond hair in non-users, printed 8.02 (6366), where 6366 of 79 430 is 8.0146% and rounds to 8.01; 25 or more cigarettes a day in ever users, printed 10.81 (4085), where 4085 of 37 770 is 10.8155% and rounds to 10.82; and more than 15 pack years in ever users, printed 32.15 (12 145), where 12 145 of 37 770 is 32.1551% and rounds to 32.16. A count of 6367 or more, 4084 or fewer, and 12 144 or fewer would give the printed values (derived). Each cell is 0.01 away from the crude figure.

## Falsification Checks & Alternative Explanations

The three Table 1 cells are not sealed, for two concrete reasons. First, the table title reads "Age and age adjusted characteristics", so the percentages may be age adjusted, and the paper does not give the adjustment. The 29 cells that equal the crude quotient suggest little or no adjustment, but the definition is not settled by the text. Second, the column sizes are printed with a thin space (79 430 and 37 770). The source-binding rule cannot read such numbers, so no kernel check can be bound to these cells.

The smoking and pack year blocks sum to the full column sizes, so missing values do not explain those two cells. The hair color counts sum to 61 344 of 79 430 and 29 166 of 37 770, yet their percentages use the full column sizes, which differs from the footnote on non-missing denominators. The model notes list a "missing" hair color category, which may be why. No kernel check tests this, and it is reported only as an observation.

For the hazard ratios, the intervals come from Cox models and no asymmetric method is disclosed. For narrow intervals such as 0.98 (0.96 to 1.01), the midpoint check can flag an estimate only near the edge of its interval. Those rows passed but are not used as evidence here.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text of the article. It does not refit the Cox models, because individual data are not available, and it does not test the interaction or trend P values, because no test statistic is printed with them. The 28 supplementary tables and the spline figures were not retrieved. A clean result means that the hazard ratios sealed here are consistent with their own intervals. It is not an opinion on exposure measurement, confounding, multiple comparisons or the causal reading of the associations.
