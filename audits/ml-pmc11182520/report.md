# Audit Report: UDBRNet: A novel uncertainty driven boundary refined network for organ at risk segmentation.

- Work ID: `ml-pmc11182520`
- Track: `ml-compbio`
- DOI: `10.1371/journal.pone.0304771`
- PMCID: `PMC11182520`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc11182520` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11182520&retmode=xml` (SHA-256: `d5d83702895d798bafd07c8bc49cc131ec71161ef977bf53a66cb743939a256e`)

The article reports a deep-learning segmentation network (UDBRNet) for organs at risk in thoracic and abdominal CT, evaluated on two public datasets: SegThor, with 40 patients, and LCTSC, with 60 patients. Section 3.1 gives the splits: 32 SegThor patients for training and 8 for testing, and 36 LCTSC patients for training, 12 for testing and 12 for validation. Eight comparison architectures and the proposed model were trained and tested in nine experiments. Results are in Tables 1 and 2 (main comparison) and Tables 3 and 4 (ablations). The supplementary appendix and the code repositories named in the text were not downloaded, and the image content of Figures 4 to 7 was not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the proposed-model Dice and HD values stated in the abstract and in Sections 4.1 and 4.2, the dataset split sizes in Section 3.1, and the qualitative comparison statements. Quotations are short fragments from the cached source.

- Abstract: "dice accuracies of 0.80, 0.95, 0.92, and 0.94" (SegThor), and "0.71, 0.89, 0.85, 0.97, and 0.97" (LCTSC).
- Section 4.1: "achieves 0.80, 0.95, 0.92, 0.94 dice score and 0.81, 0.64, 0.33, 0.39 HD".
- Section 4.2: "It achieves dice scores 0.71, 0.89, 0.85, 0.97, 0.97 and HD scores 1.56, 0.67, 1.39, 0.60, 0.60".
- Section 3.1: "The 32 patients’ data were used for training, 8 patients’ data were utilized for testing" and "The 36 patients’ data are for training and left 12 for testing and 12 for validation".
- Section 4.1: "Our approach consistently surpasses baseline models ... attaining superior dice scores and reduced Hausdorff distances (HD)".

## Deterministic Forensic Verification

Twenty-nine checks were run and sealed as passing. Twenty-seven are matched-value comparisons (`claim_consistency`, mode `matched`) between a number printed in the text and the same quantity printed in a table: 4 abstract SegThor Dice values against Table 1; 5 abstract LCTSC Dice values against Table 2; 4 Section 4.1 Dice values and 4 Section 4.1 HD values against Table 1; and 5 Section 4.2 Dice values and 5 Section 4.2 HD values against Table 2. Each pair carries the same endpoint, arm, population, adjustment, scale and unit, with decimals of 2. Two are patient-split flow checks (`claim_consistency`, mode `flow`): 32 + 8 = 40 SegThor patients, and 36 + 12 + 12 = 60 LCTSC patients.

Every matched pair agrees, with one exception. Section 4.2 prints the LCTSC esophagus HD as 1.56, while Table 2 prints 1.57 (± 0.177). The gap is 0.01, which equals the sum of the two half-units at two decimals, so the pair passes at the stated tolerance. The other abstract and Section 4.1 and 4.2 values match their tables exactly.

The two patient-split checks are exhaustive partitions of the stated totals and contain no missing category. Count-only sums of this kind are not substantive on their own, and they are reported here only to confirm the Section 3.1 arithmetic.

Not sealed, because the paper does not state the relationship. The all-modules row of Table 3 (SegThor) matches the proposed-model columns of Table 1 in all 8 printed cells, and the all-modules row of Table 4 (LCTSC) matches Table 2 in all 10 cells. The text never says that the all-modules row is the proposed model, so the rows were not matched as the same quantity.

Not sealed, because no kernel mode tests a superiority claim. Several sentences in Sections 4.1 and 4.2 compare the proposed model with baselines, and the printed cells qualify them. On SegThor, the esophagus HD of DS-TransUNet is 0.65 against 0.81 for the proposed model, and the aorta HD of UNet++ is 0.35 against 0.39. Ties appear for esophagus Dice (0.80 for DS-TransUNet), heart Dice (0.95 for BASNet) and aorta Dice (0.94 for UNet++). On LCTSC, the spinal cord HD of DS-TransUNet is 0.64 against 0.67, heart Dice ties at 0.85 with DS-TransUNet, and the lung Dice values tie with baselines at 0.97. Printed margins for spinal cord Dice are 0.01.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is whether the printed text values are the same printed table values. Each matched pair is compared at two decimals. The tolerance for a matched pair is the two half-units, which is 0.01. Under that tolerance, a text value of 1.56 can stand for a table value of 1.57. A gap of 0.02 or more would have failed, and no sealed pair has a gap that large.

For the flow checks, the mechanism is whether the printed parts add to the printed total. A split of 32 and 8 that summed to 41 would have failed, as would a split of 36, 12 and 12 that summed to 61. Both printed sums are exact.

The second values after the plus-minus signs are not identified as standard errors, so no confidence interval or significance test was recomputed, and no counterfactual significance value is given. The printed variance-like second values are not stated to be standard deviations, so no GRIM-type or GRIMMER-type reconstruction was attempted.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the text value 1.56 and the table value 1.57 come from different rounding of the same underlying value. This is the explanation the tolerance accommodates, and it is consistent with the printed data.

Alternative explanation two: the text and table values differ because the text reports a different metric or population. The paper states both are for LCTSC and both report HD for the proposed model, so no change of population was found.

Alternative explanation three: the qualitative superiority statements reflect a different aggregation, such as an average across organs. The paper does not state an aggregation, and no average across organs is printed, so the statements were compared only with the organ-level cells.

Alternative explanation four: the ablation tables are not the proposed model. This cannot be excluded from the printed data, which is why the identity between the all-modules rows and the Table 1 and Table 2 columns is listed as unsealed and not as a confirmed match.

No missing data or excluded cases are disclosed for either dataset, so no alternative denominator was needed for the split checks.

## Limitations & Scope of Verdict

The verdict covers the printed Dice and HD values, the abstract and results text values that restate them, and the stated patient splits. It does not cover the supplementary appendix, the code repositories, the figure images, or the training logs, none of which were retrieved. The paper reports no statistical tests, so claims of significance are outside what the audit can recompute.

REPRODUCED_CLEAN reflects that all twenty-nine sealed checks pass. It does not endorse the qualitative superiority wording, which the printed cells support only in part, and those statements are listed above as unsealed.
