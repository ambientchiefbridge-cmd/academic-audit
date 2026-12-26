# Audit Report: Costs and benefits of early access to new cancer drugs through the US Food and Drug Administration's accelerated approval pathway: retrospective observational study and economic evaluation.

- Work ID: `appl-pmc12718571`
- Track: `applied-econ`
- DOI: `10.1136/bmjmed-2025-001934`
- PMCID: `PMC12718571`
- Journal: BMJ medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc12718571` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12718571&retmode=xml` (SHA-256: `6bbf7e20b46311d3556768ed92220d92d4411d31e8a3c6768071f5c82f808afe`)

The target is a retrospective observational study and economic evaluation published in BMJ medicine (2025). It estimates the life years gained and the additional Medicare spending from early access to cancer drug indications that received FDA accelerated approval between 2012 and 2020. The paper reports 90 indications after excluding seven indications for which Medicare spending data were unavailable. Its single table (Table 1) gives indication counts, accelerated approval status and the availability of an overall survival benefit, each with a percentage of n=90. The text reports Medicare beneficiary counts over a denominator of 178 708, life-year totals over 76 164, and additional spending of $20.1bn. The canonical source is the JATS XML full text listed above. The supplemental appendix listing the indications was not retrieved.

## Audited Claims & Verbatim Quotes

Three claim groups were audited. The first is Table 1, where each block of percentages was recomputed from its printed counts over the printed n=90. The second is the beneficiary and life-year percentages in the Results text. The third is the count of converted indications without an overall survival benefit, which the Results state in two places.

The Table 1 quote used for the accelerated-approval block is "drug indications included in study Indications (n=90) No (%) Accelerated approval indication Lymphoma 15 (16.7) Lung cancer 13 (14.4) Leukaemia 9 (10.0) Urothelial carcinoma 8 (8.9) Breast cancer 6 (6.7) Melanoma 6 (6.7) Multiple myeloma 5 (5.5) Hepatocellular carcinoma 4 (4.4) Other * 24 (26.7)". The status block quote is "Ongoing 23 (25.6) Withdrawn 16 (17.8)", and the overall survival availability quote is "Evidence of overall survival benefit 27 (30.0) No evidence of overall survival benefit 30 (33.3) Unknown 33 (36.7)".

For the text discrepancy, the first Results quote reads "15 indications showed no overall survival benefit and the overall survival benefit of the remaining 11 indications was unknown", and the second reads "found evidence of no overall survival benefit for 30 (33.3%) indications, including 11 that were converted to regular approvals."

## Deterministic Forensic Verification

Five checks are sealed in proof.json. Three are contingency checks on Table 1 that reproduce: the eight passing accelerated-approval rows (`chk-t1-accel-pass`), the status block (`chk-t1-status-pass`) and the overall survival block (`chk-t1-os-pass`). Each row's printed percentage was recomputed from its count over 90, with the counts also summing to 90. One contingency check is a finding: the multiple myeloma row (`chk-t1-mm-5pct`) prints 5 (5.5). The exact value is 5/90 = 5.556%, which rounds to 5.6 at one decimal. The printed value lies 0.056 from the exact value, beyond the 0.05 half-unit. The fifth check is a claim-consistency mismatch (`chk-text-converted-no-os`): 15 versus 11 for the converted indications without an overall survival benefit, a gap of 4 against a tolerance of 1.

Rows run: 15 Table 1 percentage cells (nine accelerated-approval rows, three status rows and three overall-survival rows), plus the two Results-text sentences that state the converted-indication count. Rows sealed: 5 checks covering the 15 percentage cells and the one text comparison. Sealed rows that fail: 1 (multiple myeloma). Sealed rows that pass: 3 contingency checks covering 14 printed percentages.

Rows that do not seal, with the recomputed values. These are deterministic discrepancies that the binding gate could not read, because their counts are printed with a thin-space thousands separator and the gate accepts only plain digits or a two-operand sum:

- Results, withdrawn beneficiaries: 30 374 (18.0%). Recomputed 30 374 / 178 708 = 16.996%, which rounds to 17.0. The abstract prints "Seventeen per cent", which agrees with the recomputation. That share is written as a word, so it cannot be bound as a number in a matched comparison. The results figure differs by 1.0 percentage point.
- Results, unknown-benefit beneficiaries: 11 738 (6.5%). Recomputed 11 738 / 178 708 = 6.568%, which rounds to 6.6. The three printed shares (45.3, 48.2, 6.5) sum to 100.0, whereas the recomputed shares sum to 100.1.
- Results, life-year shares: melanoma 34 965 (45.5%), lung 22 286 (29.4%) and multiple myeloma 8 159 (10.8%). Recomputed on 76 164: 45.91%, 29.26% and 10.71%. The printed shares cannot all come from one denominator. Melanoma's printed 45.5 requires a total between about 76 762 and 76 931, and lung's printed 29.4 requires a total between about 75 674 and 75 932. The two intervals do not overlap, so no single total reproduces both.

The printed life-year denominator (76 164) and beneficiary denominator (178 708) are shown in the text with thin-space separators. Their binding was therefore not possible for those rows.

