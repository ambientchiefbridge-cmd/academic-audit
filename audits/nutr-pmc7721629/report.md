# Audit Report: Growth of Ambulatory Virtual Visits and Differential Use by Patient Sociodemographics at One Urban Academic Medical Center During the COVID-19 Pandemic: Retrospective Analysis.

- Work ID: `nutr-pmc7721629`
- Track: `nutrition-epi`
- DOI: `10.2196/24544`
- PMCID: `PMC7721629`
- Journal: JMIR medical informatics

## Target Work & Canonical Source Anchors

- `pmc_pmc7721629` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7721629&retmode=xml` (SHA-256: `2ae8622929e43ea6f37b1b87f7b54a48b5e2efffb84dd13f72ec4336a3bd0a17`)

The target is a retrospective descriptive study of ambulatory visits at one urban academic medical center, covering March 15 to May 31 in 2019 and 2020. The paper reports 155,884 visits in 2019 and 80,081 visits in 2020, of which 31,606 were in person and 48,475 virtual. The virtual visits split into 18,814 telephone and 29,661 video visits. Adjusted odds ratios come from logistic regression. The JATS XML was the only source used. The paper's Figure 1 was not read, and no sealed check depends on it.

## Audited Claims & Verbatim Quotes

The audited statements are the printed table counts, totals, percentages and chi-square p-values in Table 1 (2019 and 2020 visit distributions, in-person versus virtual) and Table 2 (telephone versus video within virtual visits). Methods state that data were summarized with chi-square tests where appropriate and that significance was set at P ≤.001. The methods sentence cited by the clean checks is "Data were summarized with chi-square tests where appropriate." Table cell strings cited in proof.json include "10,064 (53.4)", "9846 (52.4)", "2633 (8.8)", "9183 (19.0)", "1395 (1.8)", "Total visits in 2019 (n=155,884)", "Total visits in 2020 (n=80,081)" and "Virtual visits(n=48,475)". The footnote "c Not applicable." is cited for the male rows.

Text percentages were recomputed by hand. The paper's 51.4% (80,081 of 155,884), 60.5% (48,475 of 80,081), 61.2% (29,661 of 48,475), 38.8% (18,814 of 48,475) and 39.5% (31,606 of 80,081) reproduce at one decimal, as do the weekly figures 34%, 20.8% and 81.8%. These were not sealed as separate checks.

## Deterministic Forensic Verification

Rows run through the kernel: 19. Rows sealed: 19. Of these, 14 are substantive clean checks and 5 are sealed as tier3 findings. The clean checks are six contingency checks (chk-1 to chk-6) and eight denominator conservation checks (chk-7 to chk-14). The five findings are percentage-to-count mismatches (chk-15 to chk-19), sealed as FINDING_CONFIRMED with headline_finding_impact does_not_affect_headline.

The six contingency checks use the printed 2x5, 2x3 and 2x4 counts with printed row and column totals and the printed p-value bound. Table 1 in-person versus virtual visits by age, race and insurance give Pearson chi-square p-values of 3.6e-98, 5.9e-13 and 8.2e-278, all below the printed bound of 0.001. Table 2 telephone versus video by age, race and insurance also fall below 0.001, with the age p-value underflowing to zero in double precision. Each of these checks used the uncorrected chi-square, and the test_method is recorded in proof.json.

Two sex comparisons were recomputed by hand but not sealed. The male row is printed as not applicable, so male cells must be derived by subtraction, and the kernel cannot bind derived values to printed tokens. Table 1 sex gives an uncorrected chi-square p of 5.8e-28, below the printed "<.001". Table 2 sex prints p = .17; the uncorrected chi-square gives p = 0.164, which rounds to .16, while the Yates-corrected chi-square gives p = 0.167, which rounds to .17. The paper names no continuity correction, so the printed value reproduces only under Yates. This row sits near a threshold and is recorded as an assumption.

The eight denominator conservation checks confirm that the printed age, race and insurance counts in the 2019 total, the 2020 overall column and the 2020 virtual total each sum to the printed total (155,884, 80,081 and 48,475). Printed percentages in those columns reproduce at one decimal, except for the cells listed below. Sibling variables were all run: every age, race and insurance split in the 2019, 2020 overall and 2020 virtual totals was included, and none failed its conservation check.

Rows that miss or sit near a threshold: chk-15 (printed 53.4, exact 53.492, 0.042 above the upper bound 53.45); chk-16 (printed 52.4, exact 52.333, 0.017 below the lower bound 52.35); chk-17 (printed 8.8, exact 8.877, 0.027 above the upper bound 8.85); chk-18 (printed 19.0, exact 18.944, 0.006 below the lower bound 18.95); chk-19 (printed 1.8, exact 1.742, 0.008 below the lower bound 1.75). Half-unit rounding bounds at the printed precision were computed for each cell, and the exact values are the printed counts divided by the stated denominators. The Table 2 sex row described above is also near its threshold. Table 2 prints the 65-74 virtual cell as the integer 19, which is consistent with 18.94 at zero decimals.

The 2019 male count (60,852), the 2020 male counts (in person 13,177, virtual 18,333, overall 31,510) and the Table 2 male counts (telephone 7,043, video 11,290) are derived by subtraction and are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each mismatched percentage would print correctly under a different denominator. For example, 10,064 divided by a denominator between 18,829 and 18,864 would print 53.4, but no printed total in Table 2 falls in that range; the printed telephone total is 18,814. The same pattern holds for the other four cells. Each denominator range was computed from the half-unit bounds. The counts themselves are internally consistent with the printed row and column totals, so the printed percentage cells are the values that do not match the counts. The paper does not disclose an exclusion or alternative denominator that would explain the difference, and the magnitude is too small to alter any printed significance decision.

The sensitivity question is whether any reported conclusion changes if the five cells are corrected. The significance tests use the counts, which reproduce, so their decisions do not change. The adjusted odds ratios cannot be recomputed from these tables because no model inputs or standard errors are printed, so their sensitivity to the cells is not assessed.

## Falsification Checks & Alternative Explanations

Benign alternatives were tested for each finding. For each percentage cell, the denominators that would reproduce the printed value were computed and compared with the printed totals. None matched a printed total. The chi-square checks were run without correction. The Yates-corrected alternative was needed only for the Table 2 sex row, which was not sealed and is recorded as an assumption.

Not counted, with reasons recorded in examination_inventory: the adjusted odds ratios and their confidence intervals, because the regression inputs are not printed; the two sex comparisons, because the male cells are derived; the text percentages, because they reproduce and are not separate statistical claims; and Figure 1, which was not examined.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text of this one paper and the recomputations listed above. Raw visit-level data and regression models were not available, so the adjusted odds ratios are outside scope. The verdict does not address whether the study design, the measurement of visit type or the single-institution setting supports the paper's broader claims about equity, access or reimbursement, which are interpretive matters. The five findings are small, tier3 rounding-scale mismatches in descriptive percentages and do not affect the headline results.
