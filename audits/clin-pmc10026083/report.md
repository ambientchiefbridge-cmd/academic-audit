# Audit Report: ARIA in patients treated with lecanemab (BAN2401) in a phase 2 study in early Alzheimer's disease.

- Work ID: `clin-pmc10026083`
- Track: `clinical-trials`
- DOI: `10.1002/trc2.12377`
- PMCID: `PMC10026083`
- Journal: Alzheimer's & dementia (New York, N. Y.)

## Target Work & Canonical Source Anchors

The audited article reports amyloid-related imaging abnormalities (ARIA) from the phase 2 lecanemab Study 201 (core, NCT01767311) and its open-label extension, with an exposure-response model. Two sources were analysed: the JATS full-text XML (`pmc_pmc10026083`) and the ClinicalTrials.gov records for NCT01767311 and NCT03887455 (`ctgov_nct01767311`, `ctgov_nct03887455`), as pinned in `source_snapshot.json`. Figures and the supplementary appendix (including Table S1) were not used for any number in this report. Trial registry alignment was not examined.

Every number below is printed in the article, derived by arithmetic from printed numbers (the derivation is stated where used), or read from the printed text. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The Results and Discussion state the ARIA-E incidence at 10 mg/kg biweekly and monthly, the OLE ARIA-E count (14 of 180), the ApoE4-carrier rates, the ARIA-H rates by dose, and the OLE ARIA-H and combined-event rates by ApoE4 status. Five statements were compared with the tables:

1. Results, ARIA-E in OLE: "mostly mild to moderate in radiographic severity (70%, 10/14; Table S1)".
2. Results, ARIA-H events in OLE: "ARIA-H occurred in a higher proportion of ApoE4 carriers versus non-carriers overall in the OLE (13.6% vs. 5.5%)".
3. Results, ARIA-H events in OLE: "a low proportion of subjects (3.3%) had both ARIA-E and ARIA-H events".
4. The same sentence, for carriers: "4.0% were ApoE4+".
5. Discussion: "the observed 10.2% ARIA-E incidence in the 10 mg/kg monthly group in core".

The methods sentence used for the table denominators is "ARIA-E and ARIA-H data were summarized according to observed events in the longitudinal OLE period."

## Deterministic Forensic Verification

Cells run: Table 1, 10 rows by 7 columns (70 cells), of which 2 CDR-Global rows use block-sum or header denominators as described below. Table 2, 5 rows by 8 columns (40 cells). Table 3, 14 rows by 8 columns (112 cells). One Table 3 row (ARIA-E and ARIA-H, homozygous) carries a fraction glyph in its newly treated cell and was left out of the table check; its other cells were recomputed by hand. In total, 222 printed count-and-percentage cells went into the checks, and every cell reproduces at its stated denominator, except that the Table 1 CDR-Global cells reproduce at block-sum or header denominators (described below). Subgroup counts were also reconciled by hand: carriers plus non-carriers equal N, homozygous plus heterozygous equal carriers, and isolated ARIA-H plus ARIA-E and ARIA-H equal ARIA-H, in every column of Tables 1 to 3.

Sealed: 8 checks. Three are passing contingency checks, one per table (chk-1 to chk-3). Five are discrepancy checks: one contingency check (chk-4) and four matched claim checks (chk-5 to chk-8).

| Check | Printed | Recomputed | Result |
| --- | --- | --- | --- |
| chk-4, Results, ARIA-E in OLE | 70% (10/14) | 10/14 = 71.4% | Fails. No whole count of 14 prints as 70%. |
| chk-5, Results vs Table 3, ApoE4 carriers, OLE overall | 13.6% (text) vs 23/125 (18.4%) | 18.4% | Fails by 4.8 points. |
| chk-6, Results vs Table 3, both events, OLE | 3.3% (text) vs 8 (4.4%) of 180 | 4.4% | Fails by 1.1 points. |
| chk-7, Discussion vs Table 2, 10 mg/kg monthly core | 10.2% (text) vs 25 (9.9%) of 253 | 9.9% | Fails by 0.3 points. |
| chk-8, Results vs Table 3, both events, ApoE4 carriers, OLE | 4.0% (text) vs 7/125 (5.6%) | 5.6% | Fails by 1.6 points. |

Table 1 CDR-Global shortfalls, not sealed. The printed counts in this row sum to less than N in six cohorts. Placebo: 200 + 38 = 238 of 245 (7 short). 2.5 mg/kg biweekly: 44 + 8 = 52 of 52 (complete). 5 mg/kg monthly: 40 + 8 = 48 of 51 (3 short). 5 mg/kg biweekly: 77 + 12 = 89 of 92 (3 short). 10 mg/kg monthly: 210 + 36 = 246 of 253 (7 short). 10 mg/kg biweekly: 133 + 19 = 152 of 161 (9 short). OLE: 80 + 68 = 148 of 180 (32 short). The printed percentages reproduce on the block sums for the first five cohorts and on the printed N of 180 for the OLE column, so each percentage is tested and fits. The paper prints no missing-count line and no statement that the data are complete, so the shortfalls are listed here as unsealed.

