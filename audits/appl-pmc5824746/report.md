# Audit Report: Identifying risk factors for blindness from primary open-angle glaucoma by race: a case-control study

- Work ID: `appl-pmc5824746`
- Track: `applied-econ`
- DOI: `10.2147/opth.s143417`
- PMCID: `PMC5824746`
- Journal: Clinical Ophthalmology (Auckland, N.Z.)

## Target Work & Canonical Source Anchors

- `pmc_pmc5824746` (`jats_xml`): the cached JATS full text, with its tables and Methods. The PMC record and its figure images were read as printed. The study is a retrospective case-control analysis of 95 blind POAG cases drawn from a 1,454-patient Duke glaucoma dataset. Of these, 80 were matched to non-blind controls and 56 matched pairs were analysed: 37 black pairs (21 men, 16 women) and 19 white pairs (9 men, 10 women).
- Printed tables: Table 1 (demographics), Table 2 (presentation), Table 3 (treatment course), Table 4 (adjusted odds ratios). The flowchart (Figure 1) is an image; it was checked only against the counts printed in the text.
- Supplementary material: none is cited in the cached text. Underlying chart records were not retrieved.

## Audited Claims & Verbatim Quotes

Claims that were tested against the printed tables:

- Methods: "Of the 95 blind POAG cases identified, 80 could be matched to non-blind POAG controls", and "Of these original 80 case-control pairs, a total of 24 pairs were excluded", leaving "56 case-control pairs".
- Methods: "Of 4,707 total unique patients identified, the medical records of 1,629 were randomly selected for abstraction. After initial chart review, 174 patients were excluded due to lack of available electronic medical record documentation (n=135), lack of glaucoma diagnosis (n=39), or not being seen by the glaucoma service (n=1). The remaining 1,454 were included in the dataset."
- Methods: "Fisher's exact test was also used to compare history of prior treatments before presentation for the two case-control sets." and "A chi-squared test was used to compare types of prior glaucoma treatments at presentation between cases and controls."
- Results: "there was no statistically significant difference in blindness at presentation between black cases (24/37) and white cases (14/19) (p=0.560)."
- Results: "History of any glaucoma surgery was significantly associated with POAG blindness for white patients (p=0.013) but not for black patients (p=0.089)."
- Abstract: "black cases underwent significantly more glaucoma surgeries than matched controls (2.4 versus 1.2, p=0.001)"; "odds ratio [OR] 1.6, 95% CI 1.1-2.2" for black patients and "OR 1.5, 95% CI 0.7-3.2" for white patients.

## Deterministic Forensic Verification

Seven checks are sealed, all as discrepancies. Five are 2x2 p-value checks (`contingency`), one is a count-sum check (`supplement_conservation`), and one is a percentage check (`grim`). No check was sealed as clean, and the verdict is FINDING_CONFIRMED.

Method for the p-values. Each printed p in Tables 2 and 3 that compares a binary count between cases and controls was recomputed from the printed counts and group size (37 black pairs, 19 white pairs). Two-sided Fisher exact, Pearson chi-squared (uncorrected), Yates-corrected chi-squared and the likelihood-ratio form were all computed and compared with the printed p at its printed decimals.

Sealed p-value discrepancies. None of the four forms reproduces any of these five values, and Fisher is the form pinned in the kernel.

| Row | Counts | Printed p | Fisher | Pearson | Yates |
| --- | --- | ---: | ---: | ---: | ---: |
| Uveitis, black | 2/37 and 1/37 | 0.674 | 1.0000 | 0.5556 | 1.0000 |
| History of glaucoma surgery, black | 14/37 and 6/37 | 0.089 | 0.0654 | 0.0363 | 0.0669 |
| Alpha agonist, white | 8/19 and 2/19 | 0.62 | 0.0625 | 0.0271 | 0.0655 |
| Laser trabeculoplasty in follow-up, black | 5/37 and 9/37 | 0.252 | 0.3739 | 0.2351 | 0.3732 |
| Laser trabeculoplasty in follow-up, white | 3/19 and 2/19 | 0.934 | 1.0000 | 0.6313 | 1.0000 |

The uveitis value repeats the diabetic retinopathy p for black patients (0.674), whose counts do reproduce it. The alpha agonist value is about ten times the Fisher p, which is what a dropped zero would give.

Passing p-values (not sealed). The other printed binary p-values reproduce under two-sided Fisher exact, including the nine remaining drug-class rows (for example alpha agonist, black, 0.0433 against 0.043, and pilocarpine, black, 0.0352 against 0.035) and the presentation blindness comparison (24/37 against 14/19, p = 0.560).

