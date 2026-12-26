# Audit Report: Inspiratory muscle training for chronic critically ill patients: a systematic review and meta-analysis of randomized controlled trials.

- Work ID: `clin-pmc12266845`
- Track: `clinical-trials`
- DOI: `10.31744/einstein_journal/2025rw1134`
- PMCID: `PMC12266845`
- Journal: Einstein (São Paulo)

## Target Work & Canonical Source Anchors

The target is a 2025 systematic review and meta-analysis by Chagas and colleagues in *Einstein (São Paulo)* on inspiratory muscle training (IMT) for chronic critically ill patients. It pools seven randomized controlled trials with 390 participants, all in the abstract and Results. The canonical source is the open-access JATS XML `pmc_pmc12266845` (`jats_xml`), with supplementary Tables 1S to 9S included in the XML. The article's five figure images (PRISMA flow chart, two forest plots, supplementary risk-of-bias and subgroup figures) were not retrieved, and the cache holds no image files for them. Registry records are in the source snapshot for the ClinicalTrials.gov studies listed in Table 5S; they were used only to resolve the identifier in reference 5.

## Audited Claims & Verbatim Quotes

The main quotations used in the checks are these.

- Results, duration of mechanical ventilation paragraph: "One study 37 (n=104 participants) investigated two interventions (automatic and manual IMT) in addition to the control treatment".
- Table 1, Roceto Ratti et al. (2022) row: "Roceto Ratti et al. (2022) (37) Brazil 78".
- Results, study characteristics: "The sample sizes ranged from 10 to 101 participants."
- Abstract and Results: "Seven studies (n=390 participants) were included in the analysis."
- Table 1, da Silva Guimarães et al. (2021) row: "Gender, (M/F), n (%) = Experimental Group: 24 (50) / 24 (50), Control Group: 25 (47) / 28 (53)".

Other statements checked are listed with their reasons in the inventory and in the falsification section below. Quotations are verbatim from the JATS text.

## Deterministic Forensic Verification

Two checks were sealed. Check chk-1 is a claim-consistency comparison of the study 37 sample size, printed as 104 in the Results text and as 78 in Table 1. The two values are the same quantity, the number of participants in one study, and they differ by 26, which exceeds the combined rounding tolerance of 1.0. The check fails. Check chk-2 is a contingency reconciliation of the da Silva Guimarães gender rows. Each arm's row total is the sum of its two printed counts (24 + 24 = 48 and 25 + 28 = 53, derived). The printed percentages 50, 50, 47 and 53 reproduce to the printed precision (50.0, 50.0, 47.2 and 52.8, derived), and the arm totals sum to the printed 101 (derived). The check passes.

Rows run: 22 inventory rows, covering the abstract, Table 1, Tables 6S, 8S and 9S, the Results text, and the Discussion. Of these, two rows are discrepancies tied to chk-1, one row is a pass tied to chk-2, five count-only rows reconcile to printed totals and were marked explained rather than sealed, one row is a figure that was not retrieved, and 13 rows were not sealed, each for the reason given in the inventory. Substantive checks: one (chk-2). The paper prints no p-values, so no nhst or regression check applies.

Rows near a threshold or missing: the Table 9S usual-care strength row (252 participants against 270 in Table 1 for the four RCTs), the duration-of-MV row (166 against 169), and the usual-care MD of 10.41 cmH2O against the Results MD of −8.37. These are listed as not sealed in the falsification section.

Printed, derived and figure values are kept separate. Printed values are read from the text, tables and abstract. Derived values are sums, differences, CI midpoints and implied z values, which are computed by hand. No value was read off a figure image, because none was retrieved.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is one study's participant count. If the study 37 count is 78, as Table 1 prints, the paper's total of 390 across the seven studies holds exactly (derived sum 390) and the stated range of 10 to 101 is satisfied. If the count is 104, the total becomes 416 (derived) and the maximum sample size exceeds the stated range. Either count changes the MV-duration summary: with 78, the three studies in the MV-duration row total 169 against a printed 166 (derived), and with 104 they total 195 (derived). The printed 166 therefore does not match either value exactly, which is recorded as an unsealed row.

The kernel tolerance for this check is one participant (half a unit on each side at zero decimals), and the difference is 26, so the sensitivity threshold is well outside the rounding band. No plausible one-digit change links 78 and 104.

Study 37 also enters the pooled strength analysis (the Results name four studies, 31, 32, 34 and 37, in that analysis), so a different sample size could change the pooled weights. The paper prints no arm sizes for study 37, so its effect on the strength estimate cannot be computed here. The headline impact is therefore recorded as unclear pending review. The finding is sealed as provisional, severity tier 2 (table arithmetic).

