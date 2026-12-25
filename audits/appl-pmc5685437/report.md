# Audit Report: A combination intervention strategy to improve linkage to and retention in HIV care following diagnosis in Mozambique: A cluster-randomized study.

- Work ID: `appl-pmc5685437`
- Track: `applied-econ`
- DOI: `10.1371/journal.pmed.1002433`
- PMCID: `PMC5685437`
- Journal: PLoS Medicine (2017)
- Registration: ClinicalTrials.gov `NCT01930084`

## Target Work & Canonical Source Anchors

- `pmc_pmc5685437` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5685437&retmode=xml` (SHA-256: `aefae88ea6e99aecafdedcc07c5e34c907bbb263d295906794c1521d16fce64d`)
- `ctgov_nct01930084` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01930084` (SHA-256: `4341d0aa8d439a550e0b5e1928d1cec6cd644821ac29170a1d12a00534a7d755`)

The paper reports a cluster-randomized trial of a combination intervention strategy (CIS) and an enhanced version (CIS+) against standard of care (SOC) in 10 primary health facilities in Maputo and Inhambane Province. It enrolled 2,004 adults newly diagnosed with HIV: 744 in CIS, 493 in CIS+ and 767 in SOC. The primary outcome is linkage to care within one month of diagnosis combined with retention at 12 months. The analysis tables are Table 1 (participant characteristics), Table 2 (linkage and retention, relative risks) and Table 3 (ART, disease progression and death). Figure 2 (subgroups) and the Supporting Information files were not used for any value; the supplementary files were not retrieved. The registered primary outcome wording (linkage within one month and retention at 12 months) matches the paper's primary outcome, and no registry discrepancy was sealed.

## Audited Claims & Verbatim Quotes

The primary result quoted in the Abstract is that 57% of the CIS group and 35% of the SOC group met the combined outcome, with relative risk 1.58 (95% CI 1.05 to 2.39). Table 2 prints 425 (57%) and 268 (35%) for these groups. The Abstract also reports 89% of CIS participants linked on the day of diagnosis against 16% of SOC participants (RR 9.13, 95% CI 1.65–50.40), which matches Table 2. The Results text reports 55% of CIS+ against CIS with RR 0.96 (95% CI 0.81–1.16), which matches Table 2.

Four sealed findings concern Table 1 cells and two concern one Results sentence. The Results paragraph that begins "There was no additional benefit of adding FIs" reads "95% (RR CIS+ vs CIS = 1.00, 95% CI 0.83-1.13) linking to HIV care within 1 month of diagnosis". Table 2 prints the same comparison as "1.00 (0.89-1.13) p = 0.96". The quoted text is the source for the check.

## Deterministic Forensic Verification

Rows run and sealed:

- Table 1 percentage cells: 104 cells were run through the contingency kernel. Four fail: the CIS age 40-49 cell (148, printed 2%), the CIS education "above secondary" cell (78, printed 1%), the SOC education "missing/refused" cell (0, printed 9%) and the total monthly income "missing/refused" cell (197, printed 1%). These are sealed as chk-1 to chk-4, each with verdict CONTINGENCY_MARGIN_IMPOSSIBILITY. The remaining 100 cells reproduce at integer precision.
- Block sums in Table 1: all eight blocks (region, sex, age, marital status, education, employment, monthly income, household member) add to the printed column totals of 2,004, 744, 493 and 767.
- Table 2 counts and percentages: 24 cells were run. All reproduce.
- Table 3 counts and percentages: 21 cells were run. All reproduce.
- Relative risks with intervals (log-scale midpoint and CI containment): every relative-risk row in Tables 2 and 3 was run. None fails. The Results text interval for CIS+ against CIS at one month fails: ratio 1.00 with interval 0.83 to 1.13 has a log-scale midpoint of 0.97. It is sealed as chk-5, verdict RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY.
- Text against table: the lower limit of that interval is 0.83 in the Results text and 0.89 in Table 2. The gap of 0.06 exceeds the 0.01 tolerance for two values printed at two decimals. It is sealed as chk-6, verdict CLAIM_CONSISTENCY_MISMATCH. chk-5 and chk-6 describe the same printed interval.
- Table 1 p-values: not sealed; the test is not stated (see the falsification section).

Summary of sealed checks, as computed by the kernel: chk-1 to chk-4 are CONTINGENCY_MARGIN_IMPOSSIBILITY, chk-5 is RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY, and chk-6 is CLAIM_CONSISTENCY_MISMATCH. Six checks are sealed, all as failures; no passing check is sealed. The verdict is FINDING_CONFIRMED with tier 2 table arithmetic.

