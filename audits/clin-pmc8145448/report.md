# Audit Report: Alzheimer's disease drug development pipeline: 2021.

- Work ID: `clin-pmc8145448`
- Track: `clinical-trials`
- DOI: `10.1002/trc2.12179`
- PMCID: `PMC8145448`
- Journal: Alzheimer's & dementia (New York, N. Y.)

## Target Work & Canonical Source Anchors

The target is the 2021 pipeline review of Alzheimer's disease clinical trials. The canonical source is the PMC JATS full text (`pmc_pmc8145448`, SHA-256 `7eef61ecb55dd9eaf0a9d9bae0b78f5cd4ca8ce78a413bb2e33d30cacaf305dd`). The review draws on ClinicalTrials.gov records accessed January 5, 2021. The source snapshot (`source_snapshot.json`) lists the JATS full text and 161 registry records by SHA-256. The checks below use only the printed tables and text of the JATS full text, and no registry record was used as a comparison source for any printed number.

Every table and sentence quoted in this report was extracted with the verified quote tool. The review states a window of 152 trials (41 in Phase 3, 87 in Phase 2 and 24 in Phase 1) and 126 agents (28, 74 and 24 by phase). Those totals anchor the arithmetic below.

## Audited Claims & Verbatim Quotes

The sponsor table (Table 5) prints, for the academic medical centers row, `8 (20%)`, `27 (31%)`, `9 (38%)` by phase and `49 (29%)` for all phases. The text states that across all trials, 49% are sponsored by industry and 29% by academic medical centers. The registry-coverage table (Table 8) prints `North America (US & Canada) 15 (37%) 52 (60%) 15 (63%)`, `Non-North America 12 (29%) 18 (21%) 8 (33%)` and `Both 14 (34%) 17 (20%) 1 (4%)`. Section 3.8 states that Phase 2 trials "involve North America in 80%." Section 3.4 states that "Repurposed agents comprise 41.6% (N = 10) of the Phase 1 pipeline." The participant table (Table 7) prints a participant-week column that totals `2,540,014 weeks`, and Section 3.7 states that the total number of participants needed is 38,826, of which 25,373 are in Phase 3, 12,414 in Phase 2 and 1039 in Phase 1.

## Deterministic Forensic Verification

Six rows were run. Three were sealed as kernel checks, and all three reproduce: the Table 8 contingency row with printed percentages, and two conservation rows on Table 7 (participant-weeks and participants). Three further rows on Table 5 and the text showed differences from the printed values; they are described below and are not sealed as checks, for the reasons given with each.

Sealed check (Table 8 cell counts and nine printed percentages): column totals 41, 87 and 24 reproduce from the cells. All nine printed percentages reproduce, including 15 of 24 at 63%, which is the half-up case at 62.5%, and 17 of 87 at 20% (derived 19.54%).

Sealed check (Table 7 person-weeks): the eight trial-type rows, each the product of average treatment weeks and participants, sum to 2,540,014 weeks, matching the printed total. Each product was also recomputed (for example 154 x 4,103 = 631,862 and 82 x 14,150 = 1,160,300), and all eight reproduce. The product check is not a kernel mode and is recorded here as a derived check only.

Sealed check (Table 7 participants and Section 3.7): the eight participant entries sum to 38,826. Phase 3 (4,103 + 14,150 + 2,200 + 4,920) gives 25,373, Phase 2 (11,181 + 817 + 416) gives 12,414, and Phase 1 gives 1,039. All four printed totals reproduce.

Open item 1 (Table 5, academic row, all phases): the three phase cells sum to 44, while the printed all-phases cell is 49. The printed 29% matches 44 of 152 (28.9%), not 49 of 152 (32.2%), and the text also states 29%. The all-phases column sums to 157 with 49 and to the stated 152 trials with 44. Row sums for the other three sponsor rows match their printed all-phases cells, every phase column sums to its stated total (41, 87, 24), and every phase-level percentage reproduces at integer precision. The row sum, the printed percentage, the column total and the text therefore all point to the same count, 44, and only the single printed cell departs from them. The cell is recorded as a single-cell transcription difference and is not sealed as a check. It does not change the 29% share the paper reports.

