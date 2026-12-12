# Audit Report: Results of the E-intervention for Protein Intake and Resistance Training to Optimize Function (E-PROOF) study among older cancer survivors.

- Work ID: `clin-pmc13818880`
- Track: `clinical-trials`
- DOI: `10.1016/j.jgo.2026.102982`
- PMCID: `PMC13818880`
- Journal: Journal of geriatric oncology

## Target Work & Canonical Source Anchors

The canonical full-text source is the PMC JATS XML for PMC13818880, retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13818880&retmode=xml` with SHA-256 `a61b44635bb41842b596631e74b433397be62398f4c2067aa5277639067465dc`. The registry record is `NCT06016725`, retrieved from `https://clinicaltrials.gov/api/v2/studies/NCT06016725` with SHA-256 `3b5da7b1e6508c812e552941d66ec3f12d101e3bd10afdceb90b516d786ab7b1`. The report presents the E-PROOF randomized trial of a protein-intake and resistance-training intervention against an attentional-control arm among older cancer survivors. The only table in the cached full text is Table 1, the baseline characteristics of the 75 randomized participants, with 38 in the intervention arm and 37 in the attentional-control arm. The precheck recorded one table and three figures. No figure image value was used in any check.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in Table 1, and the arm sizes stated in its column headers, which read "Total sample (N = 75)", "Intervention (n = 38)", and "Attentional Control (n = 37)". The methods section describes the comparison arm with the verified sentence: "Attentional control participants received counseling on stretching and general healthy eating." The abstract reports a retention figure: "The program had an 83% retention rate (62/75 participants)". The abstract also reports a between-arm comparison of change with "p = 0.69", which is not recomputed here because the paper does not print the standard deviations or the model needed to reproduce it.

The table itself is quoted in the falsification fields, one block per check. For example, the sex block reads "Female 52 (69.3) 26 (68.4) 26 (70.3) Male 23 (30.7) 12 (31.6) 11 (29.7)". The stage block contains the row "III/IV 12 (16.0) 4 (10.5) 8 (21.6)" followed by a separate row "IV 2 (2.7) 2 (5.3) 0 (0.0)". The two rows are treated as mutually exclusive categories because the printed counts sum to the printed totals only under that reading.

## Deterministic Forensic Verification

Six blocks were checked with the `contingency` kernel. Each block was entered as a table of printed counts with the printed row totals and, where the categories are single-select, the printed arm totals. Every printed percentage in the block was passed as an item with its count, its denominator, and its printed value at one decimal place. Race was entered without column totals because the question was select-all-that-apply and the category counts do not sum to the arm sizes.

All six blocks returned `REPRODUCED_CLEAN` with no anomalies. The sex block reproduces its row totals of 52 and 23 and its column totals of 38 and 37. The education block reproduces row totals of 4, 22, 26, and 23. The income block reproduces row totals of 19, 25, 25, and 6. The stage block reproduces row totals of 31, 30, 12, and 2. The cancer-type block reproduces row totals of 53, 3, and 19. In total, 60 printed percentages were recomputed. The largest absolute difference between an exact recomputed percentage and its printed value is 0.0474 percentage points, and each printed value lies within its one-decimal rounding bound.

The abstract retention figure was also recomputed by hand. The fraction 62 of 75 equals 82.67 percent, which rounds to the printed 83 percent. This is a derived check and was not entered as a kernel check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a comparison of each printed percentage with the value implied by its printed count and printed denominator. A printed value at one decimal place has a rounding bound of plus or minus 0.05 points around the exact value. The sensitivity question is whether any printed percentage would fall outside its bound if one count were changed by one. For the sex block, a count of 26 in the intervention arm gives 68.4 percent, and a count of 27 would give 71.1 percent, which is far from the printed value. The table therefore pins each count to a narrow range, and each printed percentage fixes its own count. The bound statement is computed here, not assumed: the 60 printed percentages each reproduce within the one-decimal rounding bound, with a maximum absolute deviation of 0.0474 points.

## Falsification Checks & Alternative Explanations

Each check carries the methods quote about the comparison arm as its falsification field. The alternative explanations considered were a transcription error in one cell, a different denominator for a percentage, an overlap between the stage categories "III/IV" and "IV", and a difference between the arm sizes stated in the text and in the table. A single transcription error would produce a row or column sum that fails to match its printed total, and none did. The denominators used are the printed arm sizes and the printed total of 75, and each printed percentage reproduces with one of them. The stage labels "III/IV" and "IV" read as overlapping in wording, but the printed counts sum to the total of 75 only if the two rows are disjoint, so the table is treated as printed. The paper does not define the labels, and that ambiguity was recorded and not counted as a defect.

## Limitations & Scope of Verdict

The audit covers the single baseline table and the abstract retention figure. The between-arm comparison of change with p = 0.69 was not recomputed, because the paper does not print the standard deviations, the model specification, or the individual data needed to reproduce it. The outcome tables of the trial, which appear in the full report and not in this cached text, were not available, and no supplementary material was present in the cache. The race row is select-all-that-apply, so its totals were checked only at the category level. The registry record NCT06016725 was retrieved and recorded in the source anchors, but no registry field was compared with a printed value. The verdict is REPRODUCED_CLEAN for the six baseline blocks and does not extend to efficacy, safety, or the adherence and retention analyses beyond the abstract figure. Every number in this report is either printed in the source, derived from printed values by the kernel or the arithmetic above, or identified as not recomputed.