## Falsification Checks & Alternative Explanations

For chk-1 the required falsification fields are recorded. The matched context is that both values give the number of participants in study 37, all arms combined and unadjusted. The alternative explanations were tested in turn. First, 104 might be the number enrolled and 78 the number analysed, but the paper does not say so, and it describes 104 and 78 with the same label. Second, the 104 could be an intended figure that was misprinted in Table 1, but the two numbers do not differ by a single digit, and the paper's own range and total both match 78. Third, the study might be described in the Results with a different population, but the sentence and the table row describe the same study by its reference number, 37.

For chk-2 the methods quote is the printed gender row, which states that each arm's percentages are printed beside its counts. The denominators are the row sums, which is the reading the printed percentages reproduce.

Items listed as not sealed, each with its reason:

- Table 9S usual-care strength, 252 participants (4 RCTs). The four studies in the strength analysis total 270 in Table 1. The analysed n per outcome is not stated, so an 18-participant gap cannot be called deterministic from this paper.
- Table 9S duration of MV, 166 participants (3 RCTs). The three studies total 169 in Table 1. Analysed n is not stated; the 3-participant gap is recorded only.
- Table 9S usual-care strength MD of 10.41 cmH2O lower (CI 19.48 to 1.34 lower). The abstract and Results give MD −8.37 (CI −15.21 to −1.52) for the same comparison, the same outcome and the same four studies, and the Results sentence cites Table 9S. The estimates differ by 2.04 and both interval limits differ too (derived), far beyond rounding. Each interval is centred on its own estimate (derived midpoints −8.365 and 10.41), so a single misprinted digit does not explain the difference. Both intervals exclude zero, so the direction and significance are the same. It is not sealed for a technical reason: the table prints an unsigned number followed by the word "lower" and the text prints a signed number, and the binding format accepts only values exactly as printed, so a matched check would have to compare numbers on different sign conventions. This is a discrepancy in the headline strength estimate, and it is the most consequential open item in this report.
- Results, significant increase for more than 50 repetitions (MD −10.88; 95% CI −22.03 to 0.26). The printed CI includes zero. No kernel mode tests a significance word against a CI.
- Results, "the effect was not significantly different when comparing the IMT and usual care groups". This sentence contradicts the primary IMT versus usual care result in the same paragraph, and the subgroup it refers to is not named.
- Results, initial training load "between 20 and 40% of MIP". Table 8S prints 50% for Melo and 30 to 50% for Van Hollebeke. The claim is a range, so the single-value matched mode does not apply.
- Table 1 gender percentages for Condessa (23 (51) and 28 (60) against 77 participants). The arm sizes are not printed. If the percentages are of arm sizes that sum to 77, no split fits both, since 23 at 51% implies 45 and 28 at 60% implies 47 (derived sum 92). The denominator is not stated, so it is not sealed.
- Table 1 gender percentage for Melo (75% of 10 participants) and Table 7S polytrauma share (58%). Neither 7.5 nor 5.8 is an integer count of the 10 participants, but no denominator is printed, so the row is not sealed.
- Table 1 gender percentages for Roceto Ratti (59/40, 70/29, 81/18). Each pair sums to 99, which two complementary rounded percentages of one group cannot give. Missing gender data are not stated, and group sizes are not printed.
- Registry identifier. Table 5S and the URL in reference 5 give NCT03240263, while the reference text gives NCT03240363. The registry record for NCT03240263 is titled "Inspiratory Muscle Training in Difficult to Wean Patients", which is the title in reference 5, so the table identifier is the one that resolves. This is an identifier, not a numeric result, so no kernel check applies.
- Discussion, "preliminary results of reduced MV duration". The Results report no pooled MV-duration estimate and describe one study by its medians and two others as slight or no difference. The statement is qualitative.

## Limitations & Scope of Verdict

This verdict covers the printed counts and statements in the JATS text and the supplementary tables that appear in the XML. The figure images, the forest plots and the PRISMA flow chart were not retrieved, so no pooled estimate was recomputed from study-level data. The verdict rests on one sealed failing check (chk-1), a one-count text-table contradiction, and one passing contingency reconciliation (chk-2). Counts of unclear denominator were not sealed. The overall verdict is FINDING_CONFIRMED, provisional. Its effect on the pooled strength estimate is unclear, because study 37 enters that analysis and its arm sizes are not printed. Other discrepancies, particularly the two printed values of the usual-care strength MD (−8.37 in the abstract and Results, 10.41 lower in Table 9S), remain unsealed. The paper does not say which of the two is the final pooled estimate.
