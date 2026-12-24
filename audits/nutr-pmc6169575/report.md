# Audit Report: Long-term outcomes of a phase I study of agonist CD40 antibody and CTLA-4 blockade in patients with metastatic melanoma

- Work ID: `nutr-pmc6169575`
- Track: `nutrition-epi` (scaffold label; the paper is an oncology phase I trial, and the track label was not changed)
- DOI: `10.1080/2162402x.2018.1468956`
- PMCID: `PMC6169575`
- Journal: Oncoimmunology (2018)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text `pmc_pmc6169575` (SHA-256 `1340376134934067bccd8d523d500c8f7ed32065489fcebdaf50597467ce91e4`). The registry record `ctgov_nct01103635` (NCT01103635) is listed in the snapshot, but no registry comparison was run for this audit, so no statement is made about registered outcomes. The paper reports 24 patients enrolled between March 2010 and December 2012. Its two tables are Table 1 (patient characteristics) and Table 2 (adverse events in cycle 1). The paper has four figures, which were not examined. Table 2 is the only table with percentages whose denominator is a printed total that is not the patient count.

Two numbers anchor the adverse-event analysis. The any-grade column has a printed TOTAL of 143 events, and the grade 3 or higher column has a printed TOTAL of 12 events. Both printed totals are the denominators that the column percentages are labelled as "% of all events".

## Audited Claims & Verbatim Quotes

The enrolment sentence reads "24 patients with metastatic melanoma were enrolled". The prior-treatment sentence reads "Fifteen patients (62.5%) had been previously treated for metastatic melanoma, and nine (37.5%) of those had had previous immunotherapy". The Table 1 rows used in the audit are ECOG score (17 with score 0, 7 with score 1), Stage at diagnosis (IV-a 6, IV-b 7, IV-c 11), LDH at initiation (17 within normal range, 7 above the upper limit), and BRAF V600E status (Present 7, Not Present 12, Unknown 5). The Table 2 total row reads "TOTAL 143 (100) 12 (100)".

Table 1 prints the Not Present BRAF cell as "12 (SO)". The letters "SO" appear where a percentage is expected. The kernel cannot bind that cell, so no percentage was tested for it. The count 12 is printed and was used. The text gives "Twelve (50%) of the patients were BRAF wild-type", which the audit did not test against the table.

## Deterministic Forensic Verification

Six `contingency` checks were run and all six are sealed. Four are count-sum reconciliations on Table 1 whose printed percentages reproduce: `chk-t1-ecog`, `chk-t1-stage`, `chk-t1-ldh` and `chk-t1-braf`. These are substantive and all return REPRODUCED_CLEAN. Together they test 9 printed percentages. The BRAF row tests two of its three printed percentages, because the Not Present cell does not print a number.

Two checks fail and are sealed as FINDING_CONFIRMED with a Tier 2 severity:

1. `chk-t2-any-grade-pct`: 61 printed rows in the any-grade column, with counts summing to 143. The kernel reports 11 rows whose printed percentage differs from count/143 at the printed precision. The rows are Fatigue 12 (9), Pruritus 5 (4), Constipation 9 (7), Cytokine release syndrome 20 (15), and seven rows printed as 2 (2): Hypothyroidism, Mucositis, Nausea, Vomiting, the two upper airway and bladder infection rows, and Back. The derived values are 8.39, 3.50, 6.29, 13.99 and 1.40 respectively.
2. `chk-t2-grade3-pct`: 9 printed rows in the grade 3 or higher column, with counts summing to 12. The kernel reports all 9 rows. Hypotension 1 (6), Death 1 (6), Other (hypopituitarism) 1 (6), ALT elevated 2 (13), AST elevated 1 (6), Diarrhea 3 (19), GI hemorrhage colon 1 (6), GI hemorrhage stomach 1 (6) and Cytokine release syndrome 1 (6) all fail. The derived values from count/12 are 8.33, 16.67 and 25.00 for the counts 1, 2 and 3.
Row count and seal count: 6 checks run and 6 sealed. They cover 9 printed Table 1 percentages and 70 printed Table 2 percentages (61 in the any-grade column and 9 in the grade 3 or higher column). The percentages in the two Table 2 columns are the main findings. The paper's reported totals agree with the counts: the any-grade counts sum to 143 and the grade 3 or higher counts sum to 12.

