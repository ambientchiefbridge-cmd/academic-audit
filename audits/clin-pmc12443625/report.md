# Audit Report: Tirzepatide on ingestive behavior in adults with overweight or obesity: a randomized 6-week phase 1 trial.

- Work ID: `clin-pmc12443625`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-025-03774-9`
- PMCID: `PMC12443625`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc12443625` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12443625&retmode=xml` (SHA-256: `aec798402bd40851d50cbaf4867ff226d75190ee82f0e7eb070f7571d5d89978`)
- `ctgov_nct04311411` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04311411` (SHA-256: `3baa14157d884d23c22cc12a873d4ab62047843f62c7fd9dae95c60391dcffe0`)

The study is a 6-week randomized phase 1 trial with three arms: placebo (n = 39), liraglutide (n = 38) and tirzepatide (n = 37), 114 randomized in total. The audited tables are Table 1 (baseline characteristics) and Table 2 (energy intake, body weight and eating behavior), plus the percentages and counts printed in the Results and Safety text. The Extended Data adverse-event table is an image in the cached source and was not read. The supplementary tables were not retrieved. The registry record was used only for its baseline and flow modules.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 counts, percentages and means; the Results and Safety percentages (AE counts 30, 25 and 17 with 81%, 66% and 44%; discontinuations 3, 2 and 2 with 8%, 5% and 5%); the statement that 101 of 114 completed (89%); and the Table 2 baseline body weights. The Table 1 footnote reads, in part, that data are mean (standard deviation) or n (%), and that n is the number of randomized participants in each treatment group. The Table 2 footnote defines its n as participants randomized and receiving at least one dose, and the Results state that all randomized participants received at least one dose.

## Deterministic Forensic Verification

Eight checks are sealed. Seven pass and one fails.

Passing checks: the sex counts and percentages in Table 1 (chk-1); the ethnicity percentages on the printed group sizes (chk-3); the AE percentages in the Safety text (chk-4); and the raw means and SDs of age, weight, BMI and waist circumference in Table 1, each recomputed from the three arm values with the overall SD from the pooled within and between variance (chk-5 to chk-8). Every continuous sibling variable in Table 1 was run, so no continuous row is omitted.

Failing check: the overall BMI percentage for 30 to under 35 kg per m2 (chk-2).

Unsealed comparison: baseline body weight. Table 1 and Table 2 print different baseline means for each arm: 98.2 and 98.7 kg for placebo, 101.1 and 101.8 kg for liraglutide, and 97.6 and 98.2 kg for tirzepatide. The gaps (0.5, 0.7 and 0.6 kg, derived) are larger than rounding allows. Both tables head the columns with the same arm sizes. The Methods, however, say that analyses used "all available evaluable data" and that the number of participants who completed each assessment is shown in Supplementary Table 17, which was not retrieved. The registry record also reports fewer evaluable than randomized participants for its outcome measures (for example 36 placebo and 32 tirzepatide for energy intake). The two tables may therefore average different participants, so this difference is reported and left unresolved.

Not sealed. The discontinuation counts are printed as words (three, two) and were checked by hand: 3/37 = 8.1 percent, 2/38 = 5.3 percent and 2/39 = 5.1 percent (derived), consistent with the printed 8, 5 and 5 percent. Race (Table 1) was checked by hand. Its percentages reproduce on the printed group sizes (for example, 27/37 = 73.0 percent, printed 73; 9/37 = 24.3 percent, printed 24; 83/114 = 72.8 percent, printed 73). Its printed counts sum to 36 in the tirzepatide arm and to 113 overall, against 37 and 114. The block is not stated to be exhaustive, so the count sum is not a conservation check. Table 2 P values, standard errors and degrees of freedom are not printed for the differences, so no nhst or regression check could be run. The differences of printed least-squares means and CI midpoints were recomputed by hand and fall within rounding, with some at the edge of the rounding range (for example, tirzepatide versus placebo at week 6 for body weight: -7.0 - (-0.6) = -6.4 derived, printed -6.5, which is inside the range -6.5 to -6.4). The Table 2 parenthesized percentages are defined as median percentage change and have no stated denominator, so they were not tested.

Near threshold. The BMI overall cell is 37/114 = 32.456 percent (derived), which misses the printed 33 by 0.544 points, against a half-unit of 0.5. No other printed percentage misses its count.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the BMI cell, a printed 33 percent of 114 would require 38 participants (38/114 = 33.3 percent, derived). That count makes the overall BMI column sum to 115 rather than 114, so the printed count of 37 and the printed percentage cannot both hold with N = 114. Using the denominator 111 reproduces 33 percent for that cell (37/111 = 33.3 percent, derived), but it fails the other overall cells: 15/111 = 13.5 percent (printed 13) and 62/111 = 55.9 percent (printed 54).

For ethnicity, the two printed categories sum to 36 of 37 in the tirzepatide arm and 113 of 114 overall. The printed percentages use the full group sizes (36/37 = 97.3 percent, printed 97; 108/114 = 94.7 percent, printed 95, derived). The cached registry baseline lists one tirzepatide participant as Unknown or Not Reported, a row that Table 1 does not print. That accounts for the difference, so the counts were not tested as a complete partition. Race has the same pattern: the registry lists one tirzepatide participant under More than one race.

For baseline weight, the Table 1 overall value of 99.0 equals the n-weighted mean of its arm values (98.97, derived). The Table 2 arm values would give 99.57 on the printed arm sizes (derived), but Table 2 prints no overall value and the number of participants behind each of its baseline means is not stated in the article.

## Falsification Checks & Alternative Explanations

For the BMI cell, a different denominator (111, after excluding three participants) reproduces that cell but not the other overall cells, so it is not an explanation for the whole column. Half-even and half-up rounding give the same result because 32.456 is not a tie. The three BMI counts sum to 114, and the Table 1 footnote defines N as all randomized participants, so no missing-data explanation is available for this block. A rounding or transcription slip in the printed percentage would explain the cell.

For ethnicity, an unlisted Unknown category explains the count sums, as the registry shows. For baseline weight, an analysis limited to participants with evaluable follow-up data could explain the difference between the tables. The article does not confirm or exclude it, and the supplementary table that would settle it was not retrieved.

The sealed defect does not change any treatment comparison reported in the paper, because the primary and secondary comparisons use model-based changes from baseline, not the BMI-category percentages.

## Limitations & Scope of Verdict

The verdict covers the printed text and tables of the open-access article and the cached registry baseline and flow modules. The Extended Data adverse-event table and the supplementary tables were not read or retrieved. The Table 2 P values use mixed-model standard errors that are not printed, so the treatment comparisons were not tested with a kernel check. The overall verdict is FINDING_CONFIRMED with a severity tier of tier3_minor_rounding. The impact on the headline finding is recorded as does_not_affect_headline: the sealed defect is a single descriptive percentage, and it does not change a reported treatment difference.
