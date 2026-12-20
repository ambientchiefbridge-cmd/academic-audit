# Audit Report: dbCAN3: automated carbohydrate-active enzyme and substrate annotation.

- Work ID: `ml-pmc10320055`
- Track: `ml-compbio`
- DOI: `10.1093/nar/gkad328`
- PMCID: `PMC10320055`
- Journal: Nucleic acids research

## Target Work & Canonical Source Anchors

The target is a 2023 Nucleic Acids Research tool paper describing dbCAN3, a web server and standalone package (`run_dbcan`) that adds three substrate-prediction approaches to carbohydrate-active enzyme (CAZyme) annotation. The canonical source is the PMC JATS full text, `pmc_pmc10320055` (`jats_xml`, SHA-256 `f1a68daad2fd78683d919c2b6525c7b7bf0ebeb8466b652298c1d64de11429a9`), cached in the local desk folder. The paper contains one table (Table 1, performance of approaches A, B and C) and four figures. The figures were not read as images, and no value that appears only in a figure is used in any check.

The evaluation sections print the counts used here. Approach A uses 642 CAZymes, of which 522 receive a substrate and 385 match the ground truth. Approach B splits 603 PULs into 106 testing and 497 training PULs, and 93 testing PULs receive a substrate, 69 of them correctly. Approach C takes the same 106 testing PULs, of which 39 receive a substrate and 37 are correct. The subfamily section prints 426 families, 26,041 subfamilies, 3,003 subfamilies with EC numbers, 2,348 with one EC number, 655 with more than one, and 23,038 with none. Precheck reported no editors, no clinical trial identifiers and no PRIOR_SCRUTINY notice. Its reference check returned HTTP 400 and checked zero references, so retraction status of cited works was not screened.

## Audited Claims & Verbatim Quotes

The audited claims are the printed percentages in the evaluation text and in Table 1, plus the printed count totals in the subfamily and split sections. Each source locator below was produced by `python tools/desk.py quote` and passed its Gate A check.

- Approach A: "We found 522/642 = 81% (coverage, Table 1 ) CAZymes were assigned with at least one substrate."
- Approach A: "385/522 (74%) CAZymes received predicted substrates that matched the substrate labels."
- Approach A: "overall recall = 385/642 = 60%".
- Approach B: "We found 93/106 = 88% (coverage, Table 1 ) testing PULs were assigned with at least one substrate."
- Approach B: "Out of the 93 PULs, 69 (74%) received predicted substrates that matched the substrate labels."
- Approach B: "overall recall = 69/106 = 65%".
- Approach C: "We found 39/106 = 37% (coverage, Table 1 ) PULs were assigned with at least one substrate."
- Approach C: "Out of the 39 PULs, 37 (95%) received predicted substrates that matched the substrate labels."
- Approach C: "overall recall = 37/106 = 35%".
- Subfamilies: "226 (53.1%) of the 426 CAZyme families contain experimentally characterized CAZy proteins with more than one EC numbers" (the quoted locator is the leading clause, "226 (53.1%) of the 426").
- Subfamilies: "only 655 (21.8%) subfamilies have more than one EC numbers".
- Subfamilies: "There are 2348 subfamilies with only one EC number".
- Subfamilies: "we have classified 426 CAZyme families into 26041 CAZyme subfamilies".
- Subfamilies: "23 038 CAZyme subfamilies contain no experimentally characterized".
- Split: "randomly split 603 PULs of dbCAN-PUL into two datasets (1:4 ratio): 106 PULs as testing, and 497 PULs as the training".

## Deterministic Forensic Verification

Rows run: 13. Rows sealed: 13. Rows 1 to 11 are `contingency` checks that reconcile a printed percentage with its printed count and denominator. Rows 12 and 13 are `claim_consistency` checks in `flow` mode that test exhaustive count sums. The flow rows carry the kernel unit label `observations`, the closest unit the kernel accepts; the units actually counted are subfamilies with EC numbers (row 12) and PULs (row 13). All 13 rows reproduce, and each is substantive under the brief.

Percentage rows. Every number in each check's parameters is printed in the paper and is bound to a verbatim quote. The `table` parameter holds only the printed count and denominator, so no derived cell is entered and no chi-square or Fisher test is requested. Each check therefore tests percentage reconciliation only. Exact ratios are computed with Python, and the printed value must fall in the half-unit band of its printed precision.

