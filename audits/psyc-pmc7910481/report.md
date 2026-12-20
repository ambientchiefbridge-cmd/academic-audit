# Audit Report: Distinct genetic pathways define pre-malignant versus compensatory clonal hematopoiesis in Shwachman-Diamond syndrome

- Work ID: `psyc-pmc7910481`
- Track: `psych-behavior`
- PMCID: `PMC7910481`

## Target Work & Canonical Source Anchors

The target is a 2021 research article on somatic clonal hematopoiesis (CH) in Shwachman-Diamond syndrome (SDS). The canonical source is the PMC JATS full text, `pmc_pmc7910481` (`jats_xml`), cached in the local desk folder. The paper reports a cohort of 110 patients, 99 with SDS and 11 with SDS-like disease (Table 1), together with exome, targeted deep sequencing, single-cell sequencing and K562 and fibroblast functional experiments. The paper contains one table and seven figures. The figures were not read as images, and no value that appears only in a figure is used in any check.

The statistical methods section states that Fisher's exact test was used for associations between mutation presence and patient characteristics, and the Wilcoxon rank sum test for associations with mutation counts. The checks below do not recompute any of those tests, because the cell counts they require are not printed. Every count used by a check is printed in Table 1 or in the Results text, and each is bound to a verbatim quote.

## Audited Claims & Verbatim Quotes

The audited claims are the printed percentages in Table 1 and the Results text that carry a printed count and denominator, and the printed count totals in Table 1. Each source locator was produced by `python tools/desk.py quote` and passed Gate A. Representative quotes:

- Table 1: "Male 61 (61.6) 10 (90.9) Female 38 (38.4) 1 (9.1)"
- Table 1: "SDS germline mutation, n (%) SBDS 98 (98.9) 0 (0) DNAJC21 1 (1.0)"
- Table 1: "AML 8 (8.1) 0 (0) MDS 7 (7.1) 0 (0) None 84 (84.8) 11 (100)"
- Results: "Among 83 SDS patients without a MN diagnosis, 60 (72%) had detectable CH"
- Results: "CH was detectable in 27 of 46 patients (59%)"
- Results: "Among SDS patients with TP53-mutated CH, 90.9% (30 of 33)"
- Results: "We detected 327 somatic mutations in 74 of 98 (76%) SDS patients"
- Results: "Among 74 patients with somatic mutations, 52 (72.2%) had multiple mutations"

## Deterministic Forensic Verification

Rows run: 18. Rows sealed: 18 (proof checks chk-1 to chk-17, plus chk-11b). Every row reproduces. Checks 1, 3, 5, 7, 9, 11 and 12 to 17 are `contingency` checks that reconcile printed percentages with printed counts and denominators. Checks 2, 4, 6, 8, 10 and 11b are `claim_consistency` checks in `flow` mode that test exhaustive count sums. The flow rows carry the kernel unit label `observations`, the closest unit the kernel accepts; the units actually counted are patients and cohort members.

Percentage rows. Each contingency check's parameters contain only printed numbers, bound to verbatim quotes. The `table` parameter holds the printed count and denominator of its first item, and no chi-square or Fisher test is requested. Exact ratios were computed with Python, and each printed value must fall in the half-unit band of its printed precision.

