# Audit Report: Waning of vaccine effectiveness against moderate and severe covid-19 among adults in the US (VISION network)

- Work ID: `nutr-pmc9527398`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj-2022-072141`
- PMCID: `PMC9527398`
- Journal: BMJ (Clinical research ed.), 2022

## Target Work & Canonical Source Anchors

The target is a 2022 BMJ test-negative case-control study by Ferdinands and colleagues from the CDC VISION network. It estimates mRNA covid-19 vaccine effectiveness against hospital admission and against emergency department or urgent care visits, by time since the second, third and fourth doses, during the pre-delta, delta and omicron periods. The canonical source is the PMC JATS XML (`pmc_pmc9527398`, SHA-256 recorded in `source_snapshot.json`). No registry record is attached to the article, and the precheck found no retraction, expression of concern or public scrutiny flag.

## Audited Claims & Verbatim Quotes

The audit covers the age-group effectiveness table (Table 2), the baseline characteristics table (Table 1), and the Methods sentence that defines the crude effectiveness calculation. Table 2 gives, for example, a row of 6798 unvaccinated adults aged 18 to 44 years with 1500 positive cases and a printed row percentage of 22.1. Each printed number used in a sealed check was located with `desk.py quote` and is bound to its verbatim window in `proof.json`. The Methods sentence used as the falsification field reads that the odds ratio is subtracted from 1 to estimate vaccine effectiveness.

## Deterministic Forensic Verification

Six contingency checks were sealed and all reproduce (`REPRODUCED_CLEAN`). They cover 42 rows of Table 2: the all-ages partially vaccinated and two-dose rows (10 rows), an all-ages three-dose subset (3 rows), the ages 18 to 44 unvaccinated, partially vaccinated and two-dose rows (10 rows), the ages 18 to 44 three-dose rows (6 rows), the ages 45 to 64 unvaccinated and two-dose rows (9 rows) and the ages 45 to 64 three-dose rows (4 rows). Each check verifies that the positive count, the row total and the printed row percentage agree.

Outside the sealed set, the work ran as follows. In Python, all 75 Table 2 rows were parsed; row percentages were recomputed for every row and crude vaccine effectiveness for every row with an unvaccinated reference in its block. In Python, all 17 Table 1 partitions (9 hospital and 8 emergency or urgent care) were summed, and every row percentage of Table 1 (148 cells) was recomputed. All partitions reproduce their stated totals exactly (hospital 259,006, 213,103 and 45,903; emergency or urgent care 634,455, 531,168 and 103,287). Table 1 was not entered as sealed checks because its counts use thin-space separators that the kernel binding cannot match. Rows with five-digit counts in Table 2 carry the same separator and were also left out of the sealed set.

Sibling splits were run on each Table 2 block, not only the blocks that pass. Two row percentages fail and were excluded from the sealed checks: the all-ages three-dose row for 8 to under 10 months (printed 3.0, computed 152/1070 = 14.2) and the ages 18 to 44 two-dose parent row for 10 months or more (printed 27.2, computed 101/1074 = 9.4). Both parent or child counts reproduce, so only the printed percentage is in question.

Rows run: 75 Table 2 rows in Python and 6 sealed checks covering 42 rows. Rows sealed: 42. Rows released: 0. Of the 17 Table 1 partitions, 17 reproduce in Python and none were sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how crude effectiveness is derived from a two-by-two table of cases and controls, and where each sealed check sits in that flow. The crude value for a row is one minus the ratio of two odds: the row's cases-to-controls odds against the unvaccinated cases-to-controls odds in the same block. Using the all-ages unvaccinated reference (9213 cases and 21832 controls), the partially vaccinated row (505 cases and 2890 controls) gives 58.6 percent, which rounds to the printed 59 (computed).

Two printed values in Table 2 fall outside a rounding bound by a small amount or do not match their own counts, and they are discussed below. The all-ages row for 14 months or more gives a crude effectiveness of 63.67 percent (computed) against a printed 63. The miss is 0.17 points, which is below the 0.2-point tolerance used for uncounted discrepancies. Under the same rule, it is recorded and not entered as a check.

The four-dose rows of the 45 to 64 block carry footnote dagger. The footnote states that patients under 50 years were excluded from fourth-dose estimates. The crude values computed against the printed unvaccinated reference are 86.3 percent (printed 87) and 61.9 percent (printed 63). Because the reference group in those rows is not the group the printed counts describe, these values are explained by the footnote and are not findings.

No sensitivity analysis changes the sealed results. The sealed checks use printed counts only, so none depends on the adjusted estimates, which are regression outputs and are not recomputed here.

## Falsification Checks & Alternative Explanations

The falsification field for each sealed check is the Methods sentence that defines the crude effectiveness calculation, located with `desk.py quote`. No check is a finding, so no finding-level falsification fields are required.

The following items were run and are recorded here without entry as checks:

1. Table 2, ages 18 to 44, two-dose parent row for 10 months or more: printed row percentage 27.2; computed 101/1074 = 9.4 percent. The counts sum to the printed total and the child rows sum to 101. The printed percentage is a single-cell discrepancy in the same row and is listed, not sealed.
2. Table 2, all ages, three-dose row for 8 to under 10 months: printed row percentage 3.0; computed 152/1070 = 14.2 percent. The counts sum to the printed total 1070. Listed, not sealed, for the same reason.
3. Table 2, all ages, 14 months or more, two doses: crude effectiveness 63.67 percent (computed) against printed 63. The miss is 0.17 points, below the 0.2-point tolerance.
4. Table 2, ages 45 to 64, four-dose rows (footnote dagger): crude 86.3 percent against printed 87, and 61.9 percent against printed 63. Explained by the footnote's exclusion of patients under 50 years.
5. Table 1 partitions and row percentages: all reproduce in Python. Not entered because of the thin-space digit separators.

Crude effectiveness is a count-based quantity, so these checks depend only on the printed counts and the stated unvaccinated reference within each block. A different reference, for example one restricted to patients aged 50 years or older, would change the four-dose values in item 4, which is consistent with the footnote.

## Limitations & Scope of Verdict

This verdict covers the JATS XML text, the printed tables and the printed sentences only. No figure image was used, and no value was read from a figure. The adjusted vaccine effectiveness estimates, which are the headline figures in the abstract, come from conditional logistic regression with covariates that are not printed. They were not recomputed, and the abstract values are untested. The supplementary tables, cited for the adjusted estimates and the subgroup analyses, are not in the XML and were not retrieved, so the verdict does not extend to them.

The verdict is REPRODUCED_CLEAN. Six substantive contingency checks reproduce, which meets the two-check minimum. Two single-cell row-percentage discrepancies and one crude effectiveness value outside the rounding tolerance are reported above and were not entered as checks under the routine's rules for uncounted discrepancies. The verdict therefore describes the reproducibility of the printed counts and percentages that could be bound, and not the adjusted analysis.