| Row | Count / denominator (printed) | Exact ratio | Printed | Half-unit band |
| --- | --- | --- | --- | --- |
| 1 A coverage | 522 / 642 | 81.3084 | 81 | [80.50, 81.50) |
| 2 A precision | 385 / 522 | 73.7548 | 74 | [73.50, 74.50) |
| 3 A recall | 385 / 642 | 59.9688 | 60 | [59.50, 60.50) |
| 4 B coverage | 93 / 106 | 87.7358 | 88 | [87.50, 88.50) |
| 5 B precision | 69 / 93 | 74.1935 | 74 | [73.50, 74.50) |
| 6 B recall | 69 / 106 | 65.0943 | 65 | [64.50, 65.50) |
| 7 C coverage | 39 / 106 | 36.7925 | 37 | [36.50, 37.50) |
| 8 C precision | 37 / 39 | 94.8718 | 95 | [94.50, 95.50) |
| 9 C recall | 37 / 106 | 34.9057 | 35 | [34.50, 35.50) |
| 10 families with more than one EC | 226 / 426 | 53.0516 | 53.1 | [53.05, 53.15) |
| 11 subfamilies with more than one EC | 655 / 3003 | 21.8115 | 21.8 | [21.75, 21.85) |

All eleven percentage rows reproduce. Rows 1 to 9 are the unweighted columns of Table 1, and rows 1, 4 and 7 are the Table 1 coverage cells. Rows 10 and 11 are the subfamily percentages.

Count-sum rows. Row 12 checks 2,348 + 655 = 3,003 subfamilies with EC numbers, partitioned by the number of EC numbers. Row 13 checks 106 + 497 = 603 PULs in the testing and training split. Both sums hold exactly, and all five counts are printed.

Weighted columns. Table 1 also prints weighted precision and recall (81, 60, 91, 66, 84 and 35, read from the table). These were not recomputed. A weighted precision or recall is a class-weighted average, and the per-class counts that would be needed are not printed. These printed values are therefore read off the table and are not counted as verified.

Near-threshold rows. Row 10 sits 0.0016 points above its lower band edge (53.0516 against 53.05). Row 11 sits 0.0615 points above its lower edge (21.8115 against 21.75). Row 1 sits 0.19 points below its upper edge (81.3084 against 81.50). All three reproduce, but their margins are small.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the count structure behind Table 1. It is a schematic and carries no values that are not printed in the text.

For each percentage row, the table below lists which counts over the same printed denominator would reproduce the printed value. These are derived by enumerating integer counts, not asserted. For row 1, counts from 517 to 523 reproduce 81, and the printed count of 522 is one of them. For row 2, counts from 384 to 388 reproduce 74, and the printed 385 is one of them. For row 3, counts from 382 to 388 reproduce 60. For rows 4 to 9, the printed count is the only integer in the denominator that reproduces its printed value. For row 10, only 226 reproduces 53.1 over 426. For row 11, the counts 654, 655 and 656 reproduce 21.8 over 3,003.

Because every printed value reproduces from its printed count, no counterfactual count is needed to explain a discrepancy. The sensitivity result is that the Table 1 percentages are consistent with the printed counts, and the counts are narrow for rows 4 to 10.

## Falsification Checks & Alternative Explanations

Alternative denominators. For approach B precision, the printed 74 reproduces only with the 93 assigned PULs as the denominator. Over the full 106, 69 gives 65.1, which is the printed recall value, so the two Table 1 values are consistent with the two denominators the text states. Approach A coverage and precision reproduce with the stated denominators, and no alternative denominator was needed.

The 1:4 split. The text describes the split of 603 PULs as a 1:4 ratio, and prints 106 testing and 497 training PULs. The printed counts give a ratio of about 1:4.69. An exact 1:4 split of 603 would give about 120.6 testing and 482.4 training PULs. This is a description-versus-count discrepancy. It is not a kernel failure, because the count sum 106 + 497 = 603 holds (row 13), and the split mode of the check requires pinned CSV sources that the paper does not provide. It is reported here and not counted.

Database size. The paper states that dbCAN-PUL contains 654 PUL-substrate pairs (Figure 2 caption and approach B text), while approach B draws its 603 PULs from that database. The text does not state how the 51 difference was chosen. This is an unexplained count difference, reported and not counted.

Sibling checks. The checks above are count-to-percentage reconciliations, not subgroup conservation checks, so no sibling-variable split applies. No covariate-adjusted or weighted means are used.

Not counted. The weighted precision and recall values, the 735,699 CAZy proteins and their printed 74.3 percent coverage (the total CAZy protein count is not printed, so the coverage cannot be recomputed), and the 1:4 description are all left out of the checks. The 23 038 subfamilies with no EC numbers are printed with a space separator, so they could not be bound to a literal token; they were not used in a flow check, and the 3,003 + 23,038 = 26,041 total is therefore not tested.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN reports only that the printed counts and percentages reproduce from each other. It makes no claim about whether the predicted substrates are biologically correct, and it does not test the software. The run_dbcan code was not re-executed, and the supplementary data file was counted but not retrieved or read.

The figures were not read as images. The values from Figure 1B are taken from its caption text, which matches the body text. The Crossref reference check returned HTTP 400 and checked zero references, so the retraction and expression-of-concern status of cited works was not screened. Precheck found no prior-scrutiny notice for the target DOI.

Weighted precision and recall in Table 1 were read off the table and not recomputed. The total CAZy protein count needed to check the printed 74.3 percent coverage is not in the paper, so that figure is not verified.
