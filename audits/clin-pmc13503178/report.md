# Audit Report: Feasibility of the Golf Recreational Exercise for Enhanced Survivorship in prostate cancer survivors undergoing hormone therapy.

- Work ID: `clin-pmc13503178`
- Track: `clinical-trials`
- DOI: `10.3389/fonc.2026.1844481`
- PMCID: `PMC13503178`
- Journal: Frontiers in oncology

## Target Work & Canonical Source Anchors

- `pmc_pmc13503178` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13503178&retmode=xml` (SHA-256: `b81fb1042a1d82cb32fb78ac6743ac09ef89cd87b84e70955fdc78681ae92f7e`)
- `ctgov_nct06500169` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06500169` (SHA-256: `689f9f19613d7aa110e1e7ecd62ff99b5213cda5ff5e7e402b4f89123ab73f97`)

The target is a single-arm, within-subjects feasibility study of a golf-based recreational exercise program for prostate cancer survivors on hormone therapy. It used a 5-week delayed-entry control period followed by a 10-week intervention, with twice-weekly 90-minute group sessions. The printed participant flow is 15 enrolled, 11 who started the intervention, and 10 who completed it. Participants were placed in 3 groups of 5, and the methods state that each group was scheduled for 20 training sessions.

The audit used the PMC JATS full text, which contains 2 tables and 4 figure references, and the ClinicalTrials.gov record for NCT06500169 as anchors. Figure images were not read. Every value used in a check comes from a table cell or from running text. The registry record was retrieved for its dates, and no statistic from it enters a check. The publication timeline printed in the article is received 2026-04-01, accepted 2026-07-17 and published 2026-08-11.

## Audited Claims & Verbatim Quotes

Three printed items were tied to checks. Table 2 reports session attendance as 180 of 200 sessions, shown as 90%. Table 2 reports session activity adherence as 15925 of 16110 minutes, shown as 98.9%. Table 2 lists missed-session reasons of 6, 5, 4, 3 and 2, which are Work/business, Family, Medical, Unrelated injury or sickness, and Other. The Methods state that each group was scheduled for 20 sessions, and the Results state that 10 of the 11 participants who started completed all study procedures. The Methods also state that attendance and session logs were the source of the adherence rate.

Each of these items was located with the `desk.py quote` tool, and the verified locators are stored in `proof.json`. The two substantive checks use the two Table 2 ratios as printed. The Table 2 locator for the first check is the `T2` table-wrap, and the locator for the second check is the same table-wrap at the activity row.

## Deterministic Forensic Verification

Check chk-1 (`contingency`, verdict REPRODUCED_CLEAN) takes the printed attendance ratio. The exact value of 180/200 is 90.0%, so the printed 90% reproduces with zero rounding offset. The row-total test in the same check uses 20 as the second cell, which is derived as 200 minus 180. The 20 also equals the printed missed-session reasons, 6 plus 5 plus 4 plus 3 plus 2, which sum to 20. The denominator of 200 equals the 10 completers multiplied by the 20 scheduled sessions, and both of those factors are printed. The substantive content of this check is the printed percentage. The row-total arithmetic is recorded for completeness and does not add independent evidence.

Check chk-2 (`contingency`, verdict REPRODUCED_CLEAN) takes the printed activity ratio. The exact value of 15925/16110 is 98.8516%, and the printed 98.9% reproduces at one decimal. The derived rounding interval for a printed 98.9 is 98.85 up to but not including 98.95. The exact value sits 0.0016 points above the lower bound, so the reproduction is narrow on that side. The second cell of 185 is derived as 16110 minus 15925 and is not printed.

Both checks returned no anomalies in the kernel, and both are counted as substantive verified checks. The Table 1 counts also reconcile to the stated group sizes. The started group's race categories are 5, 5 and 1, which sum to 11. The not-started group's race categories are 2, 1 and 1, which sum to 4. The discontinuation reasons are 1 for the started group and 2, 1 and 1 for the not-started group. The 4 not-started plus the 11 started equals the 15 enrolled. These reconciliations use counts only, with no printed percentages, so they were not entered as checks.

