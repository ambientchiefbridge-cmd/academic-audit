# Audit Report: Interpretable classification of Alzheimer's disease pathologies with a convolutional neural network pipeline.

- Work ID: `ml-pmc6520374`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-019-10212-1`
- PMCID: `PMC6520374`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc6520374` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6520374&retmode=xml` (SHA-256: `04d507dc8ccf6fbeeb519ef4e9113793fbc88cee9364a740d7c0bf27d38e6630`)

The paper describes a convolutional neural network trained on annotated image tiles from immunostained brain slides. Each tile is labelled with one or more of three morphology classes: cored plaque, diffuse plaque, and cerebral amyloid angiopathy (CAA). The data are summarized in two printed tables. Table 1 gives annotated tile counts and percentages by project phase. Table 2 gives class counts by training, validation and test split, with AUROC and AUPRC values. The Results text states that Phase I and Phase II were combined and randomly split into 70,000 tiles, of which 66,030 were annotated and 3,970 were IHC-negative. It also states that Phase III is a separate hold-out set of 10,873 tiles from 10 slides.

Only the JATS full text was available for this audit. Supplementary tables and figures are not part of the cached source, and the per-tile model predictions behind the AUROC and AUPRC values were not available. Those values were therefore not recomputed.

## Audited Claims & Verbatim Quotes

The audited numbers are the printed rows of Table 1, reproduced here as printed:

| Phase | Cored plaque | Diffuse plaque | CAA | Total |
| --- | --- | --- | --- | --- |
| Development phase I | 1233 (2.24%) | 46,650 (84.82%) | 778 (1.14%) | 55,001 |
| Development phase II | 1035 (9.38%) | 7610 (69.00%) | 1405 (12.74%) | 11,029 |
| Development total | 2268 (3.43%) | 54,260 (82.17%) | 2183 (3.31%) | 66,030 |
| Test (phase III) | 83 (0.76%) | 10,234 (94.12%) | 7 (0.06%) | 10,873 |

The table footnote reads: "Remaining unlisted percentages correspond to Not Sure or Flagged labels (see Methods)." The Table 2 test row, also as printed, is: Test, 10,873 images, 98 cored plaque, 10,480 diffuse plaque, 7 CAA, AUROC 0.993, AUPRC 0.743. The verified source spans for every check are recorded in `proof.json`.

The Results text gives the Phase I shares as "84.8%" diffuse, "2.2%" cored and "1.1%" CAA. The CAA share in the text matches the printed 1.14%, not the count-based value derived below.

## Deterministic Forensic Verification

Eight checks are sealed: four percentage checks on the Table 1 rows (contingency) and four denominator conservation checks on the Table 1 columns and total (supplement conservation). One of the eight is a finding.

Results of the sealed rows, using the kernel outputs:

| Check | Row or column | Result |
| --- | --- | --- |
| chk-1 | Phase I percentages | Cored 2.24 and diffuse 84.82 reproduce. CAA 1.14 does not: 778/55,001 = 1.4145%, which rounds to 1.41. Finding. |
| chk-2 | Phase II percentages | 9.38, 69.00 and 12.74 reproduce. |
| chk-3 | Development total percentages | 3.43, 82.17 and 3.31 reproduce. |
| chk-4 | Test (phase III) percentages | 0.76, 94.12 and 0.06 reproduce. |
| chk-5 | Total column | 55,001 + 11,029 = 66,030. |
| chk-6 | Cored column | 1,233 + 1,035 = 2,268. |
| chk-7 | Diffuse column | 46,650 + 7,610 = 54,260. |
| chk-8 | CAA column | 778 + 1,405 = 2,183. |

Sibling check: the four Table 1 conservation rows (total, cored, diffuse, CAA) all pass, so there are no sibling failures to list.

Rows near a rounding threshold. Each value below was computed from the printed counts to four decimals. All of them reproduce at the printed precision. Development total cored is 3.4348 (printed 3.43, 0.0002 below the 3.435 boundary). Development total diffuse is 82.1748 (printed 82.17, 0.0002 below 82.175). Phase II cored is 9.3844 (printed 9.38, 0.0006 below 9.385). Test diffuse is 94.1231 (printed 94.12, 0.0019 below 94.125). Development total CAA is 3.3061 (printed 3.31, 0.0011 above 3.305). Phase I diffuse is 84.8166 (printed 84.82, 0.0016 above 84.815).

Class counts in Table 2 were compared with Table 1. They are higher in Table 2 for most classes:

| Tiles | Class | Table 1 | Table 2 | Difference |
| --- | --- | --- | --- | --- |
| Development (Table 2 training plus validation) | Cored | 2,268 | 2,522 | +254 |
| Development | Diffuse | 54,260 | 55,610 | +1,350 |
| Development | CAA | 2,183 | 2,353 | +170 |
| Test (phase III) | Cored | 83 | 98 | +15 |
| Test (phase III) | Diffuse | 10,234 | 10,480 | +246 |
| Test (phase III) | CAA | 7 | 7 | 0 |

These rows carry no verdict because the two tables may use different counting units, as described under the falsification checks. The image counts reconcile: 61,370 + 8,630 = 70,000 = 66,030 + 3,970, as printed in the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Phase I CAA cell. The printed value is 1.14%. The printed count is 778 and the printed Phase I total is 55,001, which gives 1.4145% (derived). A printed value of 1.14% at this denominator corresponds to exact values from 1.135% to 1.145%, and so to counts from 625 to 629 (derived from the rounding interval). The printed count of 778 is consistent with the printed CAA column: 778 + 1,405 = 2,183 matches the development total (chk-8). The discrepancy therefore sits in the printed percentage, not in the count. The printed digits 1.41 and 1.14 are a transposition of each other. That is a reading of the digits, not a value the paper prints, so it is recorded here and not used in the check.

The footnote supplies a remainder for unlisted labels but no printed value. With the recomputed 1.41%, the unlisted share is 100 minus 2.24, 84.82 and 1.41, which is 11.53%. The count-based unlisted share is 6,340 of 55,001, which is 11.53% (both derived). With the printed 1.14%, the same share would be 11.80%.

Sensitivity to the denominator. Dividing 778 by other printed or derived denominators gives 1.5988% with 48,661 (listed classes only), 1.1783% with 66,030 (development total), and 35.64% with 2,183 (CAA development total). Only the 66,030 case lies near the printed value, and it rounds to 1.18%, not 1.14%. The kernel rerun with these alternatives confirms that no alternative denominator reproduces the printed 1.14%.

## Falsification Checks & Alternative Explanations

Phase I CAA cell. Alternatives tested: (a) other denominators, listed above, none of which reproduces 1.14%; (b) half-up and half-even rounding, which both give 1.41% from 1.4145%; (c) the table footnote. The footnote explains the unlisted remainder labels but gives no denominator that would produce 1.14% for CAA. The Results text repeats the 1.1% value, so the text and the table carry the same printed figure. No benign alternative in the paper reproduces the printed value.

Class counts in Tables 1 and 2. The Results state that a single tile "could contain more than one object" and that the networks were trained "to determine the presence or absence of all morphologies in each tile". The Table 1 note says the remaining percentages are Not Sure or Flagged labels, which fits one label per annotated object. If Table 2 counts every class present in a tile, its counts would be equal to or higher than those in Table 1, and all six comparisons follow that pattern. The paper does not state the unit used in either table, so the difference cannot be settled from the printed text.

The Results also say performance was reached "using fewer than 2000 training examples of each minority class", while the Table 2 training row prints 2,141 cored and 2,227 CAA tiles. This comparison depends on the same unstated unit.

Sibling conservation. All four Table 1 columns pass the same denominator conservation check. No sibling variable fails, so no failure needs to be listed.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in Table 1 and Table 2, the footnote, and the Results sentences cited above. It does not cover the supplementary tables, the supplementary figures, the blinded 30-slide comparison with CERAD scores, the saliency analysis, or the learning-curve analysis, because their source data were not in the cached full text. The AUROC and AUPRC values were not recomputed because the per-tile predictions are not printed.

The finding is an arithmetic one about a single printed percentage. It does not assess whether the model is valid or whether its conclusions hold. The authors may have a corrected table in supplementary material or an erratum that was not available to this audit, and that possibility is stated here for the reader.

Precheck surfaced no retraction, expression of concern, or public scrutiny notice for this work. Precheck also reported no printed statistical tests (nhst_scanned = 0). The audit's checks are the table and count checks listed above.
