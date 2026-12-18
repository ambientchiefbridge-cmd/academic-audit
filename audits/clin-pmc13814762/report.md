# Audit Report: Efficacy of Multiple Micronutrient Supplements during Pregnancy on Zinc Status among Pregnant Women in Ghana: A Randomized Trial

- Work ID: `clin-pmc13814762`
- Track: `clinical-trials`
- PMCID: `PMC13814762`
- Registration: NCT00970866
- Journal: The Journal of Nutrition (2026)

## Target Work & Canonical Source Anchors

This is a secondary analysis of the iLiNS-DYAD Ghana trial, restricted to pregnant women in the iron and folic acid (IFA) arm and the multiple micronutrient supplement (MMS) arm who provided baseline and 36-week plasma samples. The paper reports 250 women in total, with 125 per arm at baseline and 121 (IFA) and 125 (MMS) at 36 weeks. The precheck found four tables, one figure, one supplement, and one registry identifier. The canonical sources recorded in the snapshot are listed below.

- `pmc_pmc13814762` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13814762&retmode=xml` (SHA-256: `a57b44f59966f5666706430bd0b2f0b1b047ff4f27c9659ec76776728965b7c3`)
- `ctgov_nct00970866` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00970866` (SHA-256: `ac6e1e25ab3c750bed666fc815b22f63d48e67f909be2805990d215f6cdf6544`)

The printed counts used here come from Table 2 (baseline characteristics), Table 3 (36-week zinc status), and Table 4 (birth outcomes). The Figure 1 flow diagram was not used as a numerical source. The supplement and the registry record were not used for any sealed check.

## Audited Claims & Verbatim Quotes

Four Table 2 rows and the Table 3 zinc-deficiency row were audited as count-and-percentage pairs. The Table 3 row reads "52 (43.0%) 48 (38.4%) 0.24" under the heading "Zinc deficiency, n (%)" at 36 weeks. The Table 3 header reads "IFA ( n = 121) MMS ( n = 125)". The Table 2 rows read "Elevated CRP (> 5 mg/L), n (%) 55 (44.0) 49 (39.2)", "Primiparous, n (%) 38 (30.4) 33 (26.4)", and "Anemia (< 110 g/L), n (%) 50 (40.0) 50 (40.0)", each under the header "Participants, n 125 125". The Results text reads "Of 64 comparisons, 2 were marginally significant", and the Discussion reads "from 16.5% to 40.5%".

## Deterministic Forensic Verification

Four contingency checks were sealed. Each check builds a two-arm table from the printed group size and event count, uses the printed group sizes as row totals, and recomputes each printed percentage at one decimal place. The derived quantities are the non-event counts (group size minus events) and the rounding windows. The printed values are the counts, group sizes, and percentages in the tables.

Check chk-1 covers the Table 3 zinc-deficiency row. 52/121 = 43.0% and 48/125 = 38.4%, both reproduce. Check chk-2 covers the elevated CRP row: 55/125 = 44.0% and 49/125 = 39.2%. Check chk-3 covers the primiparous row: 38/125 = 30.4% and 33/125 = 26.4%. Check chk-4 covers the anemia row: 50/125 = 40.0% in both arms. All eight printed cells in these four rows reproduce.

Row count: eight Table 2 rows (participants, food insecurity, primiparous, BMI categories, anemia, elevated CRP, elevated AGP, and baseline zinc deficiency) and one Table 3 row (zinc deficiency at 36 weeks) were run. Four rows covering eight cells were sealed as substantive checks. The P values in Table 3 (0.25 and 0.24) were not sealed because they come from adjusted models whose inputs are not printed. The sibling rows were run as well, and their failures are listed in the falsification section below. No row was sealed as a finding.

The Table 2 AGP cells (11/125 = 8.8% and 5/125 = 4.0%) and the MMS zinc-deficiency cell (24/125 = 19.2%) also reproduce on 125 and were not added to the sealed set.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed counts and group sizes to the recomputed percentages. The sensitivity of each sealed row was checked against its rounding window. The Table 3 IFA cell would fall outside the printed 43.0% if the denominator were 122 (52/122 = 42.6%), which is the figure printed in the Results text. The sealed table uses 121, the Table 3 header value, and 121 reproduces the printed 43.0%. The two values therefore differ by the denominator choice and not by the counts.

