# Audit Report: Enjoyment and anxiety in second language communication: An idiodynamic approach

- Work ID: `huma-boudreau-2018-728606`
- Track: `humanities`
- DOI: `10.14746/ssllt.2018.8.1.7`
- Journal: Studies in Second Language Learning and Teaching (2018, 8(1), 149-170)

## Target Work & Canonical Source Anchors

- `pdf_huma-boudreau-2018-728606` (`oa_pdf`): open-access PDF of 22 pages, cached for this audit. The first page title, authors (Carmen Boudreau, Peter D. MacIntyre, Jean-Marc Dewaele) and DOI match the cached work record, so the cached PDF is the intended document.

The study is a descriptive within-person study. Ten university students (7 female, 3 male, aged 19 to 29) who speak French as a second language gave moment-by-moment ratings of their enjoyment and anxiety while watching recordings of an oral interview task and a photo narrative task. Each rating was on a scale from -5 to +5. Ratings were then discussed with each participant in a post-task interview. The quantitative output analysed here is Table 1, which prints one within-person correlation between the two per-second rating series for each participant and task type (20 cells), plus a small number of further correlations and p values in the text. The paper states that traditional significance testing is not appropriate for this descriptive question.

## Audited Claims & Verbatim Quotes

Claims audited:

- Table 1 correlations, for all 20 participant-task cells. Eighteen are negative and twelve have absolute value above .30, as the text states. Counts were computed by hand from the printed values.
- The text's correlations attached to named participants and figures. Most agree with Table 1 under the same task label. Two do not, and those two are sealed as findings (see below).
- The participant age statement: "The age of participants ranged from 19 to 29 (M = 20.8, SD = 2.97)."
- The segment correlations for Participant 8 and the two p values for Participants 10 and 3.

The two sealed mismatches, quoted from the cached PDF:

- Participant 8. The text reads "Although Participant 8 showed an overall negative correlation between enjoyment and anxiety (r = -.33)", and the Figure 4 caption reads "Idiodynamic ratings during the photo narrative activity for Participant 8". Table 1 row 8 reads "8 -.56* -.33*", which places -.56 in the photo narrative column and -.33 in the oral interview column.
- Participant 10. The text reads "data for both Participant 10 (r = .09, p = .06; see Figure 7)", and the Figure 7 caption reads "Idiodynamic ratings during the oral interview ratings for Participant 10". Table 1 row 10 reads "10 .09* -.57*", which places .09 in the photo narrative column and -.57 in the oral interview column.

## Deterministic Forensic Verification

Rows run: 20 Table 1 cells, each read and compared with the text by hand, and 2 text-against-table matched comparisons run through `claim_consistency`, which are the two sealed mismatches. One age-distribution feasibility check was run through `sprite_milp`. Checks sealed: 3 (2 `claim_consistency` mismatches, 1 `sprite_milp` pass).

Each mismatch is a `claim_consistency` matched comparison. Both sides name the same participant and task, so the comparison is the same quantity in two places. Participant 8: text -0.33 against table -0.56, gap 0.23 against a tolerance of 0.01 (two half-units at two decimals). Participant 10: text 0.09 against table -0.57, gap 0.66 against the same tolerance. Both gaps exceed the tolerance, so both fail the kernel.

The age statement was tested with `sprite_milp` using n = 10, integer values from 19 to 29, mean 20.8 (one decimal) and sample SD 2.97 (two decimals). The sum must be 208 and the sum of squares must lie in a narrow window around 4406. By exhaustive search over integer multisets, such a sample exists; for example 19, 19, 19, 19, 19, 20, 20, 21, 24, 28 has sum 208 and sum of squares 4406. The check passes, which shows the printed summary is arithmetically possible for integer ages. It does not show that the ages were integers.

Text-against-table comparisons that agree under the same label: Participant 1 photo -.65 and oral -.87; Participant 5 photo -.56; Participant 2 oral -.09; Participant 3 oral -.07. Participant 6 oral is quoted as -.03 in the text and printed as -.04 in Table 1. The difference is 0.01, which equals the sum of the two half-unit roundings, so it is inside the matched tolerance and is not a finding.

Counted from Table 1 by hand: 18 of 20 cells negative; 12 of 20 with absolute value above .30, all negative; 5 cells with absolute value below .10. All three counts agree with the text.

Unsealed items and reasons. The p values for Participant 10 (p = .06) and Participant 3 (p = .25) cannot be tested because the number of per-second observations per task is not printed, so the degrees of freedom are unknown. The Participant 8 segment correlations have no p values or intervals and no kernel mode applies. Table 1 prints an asterisk on all 20 entries, while its note says asterisks mark values greater than .30; eight entries are at or below .30 in magnitude. This typographic question has no kernel mode and is recorded, not tested.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For the Participant 8 mismatch, the printed text value -.33 would agree with Table 1 only if the photo and oral columns were transposed for this participant. The printed values alone do not identify which label is wrong. If the text label is wrong, the text value belongs to the oral column and the table's photo value of -.56 is correct. If the table column is wrong, the photo value is -.33 and the oral value is -.56. The check does not decide between these readings, and the figure images were not read.

For the Participant 10 mismatch, the text value .09 agrees with the table only if the text's oral label is wrong and the value belongs to the photo column. The text's description of Participant 10 as near zero points the same way, but the figure caption names the oral interview. Neither mismatch changes the sign pattern of the table, because no reading removes the negative values that dominate the rest of the table. Neither changes the headline that the within-person relationship varies across participants and tasks.

## Falsification Checks & Alternative Explanations

The rerun on the printed values is the kernel's matched tolerance, which allows only the sum of two half-units. No reading of the two values within rounding brings either pair into agreement, so the mismatch is not a rounding difference. The paper does not state a denominator, df or correction for these correlations, and none applies to a plain correlation between two series, so no benign alternative of that kind clears either check.

The authors describe the analysis as descriptive and state that significance testing is not appropriate, which is consistent with the absence of p values in Table 1. The two mismatches are therefore not explained by a test choice. They are explained only by a label error, either in the text and caption or in the table columns. The paper does not rule that out, so both checks remain sealed as mismatches. The sprite check is not affected by either label, because it uses only the age summary.

## Limitations & Scope of Verdict

This audit used the cached PDF text and its table as extracted. The figure images were not read, so the audit cannot say which label, in the text and caption or in the table, is correct for Participants 8 and 10. The per-second observation counts are not printed, so the p values for Participants 10 and 3 and the segment correlations were not recomputed. The age check tests only arithmetic feasibility of the printed summary for integer ages; it does not verify the ages. The verdict FINDING_CONFIRMED refers to the two sealed mismatches in Table 1 and the accompanying text. It does not assess the qualitative interview material or the study's conclusions about emotion in second language communication.