| Check | Count / denominator | Exact ratio | Printed | Half-unit band |
| --- | --- | --- | --- | --- |
| 1 SDS male | 61 / 99 | 61.6162 | 61.6 | [61.55, 61.65) |
| 1 SDS female | 38 / 99 | 38.3838 | 38.4 | [38.35, 38.45) |
| 3 AML | 8 / 99 | 8.0808 | 8.1 | [8.05, 8.15) |
| 3 MDS | 7 / 99 | 7.0707 | 7.1 | [7.05, 7.15) |
| 3 None | 84 / 99 | 84.8485 | 84.8 | [84.75, 84.85) |
| 5 severe BMF yes | 6 / 99 | 6.0606 | 6.1 | [6.05, 6.15) |
| 5 severe BMF no | 93 / 99 | 93.9394 | 93.9 | [93.85, 93.95) |
| 7 G-CSF yes | 37 / 99 | 37.3737 | 37.4 | [37.35, 37.45) |
| 7 G-CSF no | 55 / 99 | 55.5556 | 55.6 | [55.55, 55.65) |
| 7 G-CSF not available | 7 / 99 | 7.0707 | 7.1 | [7.05, 7.15) |
| 9 DNAJC21 | 1 / 99 | 1.0101 | 1.0 | [0.95, 1.05) |
| 11 SDS-like male | 10 / 11 | 90.9091 | 90.9 | [90.85, 90.95) |
| 11 SDS-like female | 1 / 11 | 9.0909 | 9.1 | [9.05, 9.15) |
| 12 CH among non-MN | 60 / 83 | 72.2892 | 72 | [71.5, 72.5) |
| 13 EIF6 | 49 / 83 | 59.0361 | 59.0 | [58.95, 59.05) |
| 13 TP53 | 33 / 83 | 39.7590 | 39.8 | [39.75, 39.85) |
| 13 PRPF8 | 9 / 83 | 10.8434 | 10.8 | [10.75, 10.85) |
| 13 CSNK1A1 | 6 / 83 | 7.2289 | 7.2 | [7.15, 7.25) |
| 14 CH age 10 or younger | 27 / 46 | 58.6957 | 59 | [58.5, 59.5) |
| 14 CH age 11 to 20 | 24 / 27 | 88.8889 | 89 | [88.5, 89.5) |
| 14 CH age 21 or older | 10 / 10 | 100.0000 | 100 | [99.5, 100.5) |
| 15 TP53 with EIF6 co-mutation | 30 / 33 | 90.9091 | 90.9 | [90.85, 90.95) |
| 16 somatic mutation, any | 74 / 98 | 75.5102 | 76 | [75.5, 76.5) |
| 16 EIF6 | 60 / 98 | 61.2245 | 61 | [60.5, 61.5) |
| 16 TP53 | 44 / 98 | 44.8980 | 45 | [44.5, 45.5) |
| 16 PRPF8 | 12 / 98 | 12.2449 | 12 | [11.5, 12.5) |
| 16 CSNK1A1 | 6 / 98 | 6.1224 | 6 | [5.5, 6.5) |
| 17 chromosome 20q deletion | 8 / 17 | 47.0588 | 47 | [46.5, 47.5) |
| 17 EIF6 without MN | 5 / 17 | 29.4118 | 29 | [28.5, 29.5) |

Count-sum rows. Row 2 checks 61 + 38 = 99 (SDS sex). Row 4 checks 8 + 7 + 84 = 99 (myeloid neoplasm). Row 6 checks 6 + 93 = 99 (severe bone marrow failure). Row 8 checks 37 + 55 + 7 = 99 (G-CSF). Row 10 checks 98 + 1 = 99 (SDS germline mutation). Row 11b checks 10 + 1 = 11 (SDS-like sex). All six sums hold, and every addend and total is printed.

Near-threshold rows. Four rows sit within 0.02 points of a band edge: the SDS "None" row (84.8485 against 84.85, 0.0015 below the edge), EIF6 in the non-MN group (59.0361 against 59.05), TP53 in the non-MN group (39.7590 against 39.75, 0.009 above the edge) and PRPF8 in the non-MN group (10.8434 against 10.85). All four reproduce. Each margin is above zero, so none is counted as a miss.

Discrepancies reported and not counted. Three printed values do not reproduce. Each is reported here and left out of `checks`, under the brief's rules for single-cell contradictions and rounding slips.

1. Table 1, SDS germline mutation, SBDS 98 (98.9). The exact value is 98/99 = 98.9899, which rounds to 99.0 at one decimal. The printed 98.9 lies 0.04 points above the upper half-unit edge of its own band, which is below the 0.2-point threshold for a finding. The count 98 and the denominator 99 are both printed, and the complementary count 1 (DNAJC21) reproduces, so this entry is a rounding or truncation pattern and is not counted.
2. Results, targeted validation paragraph: "Among 74 patients with somatic mutations, 52 (72.2%) had multiple mutations." The exact value is 52/74 = 70.27, and no integer count over 74 reproduces 72.2. The printed 72.2 corresponds only to 52/72 (computed by enumerating denominators from 40 to 119). The denominator 74 is printed twice elsewhere in the same section ("74 of 98", "74 patients with somatic mutations"). The percentage and the printed denominator therefore point to different counts, and the single printed cell that differs from the others is the percentage. This is reported as a single-cell contradiction that implies a denominator of 72, not as a finding.
3. Results, clonal evolution paragraph: "we also identified 17 additional mutations ... including TP53 (n = 7), EIF6 (n = 7), CSNK1A1 (n = 2), PRPF8 (n = 1), and SBDS (n = 1)." The listed gene counts sum to 18, which exceeds the printed total of 17. No single gene count is shown to be wrong, so this is reported as a total-versus-breakdown contradiction and is not counted.

