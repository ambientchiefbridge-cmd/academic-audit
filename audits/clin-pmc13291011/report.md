# Audit Report: Long-Term Dupilumab Treatment Is Not Associated with an Increased Overall Risk of Infections in Adults with Moderate-to-Severe Atopic Dermatitis: Results from an Open-Label 5-Year Extension Study.

- Work ID: `clin-pmc13291011`
- Track: `clinical-trials`
- DOI and PMCID: as recorded in the work metadata
- Journal: Advances in therapy (2026)

## Target Work & Canonical Source Anchors

The audited article reports exposure-adjusted infection rates from the open-label extension LIBERTY AD OLE, in which 2677 adults with moderate-to-severe atopic dermatitis received dupilumab for up to 5 years. The article compares these rates with the 1-year placebo plus topical corticosteroid arm of the CHRONOS trial, whose printed sizes are 315 per arm. The verified source is the JATS full text retrieved from the PMC efetch endpoint (SHA-256 recorded in the bundle's source snapshot). The article contains five tables: Table 1 (baseline characteristics and disposition), Table 2 (infections with at least one event), Table 3 (most common infections by preferred term), Table 4 (serious infections) and a graphical summary. Supplementary material and the figures were not downloaded, so values that appear only in figures were not read. Clinical trial identifiers are printed (NCT01949311 and NCT02260986); no registry history was retrieved.

## Audited Claims & Verbatim Quotes

The Results state that 2677 patients were included, with a mean age of 39.2 (13.4) years and a mean AD duration of 29.0 (14.8) years. Table 1 prints the AD duration mean as 29.9 (14.8) years for the same overall population. The Results also state that 1297 (48.4%) completed the study and 1380 (51.6%) withdrew, and Table 1 prints the same counts with percentages. The withdrawal reasons in Table 1 sum to 1380. The abstract and Results print overall infections at 70.69 nP/100 PY, serious infections at 0.87, severe infections at 0.92 and infections leading to discontinuation at 0.34; these match Table 2. The Discussion gives a pooled herpesviral risk ratio of 1.22 (95% CI 0.87-1.71; p = 0.24) from cited trials.

## Deterministic Forensic Verification

Three checks were sealed. Two are contingency checks on Table 1: the disposition partition (1297 + 1380 = 2677, percentages 48.4 and 51.6 reproduced from the printed denominator of 2677) and the withdrawal-reasons partition (ten printed counts summing to 1380; nine printed percentages reproduced to one decimal; the COVID-19 row, printed as "< 0.1", is included in the count total but has no percentage to bind). Both pass. One matched claim check compares the AD duration mean in the Results text (29.0 years) with the Table 1 value (29.9 years). Both sides are the overall population of 2677 at baseline, unadjusted, in years, with one decimal printed. The gap of 0.9 exceeds the two half-units of 0.05 added together, so the check fails.

Rows run: 13 printed cells (2 disposition counts, 9 withdrawal counts with their percentages, and the 2 AD duration values), plus 1 COVID-19 count. Rows sealed: 3 checks in total, covering the 2 disposition cells, the 9 withdrawal percentages and the AD duration pair. Hand recomputations of further Table 1 and text percentages were run and are listed below but not sealed.

Hand recomputations of printed percentages against the denominator 2677, to one decimal: male sex 1611 gives 60.18 (printed 60.2); White race 1936 gives 72.32 (printed 72.3); completed week 52 2207 gives 82.44 (printed 82.4); week 148 557 gives 20.81 (printed 20.8); week 260 334 gives 12.48 (printed 12.5); 226 patients switched dosing gives 8.44 (printed 8.4). All six reproduce.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mismatch closes if one digit changes. Changing the Results-text value from 29.0 to 29.9 would make both locations agree, and the table value already reproduces its own row. Under the kernel tolerance for a one-decimal mean, the two printed values differ by 0.9, which is nine times the combined half-unit tolerance of 0.1. The Results text describes the same 2677 patients, and no subgroup, time point or adjustment is stated for either value, so no alternative population explains the gap. The finding is classified as tier 2 because the gap is larger than rounding can produce, although only one digit differs. It is a baseline descriptive value, and it does not enter the infection rates that form the headline conclusion.

## Falsification Checks & Alternative Explanations

Unsealed items, each with the reason it was not sealed:

1. Exposure-adjusted rates in Tables 2 and 3. Each nP/100 PY value implies a patient-years denominator equal to nP divided by the printed rate. For the overall row (1771 patients, 70.69) the implied denominator is 2505 patient-years. For the serious-infection row (50 patients, 0.87) it is 5747, and for the severe row (53, 0.92) it is 5761. Other rows imply 4872 (total skin infections), 3566 (upper respiratory tract infections, HLT row), 4410 (nasopharyngitis) and about 5300 to 5900 for most remaining rows. The implied exposure falls as the infection becomes more common. That is the pattern expected if each patient's exposure stops at the first event of that type, a usual way to compute such rates, so different denominators by row are not a contradiction. The Methods say the rates were calculated for the duration of study participation and print no patient-years for any row. The rates therefore cannot be recomputed, and they are unsealed and recorded as inconclusive.

2. Pooled risk ratio 1.22 (95% CI 0.87-1.71; p = 0.24). The printed CI has a geometric midpoint of 1.2197, consistent with the printed ratio. A Wald P value from the log-scale interval is 0.249 at a ratio of 1.22 and 0.239 at 1.225, so the printed 0.24 lies within the rounding range of the printed ratio. No kernel check tests the magnitude of a ratio P value, so the row is unsealed and no finding is made.

3. Herpes simplex subgroup counts. The text reports 188 events across 96 patients, with 82 patients having two or fewer events and 8 patients having five or more events. The two named patients with 26 and 11 events are part of the eight. Patients with three or four events are not stated, so the subgroup counts cannot be shown to sum to 96 and the row is unsealed.

4. Table 4 high-level terms. The high-level term rows sum to 53 against a printed system-organ-class total of 50 (12, 6, 5, 5, 5, 4, 3, 3, 2, 2, 2, 1, 1, 1 and 1). The paper does not state that these terms are mutually exclusive, and a patient may fall under more than one term, so the sum above the total is not a finding.

5. Serious infections requiring or prolonging hospitalization are printed as 0.80 nP/100 PY. This category is not printed in any table, so it cannot be compared with the 0.87 serious-infection value; no finding is made.

6. Serious eczema herpeticum. The Results text says there was "one instance each of eczema herpeticum" among serious infections in CHRONOS and in LIBERTY AD OLE. Table 4 prints 2 patients (0.03 nP/100 PY) for the OLE and 1 (0.35) for the CHRONOS placebo arm. The OLE values differ. The text prints the number as a word, which cannot be bound to a numeric check, so this mismatch is reported here and not sealed.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 disposition and withdrawal counts, one matched AD duration pair, and the hand-recomputed Table 1 percentages. It does not cover the infection rates, which depend on patient-years that the paper does not print, nor the pooled risk ratio, which depends on cited trials that were not retrieved. Supplementary material and figures were not downloaded, so the time-course rates in the figures were not read. The finding in this report is a single-digit text-table difference in a baseline value; it is listed as a confirmed discrepancy and classed as not affecting the headline claim. The verdict describes only what the printed numbers reproduce.