Other printed values were recomputed and found within rounding tolerance. In the Results text, 41 (45.6%), 35 (38.9%) and 10 (11.1%) indications reproduce over 90, and with the four loss-making indications they sum to 90. The beneficiary shares for 142 760 (79.9%), 5574 (3.1%), 80 885 (45.3%) and 86 085 (48.2%) reproduce. The five use-by-cancer-type shares (17.5, 17.1, 12.4, 12.1 and 10.9 percent) reproduce from the printed beneficiary counts. The life-year shares of the three drugs listed, and the $263 371 spending per life year, reproduce once the rounding of $20.1bn is allowed for: 20.1bn over 76 164 life years gives about $263 904, and the rounding bounds of 20.05 to 20.15bn give $263 248 to $264 561, which contains the printed figure. The Table 1 Other row (24) equals the sum of its 13 footnoted subgroups, although this count-only sum is not a substantive check. The spending shares in the text (36.8, 15.4, 13.9, 9.9, 6.9, 82.6, 14.4, 33.3, 59.2 and 7.0 percent) agree with the printed spending amounts once the one-decimal rounding of the amounts in billions is allowed for.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the multiple myeloma row, the printed 5.5 would be exact for a denominator of 91 (5/91 = 5.49%). That alternative was tested and rejected: at a denominator of 91, the lymphoma row gives 15/91 = 16.48%, printed 16.7, and the lung row gives 14.29%, printed 14.4, so the table's percentages do not share that denominator. Under the paper's own denominator of 90, the printed 5.5 falls outside the half-unit tolerance. A printed 5.6 would have reproduced the row, and the printed percentages would then sum to 100.1, which matches the paper's note that percentages may not add up to 100% owing to rounding.

For the claim-consistency mismatch, a value of 15 in the first sentence is consistent with the paper's breakdown 25 + 15 + 11 = 51 of converted indications. A value of 11 in the second sentence would be consistent only with a different subset. The paper does not state such a subset. A value of 15 in the second sentence would reproduce the first, so the second sentence is the one that differs.

Sensitivity of the headline: the 15-versus-11 discrepancy and the multiple myeloma rounding slip do not change the abstract's statements about the number of beneficiaries, the share of converted indications without an overall survival benefit, or the life-year and spending totals. The unsealed text percentages (withdrawn 17.0 rather than 18.0, and the life-year shares) are the discrepancies most likely to matter to a reader, but they affect displayed shares and not the modelled totals.

## Falsification Checks & Alternative Explanations

The multiple myeloma finding was rerun under the benign alternative of a different denominator (91), as described above, and is not explained by it. The footnote "Percentages may not add up to 100% owing to rounding" was read in full. It covers differences in the sum of percentages, not an individual cell printed outside its rounding interval, so it does not explain the 5.5 cell.

The claim-consistency mismatch was checked for population, endpoint and adjustment. Both sentences concern indications converted to regular approval that show no overall survival benefit, with unit and scale the same, so the comparison is a like-for-like one. The alternative explanation that the second sentence refers to a narrower population was checked against the paper's breakdown of the 11 unknown converted indications (six single-arm, five immature). That breakdown leaves no room for the four indications the narrower reading would require, and the paper states no alternative population. The alternative therefore stays open only in the sense that the text does not define the second sentence's population.

Two further statements were examined and are not sealed. The abstract says that "in over half of cases" the drugs did not provide an overall survival benefit. By indications the no-benefit share is 33.3% (30 of 90), or 70% if the 33 unknown indications are included. By beneficiaries the no-benefit share is 48.2% and the unknown share 6.5%, which together give 54.7%. The statement therefore depends on the unit and on whether unknown counts as no benefit, which the paper does not define. The figure caption sentence "Nearly half of these indications did not have evidence of overall survival benefit to patients" accompanies a chart of beneficiary counts, where the no-benefit share is 48.2%; the indication share is 33.3%. This is a wording question and is not sealed. The statements about 2018 to 2020 withdrawals (about 25%) and the 2020 beneficiary counts depend on time windows that the paper does not print in a form that can be recomputed.

## Limitations & Scope of Verdict

The verdict covers the printed content of the cached JATS full text only. The supplemental appendix, the model inputs (trial survival curves, comparator costs, Medicare claims-based allocations) and the sensitivity-analysis tables in Figure 8 were not retrieved, so the modelled life-year and spending totals were not reproduced. The figures were not read, so any values shown only in figures are outside the audit. The currency conversions printed in the abstract (pounds and euros) have no printed exchange rate and were not checked.

Five checks are sealed. The overall verdict is FINDING_CONFIRMED because the multiple myeloma row fails its kernel check. The finding is small: a one-cell rounding discrepancy of 0.056 percentage points, and the claim-consistency mismatch is a count difference of four indications in the text. Neither is assessed here as affecting the paper's headline conclusions. The unsealed text percentages were recomputed by hand and are described above; they are reported as discrepancies that were not sealed, not as sealed findings. The verdict does not assess whether the modelling assumptions are appropriate.