Abstract and Results figures were compared with Tables 1 to 3. The arm sizes 744 (37%), 493 (25%) and 767 (38%) match the Table 1 totals. The Abstract's 57% versus 35%, 89% versus 16% and 55% match Table 2. The Results figures for ART eligibility, initiation, mortality and retention match Tables 2 and 3.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each Table 1 finding is a single cell whose printed percentage does not follow from its own count and column N, while the counts themselves sum correctly to the column total. For the CIS age 40-49 cell, 148/744 = 19.9%, which rounds to 20%. A printed 2% would need a count between 12 and 18 out of 744, and the age column sums to 744 only with 148. For the CIS education "above secondary" cell, 78/744 = 10.48%, which rounds to 10%; a printed 1% would need 4 to 11. For the SOC education "missing/refused" cell, 0/767 is 0%, and the printed 9% would need 66 to 72. For the total income "missing/refused" cell, 197/2,004 = 9.83%, which rounds to 10%; the printed 1% would need 11 to 30.

The sensitivity bound is the kernel's half-unit tolerance at integer precision, 0.5 percentage points. No denominator the paper allows reaches the printed values. For the age cell the printed 2% would need a denominator between 5,920 and 9,867. For the education cell it would need between 5,200 and 15,600, and for the income cell between 13,133 and 39,400.

For the Results interval (chk-5), a lower limit of 0.83 gives a log-scale midpoint of 0.97 for a ratio of 1.00, with asymmetry z of 0.41. The Table 2 lower limit of 0.89 gives a midpoint of 1.003. Sensitivity to rounding does not close the gap: with a ratio of 1.005 and limits 0.825 and 1.135, the midpoint is 0.968.

None of the four Table 1 cells is used in any outcome estimate. The chk-5 interval is a secondary comparison and is not the primary outcome.

## Falsification Checks & Alternative Explanations

Alternative explanations were tested for each sealed check:

- Other denominators: for the four Table 1 cells, the column N, the block sum and the overall N each give a different percentage from the printed one (see the sensitivity section). No denominator the paper states closes any cell.
- Footnotes: the only Table 1 footnote is "Data given as N (percent)." It defines no alternative denominator and no exclusion for the missing/refused rows.
- Asymmetric interval method: the Methods name random-intercept log-Poisson regression with an empirical variance adjustment for the relative risks. That method gives a symmetric interval on the log scale. No asymmetric method is disclosed for the Results comparison, and Table 2 prints a symmetric interval for the same row.

Matters not sealed, with reasons:

- Relative risk values in Tables 2 and 3 are cluster-adjusted (random-intercept log-Poisson), and the aRR values are propensity-adjusted. Neither can be reproduced from printed counts. For example, the unadjusted same-day ratio from the printed counts is 5.66, while the printed RR1 is 9.13. These values are reported as not recomputable, and not as findings.
- Printed p-values against CI-implied values: for several RR1 rows the printed p differs from the Wald p implied by the printed interval. Examples are 1.32 (1.12-1.54) with printed p 0.004 and implied 0.0006; 9.13 (1.65-50.40) with printed 0.02 and implied 0.011; 1.24 (1.07-1.43) with printed 0.01 and implied 0.004; and 2.43 (0.70-8.41) with printed 0.14 and implied 0.16. No kernel mode tests p-value magnitude from a CI, so these rows are inconclusive.
- Table 1 p-values: the chi-square test reproduces region (0.58), sex (0.50), employment (0.46), and marital status and income (both below 0.001). Education (0.003) and household member (0.28) reproduce only when the missing/refused row is dropped, which the paper does not state. The age p-value of 0.045 differs from the one-way ANOVA p of 0.048 computed from the printed means and SDs. The test used is not stated, so these are inconclusive.
- Derived percentage in the Results: the sentence that 65% of participants had a primary or lower education is 1,313/2,004 = 65.5%, which rounds to 66%. The printed 65% equals 8% plus 57% from rounded cells. The count cannot be bound because the printed operands carry thousands separators.
- Table 2 prints "p = 0,74" with a decimal comma for the 0.98 (0.87–1.11) row. It is read as 0.74 and is not used in any sealed check.

## Limitations & Scope of Verdict

The verdict covers the printed tables, Abstract and Results text in the cached JATS XML, and the registered primary outcome wording in the cached ClinicalTrials.gov record. The Supporting Information files, Figure 2 (subgroups), and the individual participant data were not retrieved, so no value that appears only there was tested. The cluster-adjusted and propensity-adjusted relative risks cannot be reproduced from the printed counts, so the outcome estimates are reported as printed and not as verified.

The six sealed findings are all descriptive or text-level arithmetic. Four are single-cell percentages in Table 1 and two concern one confidence-interval lower limit in the Results text. None of the six changes the abstract's primary-outcome figures, which match Tables 2 and 3. The verdict is FINDING_CONFIRMED under the tier 2 table-arithmetic label because the failures are in printed tables. The headline finding impact is recorded as not affecting the headline result. The design limitations the authors describe are outside this deterministic audit and are not assessed here. The paper states that allocation sequences were concealed until assignment; that statement was not tested.