One prose percentage needs its denominator read from the table. The sentence "nine (37.5%) of those" follows the statement that 15 patients had been previously treated, and 9 of 15 is 60%. Table 1 prints the same row as 9 (37.5), next to 15 (62.5) for any previous treatment, so both percentages are shares of all 24 enrolled patients, and 9/24 = 37.5% reproduces. The wording is ambiguous, but the table defines the denominator, so it was not sealed as a finding.

Other printed values were checked by arithmetic and matched, but they are not sealed because the kernel has no check type that tests them: 54% women (13 of 24 is 54.2), 12 (50%) BRAF wild-type (12 of 24 is 50.0), 5 (21%) not tested (5 of 24 is 20.8), 20 (83.3%) with cytokine release syndrome (20 of 24 is 83.3), and enrolment by dose level 3 + 3 + 16 + 2 = 24.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed any-grade percentages fit a denominator near 130 to 133, not 143. At a denominator of 133, 60 of the 61 printed values reproduce, and Rash 6 (4) is the one exception (6/133 = 4.51). At 143, 50 of 61 reproduce. No single integer denominator reproduces all 61 printed values. The printed grade 3 or higher percentages reproduce exactly from a denominator of 16 (1/16 = 6.25, 2/16 = 12.50, 3/16 = 18.75). That is 4 more than the printed total of 12, and it is not explained by any footnote.

Two tolerances were applied. The contingency kernel flags a percentage when its printed value is not the rounded value of count/denominator at the printed precision, so a difference of about half a unit is enough to flag a row. Under a more lenient 2 x half-unit tolerance (a difference greater than 1.0 percentage point), only Cytokine release syndrome 20 (15) stays flagged in the any-grade column, at 13.99 against 15 (a difference of 1.01 points), and all 9 grade 3 or higher rows stay flagged, with differences of 2.33, 3.67 and 6.00 points. These are the sensitivity bounds. The rows that the strict kernel flags but the lenient tolerance clears are Fatigue (difference 0.61), Pruritus (0.50), Constipation (0.71), and the seven rows printed as 2 (2) (each 0.60). These rows are listed here because they sit near the threshold.

The Results text repeats three of the any-grade percentages: fatigue 9%, constipation 7% and headache 5%. Out of 143 events these are 8.4%, 6.3% and 4.9%, so the first two carry the same mismatch into the text.

## Falsification Checks & Alternative Explanations

Alternative denominators were tested and none clears a finding. For the any-grade column, denominators of 130 to 133 reduce the kernel anomalies from 11 to 1 (Rash 6 (4)). The paper does not state such a denominator, and the printed TOTAL row reads 143 (100). A rerun cannot clear the check without a footnote that defines the denominator. For the grade 3 or higher column, a denominator of 16 reproduces all 9 printed percentages. The paper does not footnote this, and the printed TOTAL row reads 12 (100). So the finding stands. The one note following Table 2 reads "Liver function test abnormalities were observed on day 8, fully resolving in each patient by day 22." It does not define a denominator, so table_footnotes_checked was set to true with no clearing footnote.

Table 1 statements that were not sealed are consistent with the printed counts and are not treated as discrepancies. The "SO" cell is discussed above and cannot be bound by the kernel. No retraction, expression of concern, or public scrutiny was surfaced by precheck (`prior_scrutiny_leads` empty).

## Limitations & Scope of Verdict

This audit covers the two tables and the arithmetic that the kernel can test on their printed counts and percentages, plus the prose percentages discussed above. The paper's primary outcomes (overall survival, response rates and toxicity-grade statistics in the text) were not recomputed, so the headline finding of the paper is not assessed. The registry record was not compared with the publication. Figures 1 to 4 were not examined. Supplementary material was not examined. The track label in the scaffold (nutrition-epi) does not match the content of the paper, and the label was not changed in this audit. The verdict is limited to the internal arithmetic of the printed adverse-event and baseline tables, and it does not assess whether the percentages were computed by the authors with a different denominator than the one printed. The two sealed findings are classified Tier 2 table arithmetic and are marked as not affecting the headline claim. The overall verdict is FINDING_CONFIRMED.