The 2.5 mg/kg biweekly cohort and the other columns reproduce exactly. Rows that sit near a threshold: Table 1 placebo CDR-Global 84.0% (200/238 = 84.0%, not 200/245 = 81.6%), which fits the block sum and is recorded above.

Text claims in the both-events sentence. The sentence prints 3.3% of 180 subjects, 4.0% for ApoE4+ and 1.8% for non-carriers. The 1.8% reproduces as 1/55 within non-carriers. The paired 4.0% is therefore the rate within carriers, and Table 3 prints 7/125 (5.6%) for it (chk-8). As a share of all 180 subjects, 7 would give 3.9%, which does not match either.

Text claims not sealed. The Results sentence "Symptomatic ARIA-E occurred in 3% ... and 0.4%" and the Kaplan-Meier estimate of about 10.0% cannot be tested from printed counts. The statement that ARIA-H events numbered nine microhemorrhage, one superficial siderosis and one macrohemorrhage (11 events) against 10 subjects with ARIA-H (6.2%) does not conflict, because events and subjects are different units.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-4, the printed 70% requires an exact value in [69.5, 70.5). With n = 14, that needs a count between 9.73 and 9.87, and no integer lies there. The denominator 14 is the OLE ARIA-E total printed in Table 2 (14/180), so it is not an assumption. For chk-5, the text value 13.6% equals 17/125. No printed cell gives 17 for this group. The printed count 23 would need a denominator of 169 (23/169 = 13.6%), and 169 is not printed. For chk-6, the text value 3.3% of 180 needs 6 subjects (6/180 = 3.33%). The printed count is 8, giving 4.44%. The value 3.3% is also reproduced by 8/245 (3.27%), which uses the placebo column denominator, not the 180 stated in the sentence. For chk-8, 4.0% equals 5 of 125. With 1 of 55 non-carriers, that makes 6 of 180, the 3.3% of chk-6, and 13.6% in chk-5 equals 17 of 125. The three text values agree with each other on smaller counts than the tables print, which would fit text written from an earlier data cut; the paper does not say so. For chk-7, the printed group count 25 of 253 gives 9.88%, which prints as 9.9. The 10.2% in the Discussion equals the ApoE4-carrier rate in the same column (23/225 = 10.22%, printed as 23/225(10.2)). It also equals 25/245 (10.20%), which uses the placebo column denominator.

Each sealed discrepancy is 0.3 to 4.8 percentage points, well above the 0.1-point tolerance that two half-units at one decimal allow. No rounding convention (half-up or half-even) closes any of them.

## Falsification Checks & Alternative Explanations

For chk-4, the methods sentence states that ARIA data were summarised as observed events in the OLE. The paper prints the 14 OLE ARIA-E cases in Table 2, which matches the text denominator. No footnote gives a different denominator.

For chk-5, the Results sentence describes ApoE4 carriers and non-carriers across the OLE. The carrier denominator of 125 appears in Table 2 and Table 3, and the non-carrier comparator (5.5%, 3/55) reproduces. The alternative that the text used a different subgroup was checked: the isolated ARIA-H carrier row gives 16/125 (12.8%) and the combined row gives 7/125 (5.6%). Neither matches 13.6%.

For chk-6, the text states 180 subjects, which matches the printed OLE column total. The alternative denominators 245 (placebo N) and 6 (no printed count) were checked as described above. Neither is printed for this row.

For chk-7, the Discussion sentence is about the whole 10 mg/kg monthly core group. The subgroup alternative (ApoE4 carriers, 10.2%) was checked; the sentence does not describe carriers only. The group figure is 9.9% in Table 2.

Benign alternatives for the table checks: the passing checks reproduce at the printed denominators, the block sums (CDR-Global), or the header N (OLE CDR-Global). No alternative denominator was needed to clear any cell.

Discrepancies seen but not sealed, with reasons:
1. CDR-Global shortfalls in six cohorts (listed above): no printed missing count or completeness statement, so not sealed.
2. Table 3 homozygous row, newly treated cell printed as a fraction glyph: recomputed by hand (1/4 = 25.0%) but not run through the check.
3. The statement that "core allocation" for the OLE placebo (45), 10 mg/kg monthly (60) and 10 mg/kg biweekly (38) groups: these three numbers sum to 143 of 180, but the sentence names only some groups and makes no total claim, so there is no check.
4. Kaplan-Meier and figure-based statements: not testable from printed counts.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text of the JATS full text, and the two registry records in the cached snapshot. It does not cover the raw trial data, the supplementary appendix (including Table S1), the figures, or the registry alignment. The five sealed discrepancies are printed-text and printed-table mismatches; none changes a printed count. The statement in the abstract that ARIA-E incidence is below 10% is supported by the printed table counts (9.9% and 7.8%). The 10.2% sentence in the Discussion sits above that threshold, but the Results text and Table 2 both print 9.9% for the same group, so the headline is not affected. Neither the abstract nor the table counts were otherwise contradicted.
