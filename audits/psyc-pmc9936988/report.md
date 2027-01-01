# AASLD practice guidance on drug, herbal, and dietary supplement-induced liver injury

## Target Work & Canonical Source Anchors

This report covers the AASLD practice guidance on drug, herbal, and dietary supplement-induced liver injury, published in Hepatology (Baltimore, Md.) in 2023 (PMC9936988). The canonical source is the PMC JATS full-text XML for the article. The reviewed content is the article body, its ten printed tables and its figure captions. The supplementary file attached to the article was not downloaded.

The article is a clinical practice guideline. It gives recommendations on the evaluation, causality assessment, monitoring and treatment of idiosyncratic drug-induced liver injury, with background text and tables that summarise published cohorts and registries. Most of its content is qualitative.

## Audited Claims & Verbatim Quotes

The one printed claim that can be recomputed from its own numbers is the statin sentence in the background section: "In the DILIN study, only 22 of 1188 (1.8%) consecutively enrolled patients with DILI were attributed to a statin over an 8-year period." The count, the denominator and the printed percentage are all stated in the same sentence, and the paper describes the denominator as consecutively enrolled patients.

The article also prints cohort percentages in Table 2 beside column sample sizes (DILIN n = 899, Spain n = 843, Iceland n = 96, Latin America n = 311, China n = 25,927), and one text figure: "The incidence of chronic DILI in 598 subjects enrolled into the DILIN was 21% at 6 months".

Table 3 gives odds ratios and control minor allele frequencies, and Table 8 gives AUROC and positive predictive value figures. The remaining tables give classifications, phenotypes, scoring schemes, product lists, intervention doses and acetaminophen management. Each sealed check carries its verbatim source quotation in its source_locator field.

## Deterministic Forensic Verification

Precheck reported no nhst-type statistics (nhst_scanned = 0). The ten tables were opened before the text was read. Tables 1, 4, 5, 6, 7, 9 and 10 hold categories, dosing and qualitative descriptions with no counts or statistics to recompute. Table 3 prints odds ratios and control frequencies without case counts, and Table 8 prints AUROC and predictive values without the underlying counts, so neither can be recomputed. The article is therefore not released: one printed count and percentage pair can be tested, and it fails.

The leads tool reported one count/percentage lead, "22 of 1188 (1.8%)", and zero estimate-versus-interval leads. The lead was checked against the source and sealed.

The sealed check is a contingency check on one printed count. The recomputed value is 22/1188 = 1.852%, which rounds to 1.9% at one decimal. The printed value 1.8% differs from it by 0.0519 points, while half a unit at one decimal is 0.05 points. The check fails and is sealed as CONTINGENCY_MARGIN_IMPOSSIBILITY with tier 3 severity.

Eleven further percentages were tested by the any-denominator rule against the column sample sizes printed in Table 2 and the chronic DILI text figure. They are the DILIN female share (59%) and liver-transplant share (3.7%), the Spain female share (48%) and liver-transplant share (1.5%), the Iceland female share (56%) and liver-transplant share (0%), the Latin America female share (61%) and liver-transplant share (0%), the China female share (49%) and liver-transplant share (0.01%), and the 21% chronic DILI figure for 598 subjects. All eleven reproduce at some whole count. With denominators of several hundred, almost any printed percentage is reachable, so the test is not informative and none of the eleven is sealed.

Rows run: 12 percentage rows in total (one sealed contingency row that fails, eleven hand-tested percentages that reproduce). Sealed: 1 checks, of which 0 reproduce and 1 fail.

## Counterfactual Mechanism & Sensitivity Analysis

The counterfactual analysis tests the two readings that could explain the printed 1.8%. Under the first, the denominator is 1190 rather than 1188 and the count stays at 22. Then 22/1190 = 1.849%, which rounds to 1.8%. Under the second, the count is 21 rather than 22. Then 21/1188 = 1.768%, which also rounds to 1.8%. Neither reading is stated in the article. The article prints 22 and 1188 and describes the denominator as consecutively enrolled patients, so both alternatives contradict the printed text. The check is therefore sealed with the counterfactuals recorded in its proof entry.

A one-decimal rounding of 1.852% gives 1.9% under both half-up and half-even rules, because the value is not at a tie. No alternative rounding convention in common use gives 1.8% from 22 of 1188.

The finding does not change any recommendation in the guideline. The sentence is background text about how rarely statins caused liver injury in one registry. The guideline's recommendations on statin monitoring rest on the cited randomized trials, which the audit did not reexamine.

## Falsification Checks & Alternative Explanations

The table-footnote check confirmed that no Table 2 row or footnote prints a DILIN statin count, so the only printed count for this statement is the sentence itself. The missing-data check quotes the denominator wording, "consecutively enrolled patients with DILI", which states that the 1188 figure is the enrolled cohort. The paper does not mention any exclusions or missing records for this count.

Alternative explanations considered were a different denominator (1190 would fit the printed percentage, but the paper prints 1188), a different count (21 would fit, but the paper prints 22), and a truncation rather than rounding of the percentage. Truncation would give 1.8% for 1.852%, but the article states no truncation convention, so truncation is not a reading the paper supports. None of these is stated in the article, so each remains an explanation the paper does not rule out but also does not state.

Other statements, such as the 1.3% HCV RNA share, the 8% transplantation share in the acetaminophen paragraph, and the 10% to 20% chronic-injury range, print no counts, so they cannot be recomputed and are not sealed.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED because one printed percentage fails its kernel check. The failure is small, at the level of one rounding step, and does not bear on the guideline's recommendations. It is reported as sealed because the threshold in the runbook applies to every deterministic kernel failure.

The verification covers the JATS XML body, the ten printed tables and the printed counts and percentages in the text. It does not cover the supplementary file, the cited primary cohorts, the DILIN source data, or the funding and conflict disclosures. Clinical recommendations are not testable by any kernel mode and are recorded as untested.

The article is a guideline rather than an empirical study, so most of its statements are outside the scope of deterministic recomputation. Nothing in this report is a statement about the authors' intent; each sentence describes printed numbers and their recomputation.

![Mechanism diagram](diagrams/mechanism.svg)
