# Audit report: nutr-pmc6515311

![Mechanism diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

This audit covers the 2019 BMJ study of habitual glucosamine use and cardiovascular disease in the UK Biobank (DOI 10.1136/bmj.l1628; PMC6515311). The source records give 502616 available participants. After excluding 32187 with cardiovascular disease at baseline and 4390 with incomplete glucosamine data, the analytic sample is 466039. The checks use the printed results text, the two printed tables (Table 1 for baseline characteristics by glucosamine use, and Table 2 for outcome counts and hazard ratios), and the methods text. Supplementary tables cited in the text were not retrieved, and the two figures were not read as data. The diagram above shows how the checks are grouped.

## Audited Claims & Verbatim Quotes

Five groups of claims were audited. First, the analytic sample flow, which reproduces exactly: 502616 minus 32187 minus 4390 gives 466039. Second, the Table 1 counts and column percentages across 30 covariate rows, plus one income row above 100 000 pounds. Third, the Table 2 event counts and column percentages across 10 outcome rows. Fourth, the hazard ratios in Table 2 with their 95 percent confidence intervals and p values: ten multivariable rows and ten age-adjusted rows. Fifth, the text hazard ratio for ischemic stroke, quoted as 0.92 with a 95 percent interval of 0.80 to 1.03 and P equal to 0.14, compared with the table's multivariable limit of 0.82. Quotations are taken verbatim from the source record through the table or body anchors recorded in the checks, and the methods sentences used for falsification are quoted directly from the methods section.

## Deterministic Forensic Verification

Counts were taken from the audit script after the final build. The sealed set contains 13 checks: 11 reproduced and 2 with findings. A further 41 table rows of counts and percentages and ten age-adjusted hazard ratios were tested and are not sealed; one of those rows fails, as described below.

The sealed findings are two. First, the non-user income block in Table 1 sums to 374054 against the printed non-user total of 376054, a shortfall of 2000. The block includes the row labelled do not know or missing (53 155 participants), so the printed missing count does not explain the gap. Second, the text gives a lower 95 percent limit of 0.80 for the ischemic stroke hazard ratio, while the table gives 0.82 for the same multivariable estimate; the difference is 0.02 against a matched tolerance of 0.01 (derived as the sum of two half units).

One further failure was found and could not be sealed. It comes from the same cell as the income shortfall. The non-user cell for the income row above 100 000 pounds (16 686, printed 5.0 percent) gives 4.44 percent of 376 054 (derived), which rounds to 4.4. The contingency checks that would seal this cell and the other Table 1 and Table 2 percentages require counts printed with a thousands space, and the binder cannot read those tokens, so the 31 Table 1 rows and 10 Table 2 rows are listed as tested but unsealed. All of the other Table 1 and Table 2 rows passed the kernel on this run.

The ten multivariable hazard ratios passed the log-ratio midpoint and p-value check and are sealed as reproduced. The text interval for ischemic stroke (0.80 to 1.03) has a log-scale midpoint of 0.908, and at most 0.913 after rounding (derived), so it does not center on the printed 0.92. The Table 2 interval does, which points to the text limit as the wrong one. The closest multivariable row to the midpoint limit is fatal CHD, with an absolute gap of 0.0082 (derived); it passed. The age-adjusted rows have a maximum gap of 0.0041 (derived) and passed when run, but were not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

The income discrepancy is consistent with one altered digit. Replacing the non-user count 16 686 with 18 686 gives 4.97 percent of 376 054 (derived), which rounds to the printed 5.0, and makes the non-user income block total 376 054 exactly (derived). The user column for the same row, 3677 of 89985, gives 4.1 percent and is not part of either finding.

The ischemic stroke discrepancy is a limit that does not match. If the text limit were 0.82, text and table would agree. The table row gives 0.92 (0.82 to 1.03); its midpoint is 0.9190 (derived), so the table limit is consistent with the printed ratio, and the text limit is the value that differs. The stroke estimate itself is not recomputed here, because the underlying event records are not available.

The stroke total and its subtypes do not sum exactly, with gaps of 94 events for non-users and 24 for users (derived). The methods define stroke by ICD-10 codes I60 to I64, with ischemic stroke as I63 and hemorrhagic stroke as I60 to I62. The unspecified category I64 is therefore in the total but in neither subtype, which accounts for the direction of the gaps. Its size is not printed, so the gap is recorded as explained by definition rather than as a finding.

## Falsification Checks & Alternative Explanations

For the income block, the alternative explanation is a category that is not printed. The printed missing row is already among the six counts, so a further unprinted missing category would have to be a separate count, and the methods state no exclusion for income. For the income cell above 100 000 pounds, the alternative explanation is rounding. At one decimal the half-unit bound on a percentage is 0.05 percentage points (derived), and the gap between 4.44 and the printed 5.0 is 0.56 points (derived), which is larger than that bound.

For the ischemic stroke limit, the alternative explanation is a different model. The age-adjusted interval (0.71 to 0.88) is a different model and cannot account for the text value, and the text and table cite the same multivariable estimate of 0.92. The claim check used matched context: both sides give the same endpoint, population, adjustment, scale and unit, and only the location and value differ.

The methods sentence describing the touch screen questionnaire was used as the falsification quote for the income block, and the sentence on the Cox proportional hazards models was used for the hazard ratio checks. Each finding rests on a printed count or limit that disagrees with another printed value, not on a methods statement alone.

## Limitations & Scope of Verdict

This verdict covers the arithmetic consistency of printed values: counts, sample flow, interval midpoints and text-to-table transcription. It does not assess the causal design, covariate choice, the proportional hazards assumption, or the smoking interaction analyses reported in the text. Supplementary tables were not retrieved, so any result stated only there was not checked. The hazard ratios and event counts in the abstract match Table 2. The two figures were not compared item by item. The Table 1 and Table 2 percentage cells were tested with the contingency kernel, but they are not sealed, so they do not form part of the sealed verdict. The two findings are small: the income block discrepancy does not affect any hazard ratio, and the ischemic stroke limit does not affect the total cardiovascular disease estimate.
