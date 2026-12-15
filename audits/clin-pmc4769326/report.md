# Audit Report: Anastrozole versus tamoxifen for the prevention of locoregional and contralateral breast cancer in postmenopausal women with locally excised ductal carcinoma in situ (IBIS-II DCIS): a double-blind, randomised controlled trial

- Work ID: `clin-pmc4769326`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(15)01129-0`
- PMCID: `PMC4769326`
- Journal: The Lancet (2016)

## Target Work & Canonical Source Anchors

The target work is the IBIS-II DCIS trial (ISRCTN37546358), a double-blind, multicentre randomised controlled trial comparing oral anastrozole (n=1449 analysed) with oral tamoxifen (n=1489 analysed) for 5 years in 2980 enrolled postmenopausal women with locally excised hormone-receptor-positive ductal carcinoma in situ. The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc4769326`), recorded with its SHA-256 digest in `source_snapshot.json`. All audited numbers come directly from the XML text and Tables 1, 2, and 4.

## Audited Claims & Verbatim Quotes

Four claims were verified from the XML:

1. In Table 1 (`tbl1`), baseline hysterectomy history is printed as "Hysterectomy 406 (21%) 408 (22%)" under the column headers Anastrozole (n=1449) and Tamoxifen (n=1489). By contrast, Results (`cesec90`) states: "and 814 (28%) women had had a hysterectomy before trial entry."
2. In Table 1 (`tbl1`), baseline smoking status prints "Never 890 (61%) 934 (63%) Ever 496 (34%) 495 (33%) Missing 63 (4%) 60 (4%)".
3. In Table 2 (`tbl2`), the primary recurrence comparison prints "All 67 (5%) 77 (5%) 0·89 (0·64-1·23) 0·49".
4. In Table 4 (`tbl4`), fracture adverse events print "Fractures 129 (9%) 100 (7%) 1·36 (1·03-1·80) 0·027".

## Deterministic Forensic Verification

Four deterministic checks were run:

1. `chk-t1-hysterectomy-pct` (`contingency`): Using the modified intention-to-treat denominators stated in the Table 1 headers and footnote (1449 anastrozole, 1489 tamoxifen), 406/1449 equals 28.02% (rounds to 28%, printed as 21%) and 408/1489 equals 27.40% (rounds to 27%, printed as 22%). The Results section reports 814 (28%) women with prior hysterectomy overall, matching 406 + 408 = 814 and 814/2938 = 27.71% (28%). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t1-smoking-by-arm` (`contingency`): Smoking counts in Table 1 sum to 1449 and 1489 and reproduce all six printed percentages (61%, 34%, 4% and 63%, 33%, 4%) at 0 decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-all-recurrence-hr` (`table_ratio_and_subgroup`): The primary unadjusted hazard ratio 0.89 (95% CI 0.64-1.23) has a log-scale midpoint of 0.887 (asymmetry z = 0.0186) and implied Wald p = 0.4844, matching printed p = 0.49. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t4-fractures-pct` (`contingency`): Fracture counts (129/1449 = 8.90%, printed 9%; 100/1489 = 6.72%, printed 7%) reproduce cleanly, and the uncorrected chi-square p = 0.0271 matches printed p = 0.027. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To test whether missing values or alternative denominators could explain the Table 1 hysterectomy percentages of 21% and 22%, all plausible denominators were evaluated. Obtaining 21% (20.5% to 21.5%) from 406 counts requires a denominator between 1889 and 1980; obtaining 22% (21.5% to 22.5%) from 408 requires a denominator between 1814 and 1897. Both exceed the total arm sizes before consent withdrawal (1471 and 1509), under which the proportions would be 27.60% (28%) and 27.04% (27%). Furthermore, every other binary baseline variable in Table 1 (smoking, menopausal hormone therapy use, radiotherapy, grade, and laterality) uses 1449 and 1489 as the denominators, and the Results text confirms 28% (814/2938). Missing data cannot raise a denominator above the arm size, so the printed 21% and 22% values cannot arise from any valid trial denominator.

## Falsification Checks & Alternative Explanations

Missing-value notes were checked: the Table 1 footnote states that numbers may not add to totals because of missing values, which would only lower a complete-case denominator below 1449 or 1489 and raise the percentage above 28%, never down to 21% or 22%. In Table 3 and Table 4, several rare-event odds ratios show slight log-CI asymmetry (for example, endometrial cancer OR 0.09, 95% CI 0.002-0.64, and ovarian cancer OR 0.00, 95% CI 0.00-0.79); these are consistent with exact conditional or Cornfield confidence intervals for sparse counts and were not flagged as errors.

## Limitations & Scope of Verdict

This audit evaluates internal numerical consistency across the published text and Tables 1 to 4 of `PMC4769326`. Registry record ISRCTN37546358 and the supplementary appendix were not included in the source snapshot. The confirmed defect is restricted to the Table 1 baseline hysterectomy percentages (21% and 22% vs exact 28% and 27%) and does not affect the primary non-inferiority recurrence finding, mortality counts, or adverse-event analyses.