The Methods describe the drug-class test in two ways. One sentence names Fisher's exact test for "history of prior treatments before presentation"; another names a chi-squared test for "types of prior glaucoma treatments at presentation". The printed drug-class values follow Fisher, not chi-squared. Because Fisher is named for prior treatments, those rows are treated as reproduced.

Count-sum check. The text gives 174 excluded patients. Its three listed reasons sum to 135 + 39 + 1 = 175. The included count of 1,454 and the 1,629 records selected also imply 175 exclusions (1,629 - 1,454). The gap is one unit, which a single-digit change closes (174 to 175). The paper gives no explanation for the difference. Sealed as SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY.

Percentage check. The printed n (%) cells in Tables 1 to 3 were recomputed from their counts and group sizes, and one does not reproduce: black-case other ocular procedure, 13 (36%), under the header n = 37. 13/37 is 35.14%, and no whole count with denominator 37 rounds to 36%. A base of 36 fits both printed values in that row: 13/36 is 36.1%, and Fisher exact on 13 of 36 against 9 of 37 gives 0.3151, the printed p of 0.315. One black case with no value for this row would explain it, but the table does not say so. The percentage is sealed as ARITHMETIC_IMPOSSIBILITY at the printed n, and the p-value is treated as reproduced.

Table 4 odds ratios. For each printed OR and CI, the geometric midpoint of the limits was compared with the printed OR. All 19 printed OR cells agree within the rounding of the printed limits. The white OR for prior glaucoma surgery is printed as 9.3 in Table 4 and 9.2 in the text; both fall within the rounding of the printed CI (1.6 to 52.6), so this is recorded, not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed p-value, the printed value is replaced by the Fisher value and the decision at alpha 0.05 is recorded. None changes: all five printed values and all five Fisher values are above 0.05. Two rows depend on the test. For alpha agonist, white, and glaucoma surgery history, black, the uncorrected chi-squared p (0.027 and 0.036) is below 0.05. The surgery comparisons that the abstract reports (total surgeries 2.4 against 1.2, p = 0.001) are rank-sum tests. Their p-values cannot be recomputed from the printed means and SDs, and no sealed check touches them.

For the count-sum gap, the one-unit change (175 in place of 174) is the only change that closes the sum. Using 175, the included count 1,454 and the selected count 1,629 agree. The 95-case, 80-matched and 56-pair counts all reconcile with the Methods, so the gap does not propagate into the analysed sample.

For the percentage check, the nearest values on n = 37 are 35.14% and 37.84%. Changing the base from 37 to 36 closes both the percentage and the p-value in that row.

## Falsification Checks & Alternative Explanations

Alternative 1: the p-values were computed on fewer patients than the header states. Every pair of bases down to eight below the header was tried, keeping only those that still give the printed percentages. None reproduces the five sealed p-values. The same search does explain the other ocular procedure row in black patients, which is why that p-value is not sealed.

Alternative 2: the printed p-values are rounded differently. Each printed p was compared at its printed decimals (three for most, two for 0.62). All five gaps are far larger than half a unit.

Alternative 3: another test was used. Fisher, Pearson, Yates and likelihood-ratio forms were computed for every sealed row, and none matches. The five rows therefore fail whichever sentence of the Methods applies.

Alternative 4: a missing value explains the 36%. This is likely, as shown above. It is still a conflict between the printed percentage and the printed n, because no missing value is stated for Table 3.

Alternative 5: the 174 count reflects a different exclusion rule. The text lists three reasons introduced as the full set, and the included count agrees with 175, so no other rule is evident.

Unsealed items, with reasons. (1) Wilcoxon rank-sum p-values for continuous rows, including the surgery counts (p = 0.001), the follow-up years and the medication changes, cannot be recomputed from summary statistics. (2) The power of 17% and the difference-in-differences p of 0.175 need inputs not printed. (3) The better-eye visual-field rows have unequal Ns (14, 29, 7 and 16) with no missing-data statement in the text. (4) The Figure 1 flowchart was not retrieved, so its counts were checked against the text only.

## Limitations & Scope of Verdict

The verdict covers the arithmetic of printed values in this cached JATS full text. The underlying chart records, the flowchart image and any supplementary material were not retrieved. Rank-based p-values and the difference-in-differences estimate cannot be tested from the printed tables. The sealed findings are table-level inconsistencies: five p-values that do not follow from the printed counts, one count that does not sum, and one percentage that is not possible at its printed denominator. None of them is the surgery comparison in the abstract, and their headline impact is recorded as does_not_affect_headline. The drug-class block is read as Fisher's exact test; if the chi-squared sentence was meant instead, six more printed p-values in that block would not reproduce.