Open item 2 (Section 3.8, Phase 2 North America involvement): the text gives 80%. The derived count of trials involving North America is 69 of 87 (52 North America only plus 17 both), which gives 79.31%. A printed 80 covers 79.5 to 80.5, so the derived value falls 0.19 point below that interval. The same figure is obtained by adding the printed rounded shares 60% and 20%. Recorded as a rounding-level difference and not sealed as a check.

Open item 3 (Section 3.4, Phase 1 repurposed share): 10 of 24 gives 41.67%, and the printed value is 41.6%. The derived value rounds to 41.7 at one decimal, so the printed figure is 0.07 point below the rounding interval. The pattern is consistent with truncation rather than rounding; recorded and not sealed as a check.

Printed values are the cell counts, percentages, and totals in Tables 5, 7 and 8 and the quoted sentences. Derived values are the row and column sums, the recomputed percentages and the implied counts (for example 69 for Phase 2 North America involvement). No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the all-phases academic cell were 44, the row sum would match the phase columns, the 29% share would reproduce (44 of 152 is 28.9%), and the total column would sum to 152 with the biopharma (75), public-private (22) and other (11) cells unchanged. Holding the academic cell at 49 instead yields 32.2% and a column total of 157, so the printed 29% and the stated 152 trials cannot both come from the printed 49.

For open item 2, a count of 70 of 87 would reproduce 80% (80.46%), and a count of 69 of 86 would also reproduce it (80.23%). Neither alternative is consistent with the stated Phase 2 total of 87 or with the printed 52 and 17 cells.

For open item 3, no integer denominator reproduces 41.6% from a count of 10, because the printed interval requires a denominator between 24.01 and 24.07. Truncating 41.67 to one decimal gives the printed 41.6.

The sealed Table 8 and Table 7 rows have no free parameter: they are exact sums and integer-percentage recomputations from printed cells, so no sensitivity range applies to them.

## Falsification Checks & Alternative Explanations

For open item 1, the alternatives examined were a unique-trial count in which trials spanning two phases appear in the all-phases cell but not in the phase columns, and a denominator other than 152. A unique-trial basis cannot make an all-phases row total larger than the sum of its phase cells, so it does not explain 49. A denominator of 169 would reproduce 29% from 49, but it contradicts the stated 152 trials. The footnote on Table 5 gives only the abbreviation line. The remaining explanation consistent with every other printed number is a transcription difference in the one cell.

For open items 2 and 3, the only missing-data statement in the paper concerns Phase 1 trials that may have gone undetected. It gives no count, so it does not account for the 0.19 and 0.07 point shifts; adding rounded shares and truncation do.

Several other discrepancies in the paper were examined and recorded as open items rather than sealed. The Phase 3 amyloid-class counts in the text (four biologics and one small molecule, five in all) differ from the six amyloid-class rows in Table 1 once the combination entry is listed. The printed total of 16 amyloid-class DMTs differs from the sum of the sub-counts 5, 11 and 1 (17), and the paper does not state whether agents are counted once or once per phase; gantenerumab and lecanemab appear in both Table 1 and Table 2. Because the counting basis is not stated and the flow mode does not accept agents as a unit, this total is not sealed. The biomarker table (Table 6) prints percentages whose implied denominators differ between rows (about 61 for Phase 3 outcome rows, 24 for Phase 3 entry rows), and no denominator is printed. Table 6 was not sealed.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text of the JATS full text. The sealed rows test the registry-derived counts as the paper reports them and do not re-query ClinicalTrials.gov. The overall verdict is REPRODUCED_CLEAN on three sealed checks (Table 8 counts and percentages, Table 7 participant-weeks, Table 7 participants). It does not cover the Table 5 academic all-phases cell, printed as 49 where the other printed numbers imply 44, or the 80% and 41.6% text values; those are described above as open items. The paper's headline statements (the 49 percent biopharma share, 152 trials and 2,540,014 participant-weeks) reproduce. Only the check types used in the sealed rows were run, and table content beyond Tables 5, 7 and 8 and the quoted sentences was not tested. Agent-level counts and the biomarker table were recorded as open items and were not sealed.
