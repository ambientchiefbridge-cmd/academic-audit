# Audit Report: Healthcare resource use among participants in a randomized trial of partner-based HIV treatment for seroconcordant couples in antenatal and postnatal care in rural Mozambique.

- Work ID: `clin-pmc13134122`
- Track: `clinical-trials`
- DOI: `10.1186/s13104-026-07782-x`
- PMCID: `PMC13134122`
- Journal: BMC research notes

## Target Work & Canonical Source Anchors

The target is a resource-use sub-study of the HoPS+ cluster randomized trial in Zambezia Province, Mozambique, registered as NCT03149237. The paper reports numbers of health-centre visits and nights in a facility for postpartum women, male partners and infants at three interviews, and estimated per-person costs built from WHO-CHOICE unit costs. The two canonical anchors are the PMC JATS full text (PMC13134122) and the ClinicalTrials.gov record for NCT03149237, both listed with SHA-256 digests in the header of this bundle.

The sub-study text gives 927 postpartum women, 836 male partners and 756 infants. Those are printed values. The full-text XML carries two tables (Tab1: resource use counts and averages; Tab2: estimated costs) and one figure (a facility map, not used here). Supplementary Tables S1 and S2 are cited in the text but were not in the cached sources, so no supplementary number was used. The precheck report flagged the registry record for a last update 173 days after the recorded primary completion date; registry outcomes were not compared, so that flag is not analysed here.

## Audited Claims & Verbatim Quotes

The method section states that "we collapsed these categories into a single" 3+ category for each count, and that averages were computed from category midpoints. The Table 1 caption is "Resource use by participant sub-cohort in a randomized trial of partner-based HIV treatment for seroconcordant couples in Mozambique". The Results sentence checked against Table 1 reads "on average, women, partners, and infants had 1.0, 1.0, and 1.1 health center visits" for the past-30-day window. The printed Table 1 averages for that window are 1.06, 1.04 and 1.11, so the text values are compared with those printed numbers below.

Every quoted anchor was extracted with `desk.py quote`. The anchored numbers in each check are the printed counts, respondent totals and percentage tokens that appear inside the verbatim Table 1 quote for that block.

## Deterministic Forensic Verification

Rows run: 6. Rows sealed: 6. Each row is one of the six question blocks in Table 1: visits and nights in the first postpartum month (6-month interview), visits and nights in the past 30 days (6-month interview), and visits and nights in the past 3 months (15-18-month interview). Each row is a contingency check of printed counts against the printed respondent totals, with every printed percentage recomputed at the printed one-decimal precision. The kernel returned no anomalies for any row. The counts in each block sum to the printed respondent totals (538/442, 549/460/442, 550/461/440, 770/625/637), and all 48 printed percentages reproduce under the kernel rounding rule. Every value in this paragraph is printed, the counts and respondent totals are as printed, and the sums and percentages are derived by the kernel.

Rounding bounds were computed for a sample of cells. For example, 41 of 538 gives an exact 7.621 percent, which lies inside the interval that rounds to the printed 7.6. Likewise 295 of 538 gives 54.833 percent inside the interval for the printed 54.8, and 37 of 442 gives 8.371 percent inside the interval for the printed 8.4. These bounds were computed, not asserted. No row sat on a rounding threshold.

Table 2 costs were not counted as checks. The printed averages are computed from midpoints of categories that the table does not print (only the collapsed 3+ category appears), and the WHO unit costs are not printed. Table 2 is therefore not recomputable from the printed data. As a derived consistency observation, not a kernel check: for the 30-day health-centre (no beds) row, the printed cost divided by the printed average gives an implied unit cost of 2.44/1.06, 2.41/1.04 and 2.57/1.11 across the three cohorts. The interval that fits all three rounded printed pairs is 2.3014 to 2.3173, so the three cohorts are mutually consistent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is transcription or tabulation of counts into a printed percentage. For each of the six blocks, the counts were assumed to be the printed integers and the denominators the printed respondent totals. The verification asks whether any alternative denominator would be needed to reproduce the printed percentage. Under this test, the printed percentages are reproduced with the printed denominators, so no counterfactual denominator was needed.

No sensitivity threshold is asserted in this report. The printed one-decimal precision defines the acceptance band for each percentage: an exact value must lie within half of 0.1 point of the printed figure. All 48 printed percentages fall inside their bands. Eight cells sit within 0.007 point of a band edge. Each still passes, and each is listed here as a near-threshold row: 698 of 770 (exact 90.6494 percent, 0.0006 point inside the 90.65 edge for printed 90.6); 57 of 637 (8.9482 percent, printed 8.9, margin 0.0018); 31 of 549 (5.6466 percent, printed 5.6, margin 0.0034); 202 of 538 (37.5465 percent, printed 37.5, margin 0.0035); 487 of 550 (88.5455 percent, printed 88.5, margin 0.0045); 78 of 637 (12.2449 percent, printed 12.2, margin 0.0051); 96 of 538 (17.8439 percent, printed 17.8, margin 0.0061); 196 of 442 (44.3439 percent, printed 44.3, margin 0.0061). Four more cells lie at about 0.01 point from an edge. A tabulation that rounded at a different point would change the status of the nearest cell, so these rows should be read as tight, though the printed values match.

## Falsification Checks & Alternative Explanations

The obvious alternative for a clean count reconciliation is that the same table was built from the same underlying numbers, so the arithmetic agreement carries no independent information about the underlying data. That is a limit on what a clean result shows, and it is stated in the limitations below.

A second alternative is that the printed respondent totals were chosen to match the counts. That cannot be tested from the printed table, because the sub-study sample sizes are only given in the text and in Table S2, which was unavailable.

Discrepancies seen but not counted as findings:

1. The Results text gives 1.0 average health-centre visits for postpartum women in the past-30-day window. Table 1 prints 1.06, which rounds to 1.1 at one decimal. The 1.0 reads as a truncation pattern, so it is not counted.
2. The Results text gives retention of 94.5 percent for women and 90 percent for partners through 18 months, with the denominator stated as individuals enrolled in the sub-study. The printed 15-18-month respondent counts give 770 of 927 women (83.1 percent) and 625 of 836 partners (74.8 percent). The higher figures would require a count of retained participants that is not printed, for example one that includes people who answered only the 6-month interview. Table S2 was unavailable, so this mismatch is not counted.
3. The Table 1 row label for the past-30-day visit block reads "3-+" rather than "3+". The values are unaffected, so this is a label typo and is not counted.
4. The Results text gives infant nights in the first month as 0.5, and Table 1 prints 0.45. The value 0.45 rounds to 0.5 under the half-up convention, so this is not counted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN rests on six count-sum reconciliations of Table 1, which the audit brief treats as substantive. These checks confirm that the printed counts, respondent totals and one-decimal percentages agree with one another. They do not test the averages, the confidence-type bounds, the costs in Table 2, the regression models described in the methods, or the retention figures, because those cannot be recomputed from the printed data. Table S1 and Table S2 were not in the cached sources. The unit costs are 2010 WHO-CHOICE estimates converted to 2023 dollars, and they are not printed, so Table 2 could only be compared internally. The verdict describes arithmetic agreement within the printed tables and does not describe the trial results or the accuracy of the underlying self-reported data.