For the baseline zinc-deficiency row in Table 2, the printed 14.1% for 17 IFA women is 13.6% on 125 and 14.05% on 121. The 14.05% value falls inside the rounding tolerance, so the row cannot be separated from an undisclosed change in denominator. For the Table 2 food-insecurity cell, the printed 23.4% for 29 MMS women is 23.2% on 125 and 23.39% on 124. The 124 value reproduces the printed figure, so the change in denominator is again undisclosed.

For the Table 4 percentage cells, the printed group sizes do not admit the printed percentages. Derived values: 6.0% of 208 is not reachable (12/208 = 5.8% and 13/208 = 6.3%); 5.8% of 147 is not reachable (8/147 = 5.4% and 9/147 = 6.1%); 4.1% of 100 is not reachable (4/100 = 4.0% and 5/100 = 5.0%). Each of these becomes feasible only with a smaller, outcome-specific denominator, such as 138 for the 5.8% birth-weight cell. Because the paper does not disclose outcome-specific denominators, these cells are recorded as discrepancies below and were not counted.

## Falsification Checks & Alternative Explanations

The following discrepancies were found and recorded without being counted as findings. Each either falls inside the kernel tolerance, reproduces under a denominator the paper does not disclose, or matches a different reading of the text.

1. Table 2 food insecurity, MMS: 29/125 prints 23.4%. On 125 the value is 23.2%; it reproduces on 124. Not counted (undisclosed denominator).
2. Table 2 baseline zinc deficiency, IFA: 17 prints 14.1%. On 125 the value is 13.6%; on 121 it is 14.05%, inside tolerance. Not counted (undisclosed denominator).
3. Table 2 BMI categories: IFA 6 + 71 + 45 = 122 and MMS 9 + 78 + 35 = 122, while the table header states 125 participants. The printed percentages reproduce on 122 in both arms. Three women per arm are absent and undisclosed. Not counted.
4. Table 4 percentage cells (see the sensitivity section). Not feasible at the printed group sizes; feasible only at undisclosed outcome-specific denominators. Not counted.
5. Table 4 comparison count: the Results state "Of 64 comparisons," while the printed table carries 62 P values (30 baseline and 32 endline). The baseline low-HCGAZ row prints no P value. Not counted.
6. Results text, 36-week IFA deficiency: "42.6%" is 52/122. Table 3 gives 43.0% on 121. Not counted.
7. Results text reports P = 0.26 for the mean difference; Table 3 and the Abstract report 0.25. Not counted.
8. Discussion endline overall prevalence "40.5%": the arms sum to 100 of 246 (40.7%). The printed 40.5% reproduces on 247, which is not the sum of the arms. The miss is 0.10 point above the rounding bound. Not counted.
9. Table 3 mean zinc difference and the P values 0.25 and 0.24 come from an analysis of covariance and a Poisson model adjusted for CRP-adjusted baseline zinc. The inputs are not printed, so these values were not recomputed.
10. The claim that "2 were marginally significant (3.1% of comparisons; fewer than the 6.4% that would be expected by chance alone)" is consistent with the printed P values for the count of 2 (2/64 = 3.1%). The 6.4% expected-by-chance figure does not follow from the printed comparison count and was not recomputed. Not counted.
11. Baseline CRP-zinc association (rho = -0.17, P = 0.007) was not sealed. The P value depends on the sample size used for the approximation, which the paper does not print exactly.

Alternative explanations for the sealed rows: the printed percentages reproduce on the printed group sizes, so no benign denominator was needed to reproduce them.

## Limitations & Scope of Verdict

The verdict covers the printed counts and percentages in Tables 2 and 3 for the four sealed rows. It does not cover the adjusted P values, the regression-based associations in Table 4, or the birth-outcome percentages, which were recorded above. The supplement (Supplemental Table 1) was not available in the local cache, and the registry record was not used for a sealed check. Figure 1 was not read for values. The track assigned to this bundle is clinical-trials, and the scope of the verdict is the arithmetic consistency of the printed tables, not the trial's clinical conclusions.