Printed statistics that were not recomputed are the PACES-8 means and standard deviations (52.9 plus or minus 3.5, 53.5 plus or minus 2.4, and 54.8 plus or minus 1.5), the satisfaction means (26.3, 26.2 and 27.1), and the continuation-item mean of 6.4 with a standard deviation of 1.5. Per-phase sample sizes for these scales are not printed. The Results text also reports a willingness-to-recommend mean of 7 with a standard deviation of 0, which is consistent with 10 identical responses of 7 but is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed participant flow and the two printed ratios. Under round-half-up rounding at a denominator of 200, the numerators that print as 90% are 179 and 180, so the printed 180 is the centre of the window. A different denominator changes the result. If the 11 starters rather than the 10 completers were used with 20 sessions each, the denominator would be 220 and the attendance would be 180 divided by 220, which is 81.8%. The printed 90% does not reproduce on that denominator, and the paper states that the figure refers to completers.

At a denominator of 16110, the numerators that print as 98.9% under round-half-up rounding run from 15925 through 15940 inclusive, which is 16 integers. The printed numerator of 15925 is therefore the lowest value consistent with the printed percentage. If the denominator were instead 90 minutes multiplied by 20 sessions and by 10 completers, which is 18000, the same numerator would give 88.5%. The printed 16110 is smaller than 18000 by 1890 minutes, which is 1611 minutes per completer against 1800 minutes per completer for the full scheduled sessions. The paper does not define the prescribed-minute denominator, so this gap is recorded and not counted as a finding.

## Falsification Checks & Alternative Explanations

Each check carries a methods quote, which is the Methods sentence stating that adherence was assessed through attendance records and session logs, and that activity adherence tracked minutes missed from prescribed activities. The falsification fields for a clean verdict are satisfied by those quotes.

Alternative explanations for the two printed ratios were tested by changing the denominator and the rounding convention, as described above. The 90% attendance figure does not reproduce with the starter denominator of 220. The 98.9% minutes figure reproduces only for numerators in the 15925 to 15940 window at 16110, and it does not reproduce with the 18000 denominator. The completer denominator is the only one among those tested that reproduces the printed attendance figure, and the paper says it describes completers, so the alternative does not explain the printed value.

The continuation-item statistic was tested separately and is not counted. The item is a 7-point scale, so the reported mean of 6.4 and standard deviation of 1.5 can be tested only if the sample size is known. The sample size is not printed. The Results text states that 10 participants completed the program, and under an assumed sample of 10 with the sample standard deviation (denominator n minus 1), a brute-force enumeration over all multisets of ten integers from 1 to 7 finds no set that reproduces both 6.4 and 1.5 at the printed rounding. Under the population standard deviation (denominator n), exactly one set reproduces both, namely one response of 2, one response of 6 and eight responses of 7. That set is consistent with the Results statement that only one participant answered "unlikely". This result depends on the unprinted sample size and the unprinted standard deviation convention, so it is recorded here as a discrepancy and is not a finding.

The rounding interval for the printed attendance figure is also sensitive to the boundary convention. Under round-half-even at 200, the numerator 181 would also print as 90%, which does not change the conclusion for the printed 180.

## Limitations & Scope of Verdict

The verdict covers two printed Table 2 ratios and their arithmetic relation to the printed denominators. It does not cover the PACES-8 and satisfaction statistics, which are printed as means and standard deviations without per-phase sample sizes. It does not cover the continuation-item statistic, whose sample size and standard deviation convention are not printed. No individual-level data were available, so no distributional test or integer-consistency test was run on the continuous demographic values in Table 1.

The GRIM test was not run on the Table 1 means. The started group has 11 participants, and the rules exclude GRIM at one decimal for samples of 10 or more. The not-started group has 4 participants, but the article does not state that age, height or mass are integer-valued, so the integer assumption behind GRIM is not established. The supplementary table referenced in the Results was not reviewed, and the four figures were not read as images.

The registry record shows a start date of 2023-09-01 and a first-submission date of 2024-05-24, which is 266 days after the start date. The article prints a recruitment window that begins in January 2024. The registration therefore postdates the printed start of recruitment. This is recorded as an observed date relation. It is outside the statistical checks and is not counted as a finding.

The overall verdict REPRODUCED_CLEAN means that the two substantive checks reproduced at the printed rounding. It does not assess the design, the choice of outcomes, the qualitative analysis, or the conclusions about feasibility.
