# Audit Report: Monogenic and polygenic inheritance become instruments for clonal selection.

- Work ID: `ml-pmc7415571`
- Track: `ml-compbio`
- DOI: `10.1038/s41586-020-2430-6`
- PMCID: `PMC7415571`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc7415571` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7415571&retmode=xml` (SHA-256: `588927d76caf6e6d5b99937fbbd96413f18528a687634df6c72dab576bdd0b1f`)

The target is the Loh, Genovese and McCarroll article published in Nature (DOI 10.1038/s41586-020-2430-6, PMCID PMC7415571). The canonical source is the PMC JATS XML anchor listed above, and its SHA-256 digest is recorded in the source snapshot. The published date of 2020-06-24 is taken from the JATS editorial metadata. The received and accepted dates are not present in the cached source.

The automated precheck of the cached full text reported one table (Extended Data Table 1), twelve figures, three supplement files, and one linked code repository (freeseek/mocha). Its text-level scans returned zero flags for NHST, fabrication-lead, fragility, retraction, and LLM-residue patterns. Its citation-integrity lookup returned an HTTP 400 error and checked zero references, so no citation-level result is claimed here.

The printed study design is a genotype-based analysis of 482,789 UK Biobank participants aged 40 to 70, in which 19,632 autosomal mosaic chromosomal alterations were identified. Association tests were restricted to 455,009 participants reporting European ancestry. Every number used in this report is either printed in the article text or in Extended Data Table 1, or it is derived by the computations described below. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The article states, for six loci, that inherited rare alleles were made homozygous by somatic CN-LOH mutations: "149 of 153 cases; binomial P=3.9×10–39" (verified source locator in the Results section).

For the MPL variants the article states: "244 of 244 cases, binomial P=7.1×10–74". For the remaining six loci it states: "233 of 239 cases" with a binomial P printed in the same sentence.

For the polygenic analysis the article states that "209 of all 312 combinations" exhibited a positive mean increase, with a sign-test P printed as 2.0×10–9.

For the direction prediction the article states: "59% (P=2.3×10–44) of 5,582 CN-LOH events". This is the claim whose printed P-value could not be reproduced (see the verification section).

Extended Data Table 1 lists, for each variant, an odds ratio with a 95% confidence interval and a within-table binomial P-value for the allelic shift. Four rows were selected as verified-source checks for the confidence-interval midpoint test. Their printed entries are: FH rs199822819, "28 (14-55)", with allelic-shift counts 1 and 8 and binomial P 0.039; NBN rs1187082186, "210 (92-484)", with counts 0 and 6 and binomial P 0.031; MPL rs28928907, "142 (111-184)", with counts 70 and 0 and binomial P 1.7×10-21; and TM2D3 70kb deletion, "555 (425-724)", with counts 2 and 110 and binomial P 2.4×10-30. The table caption quoted in the falsification fields describes the Fisher and binomial tests used for these values.

## Deterministic Forensic Verification

Four `table_ratio_and_subgroup` checks in `log_ratio_ci_midpoint` mode were run, one per selected row. Each check uses the printed odds ratio and its 95% limits at integer precision (decimals set to 0). Each check's verdict is REPRODUCED_CLEAN. The rounding bounds on the difference between the log of the geometric midpoint of the interval and the log of the odds ratio were computed directly from the half-unit rounding limits of the three printed numbers. For FH the difference lies between -0.0495 and 0.0311. For NBN it lies between -0.0008 and 0.0104. For MPL it lies between -0.0007 and 0.0135. For TM2D3 it lies between -0.0024 and 0.0013. In each case the interval contains zero, so the printed odds ratio is consistent with its printed interval at the printed precision.

Beyond the four registered checks, two further derived computations were made in this run but are not recorded as checks in the proof bundle, because no registered check type covers a one-sample binomial test or a sign test. First, all 38 data rows of Extended Data Table 1 were tested for midpoint consistency, and all 38 fell within rounding bounds. Second, the two-sided exact binomial P-value at p = 0.5 was recomputed for each row's allelic-shift counts. All 38 values agreed with the printed P-values at printed precision. Three printed values sit exactly on a half-unit boundary, and the article prints them with round-half-to-even behaviour: 0.0625 appears as 0.062, 0.125 as 0.12, and 0.625 as 0.62. This is recorded as an observed rounding convention and is not counted as a discrepancy.