Figure 5g legend. The legend reports 59 patients with CH and 19 without CH among patients with no bone marrow failure or MDS. This population is not the 83 non-MN patients used in row 12, and the two groups are not reconciled in the text, so no comparison is made.

Untested values. The Poisson coefficient (beta 0.50, SE 0.2071, p 0.0165), the logistic odds ratio (1.1, CI 1.1 to 1.2, p 0.0017) and the Fisher p of 0.023 for TP53 in MN versus non-MN patients were not tested. The Fisher cell counts 11 of 15 and 33 of 83 are implied by printed percentages rather than printed, so they cannot be bound to a literal token. As a derived reference only, a two-sided Fisher exact test on the implied 2 by 2 table [[11, 4], [33, 50]] gives p = 0.0231, which rounds to the printed 0.023. This derived value is not a verified check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the printed counts behind the checks. It shows no value that is not printed in the paper.

For each printed percentage, the counts that reproduce it over the same printed denominator were enumerated. For SBDS 98 over 99, no integer count reproduces the printed 98.9. For the 52 of 74 entry, no integer count reproduces 72.2 over 74, and the only denominator that reproduces it with 52 is 72. For the 'None' row, only 84 reproduces 84.8 over 99. For the 60 of 83 CH row, 60 is the only count over 83 that reproduces the printed 72 at zero decimals. These sensitivity results show which single printed value would have to change for each discrepancy to disappear. No counterfactual value is asserted as the correct one.

## Falsification Checks & Alternative Explanations

Alternative denominators. For the 52 of 74 entry, the only alternative denominator that reproduces 72.2 with 52 is 72. The paper does not state a denominator of 72 anywhere, and the printed 74 appears in two other places, so the alternative is recorded but is not treated as the explanation. Table 1 percentages reproduce with the printed denominators, so no alternative denominator was needed for them.

Exclusions. The paper does not disclose exclusions that would explain a denominator of 72. No exclusion was assumed.

Test-based claims. The methods name Fisher's exact test and the Wilcoxon rank sum test. The checks above recompute percentages and count sums only, not test statistics, because the test statistics are not reproducible from printed counts in this paper. The TP53 Fisher p of 0.023 is consistent with the derived 2 by 2 table, but that consistency is not a verified check.

Sibling splits. The Table 1 checks are count-to-percentage reconciliations, not subgroup conservation of means, so the sibling-variable requirement does not apply. No covariate-adjusted or survey-weighted means are used.

Cohort sizes. The paper prints 110 patients (99 SDS, 11 SDS-like), 83 without MN, 46 in the first age band and 98 with germline SBDS. These sizes are consistent with the Table 1 counts summed in the checks above.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN reports only that the printed counts and percentages reproduce from each other, within the rounding rule. It does not assess whether the mutation calls, the single-cell clone assignments, the structural models or the functional experiments are correct. It does not recompute any test statistic, because the counts needed for those tests are not printed.

The seven figures were not read as images. Five supplementary files were counted by precheck but not retrieved. The reference check returned HTTP 400 and checked zero references, so the retraction status of cited works was not screened. Precheck's external-registry lookup listed one Audit Science entry for the target DOI (assertion kind `audit_science_finding`). Its content was not retrieved or assessed here. Precheck raised no prior-scrutiny notice, so no `prior_scrutiny` object was filed.

Three printed values do not reproduce, as described above, and they are reported but not counted. The verdict does not include them as findings, and a reader should weigh them directly against the source text.