Text-level binomial and sign-test values were recomputed exactly with integer arithmetic. The 149 of 153 count returns a two-sided P of 3.949×10-39 (derived), matching the printed 3.9×10-39. The 244 of 244 count returns 7.075×10-74 (derived), matching the printed 7.1×10-74. The 233 of 239 count returns 5.645×10-61 (derived), matching the printed 5.6×10-61. The sign test of 209 of 312 returns 1.957×10-9 (derived), matching the printed 2.0×10-9. The Bonferroni threshold for 616 variants is 0.05/616 = 8.117×10-5 (derived), matching the printed P<8.1×10-5.

The printed P=2.3×10-44 for the 59% direction-prediction accuracy was not reproduced. Under a two-sided 50% binomial null on 5,582 events, 3,293 correct predictions (59.0%, derived) give P=2.650×10-41 (derived). The article does not state the null model for this test, and the accuracy comes from 10-fold cross-validation, so this discrepancy is recorded and not counted.

The burden statement of 22 individuals against 1.28 expected, printed as P=2.8×10-20, was not reproduced. A Poisson upper tail at mean 1.28 gives 5.98×10-20 (derived). A binomial with n=271 and p=1.28/271 gives 2.74×10-20 (derived). Neither matches the printed value, and the article's per-variant frequency inputs are not printed, so the test cannot be reconstructed exactly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the null comparison used throughout this report. Under the null that a CN-LOH event is equally likely to duplicate either inherited allele, each heterozygous event favours the risk allele with probability 0.5. Under that null the printed 244 of 244 MPL events have a two-sided binomial P of 7.075×10-74 (derived), which matches the printed value only under the two-sided convention. A one-sided value would be 3.54×10-74 (derived), which would print as 3.5×10-74. The article's convention is therefore two-sided, consistent with its stated use of two-sided tests in the Methods.

For the 59% direction-prediction claim, a counterfactual value was computed. If the printed P=2.3×10-44 is taken as a two-sided 50% binomial test on 5,582 events, the implied number of correct predictions is 3,312 (59.3%, derived), which gives P=2.245×10-44 (derived). The printed 59% corresponds to 3,293 correct predictions and gives P=2.650×10-41 (derived). The two statements therefore cannot both hold under that null, and the difference is recorded as a discrepancy without assigning a cause.

For the four odds-ratio checks, the rounding sensitivity is the width of the bounds reported above. The widest bound among the four rows is 0.0495 in absolute value, for the FH row, and that row carries the most rounding uncertainty. All four bounds contain zero, so no row depends on a single rounding choice to remain consistent.

## Falsification Checks & Alternative Explanations

The first alternative explanation for a midpoint mismatch is an asymmetric interval produced by a method such as a profile-likelihood or exact interval. An asymmetric interval would place the log-scale midpoint away from the printed odds ratio by more than rounding bounds. None of the four selected rows, and none of the 38 rows, showed such a shift. The article does not state the interval method in the text used for this run, so the check establishes only that the printed intervals are arithmetically symmetric on the log scale.

The second alternative explanation concerns the round-half-to-even convention noted above. If the article had used conventional half-up rounding, three printed binomial values would differ in the last digit. This is a formatting convention rather than a numerical discrepancy.

The third alternative explanation concerns the 59% claim. The printed P-value may come from a different null, such as a permutation distribution of cross-validated accuracy, or from a different count of independent events. The article's text does not state either, so no cause is assigned.

The methods quote used for the falsification fields is the Extended Data Table 1 caption sentence that names the two-sided Fisher test and the binomial test. The Fisher counts behind those P-values are not printed in the table, so the Fisher-based P-values were not recomputed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the four registered `log_ratio_ci_midpoint` checks in this bundle, which are the rows FH, NBN, MPL and TM2D3. The derived binomial and sign-test comparisons in the verification section support the same reading but are not registered checks. The verdict does not assess the biological interpretation, the UK Biobank cohort, the genome-wide association models, the 616-variant fine-mapping, the polygenic score construction, or the MoChA software at the linked repository.

The regression and association analyses rely on individual-level UK Biobank genotype and phenotype data, which are not deposited in the cached source, so they could not be re-estimated. The Fisher association P-values in the table cannot be recomputed because case counts are not printed. The cross-validated direction-prediction models and the burden test depend on inputs that are not printed. The supplementary tables were not read in this run, so the exact allelic-shift and burden inputs were not checked beyond what the main article and Extended Data Table 1 print.

The citation-integrity lookup failed with an HTTP 400 error, so no reference-level claim is made. The verdict is limited to the arithmetic consistency of the printed values, and it is not a statement about whether the associations are causal.
