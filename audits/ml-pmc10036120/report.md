# Audit Report: Evidence for embracing normative modeling.

- Work ID: `ml-pmc10036120`
- Track: `ml-compbio`
- DOI: `10.7554/elife.85082`
- PMCID: `PMC10036120`
- Journal: eLife

## Target Work & Canonical Source Anchors

- `pmc_pmc10036120` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10036120&retmode=xml` (SHA-256: `b584e78cc6c06882845019af0ae0a958f2b890ec102d2a4873379e74faa267fa`)

The target is a 2023 eLife article that expands open normative-model repositories for cortical thickness and resting-state functional connectivity, then compares normative-model deviation scores with raw features in three benchmarks: mass univariate group difference testing, support vector classification, and principal-component regression. The benchmark samples are the Human Connectome Project young-adult sample (regression), and the COBRE and University of Michigan samples (schizophrenia versus control). Table 1 gives each sample's N, age and female/male percentages for the cortical-thickness and functional-network analyses. Table 2 gives the benchmark results.

Audited from the cached full-text JATS XML only. Supplementary file 1 (site-level sample sizes and sex distributions) was not retrieved, and the figures were not used as a source of numbers. The cached record also contains a reviewer-comment section. It was read, and it is not used as evidence for any number in this report.

## Audited Claims & Verbatim Quotes

The Table 1 rows that carry the sex percentages were checked against their printed sample sizes. The verbatim rows used as locators are:

- HCP row, cortical-thickness block: "529 28.8, 3.6 53.4, 46.6"
- HCP row, functional-network block: "499 28.9, 3.6 54.3, 45.6"
- UMich row, both blocks: "89 32.6, 9.6 50.6, 49.3" and "87 33.0, 10.1 50.6, 49.3"

The Table 2 difference column and the regression text were also checked. The text states: "there was only an improvement of 0.008 in the deviation score model compared to the raw data model (MSE = 0.708)". The classification text states "a classification accuracy of 87% (AUC = 0.87)", and the same paragraph calls 0.43 the "AUC" of the raw model. The quantity is an AUC throughout the table, so the word "accuracy" in that sentence is a labelling mismatch, not a numerical one.

## Deterministic Forensic Verification

Rows run: 12 Table 1 sex-share rows (six samples, female and male each), each tested as a binary proportion against its printed N with half-up rounding to three decimals; 6 difference-column rows in Table 2; 1 denominator check on the 136 functional network pairs in Figure 2.

Sealed: 5 checks, all `grim` with `ARITHMETIC_IMPOSSIBILITY`. Two are the female and male shares of the cortical-thickness HCP sample (53.4 and 46.6 at N 529). The other three are the male shares of the functional-network HCP sample (45.6 at N 499), the UMich cortical-thickness sample (49.3 at N 89), and the UMich functional-network sample (49.3 at N 87). For those three, the printed female share fixes a whole-number count, and the complement implies the male share one unit of the last printed digit higher (45.7, 49.4 and 49.4). The printed pair sums to 99.9% in each of the three, so a single digit is changed relative to the complement.

Rows that miss or sit at a threshold, all listed here:

1. HCP cortical-thickness sample, N 529: female 53.4 and male 46.6 are both impossible at N 529 under half-up rounding (282 gives 53.31; 283 gives 53.50; 246 gives 46.50; 247 gives 46.69). Both are sealed. Both printed values are reproduced at N 528 (282 gives 53.41; 246 gives 46.59), and at some smaller denominators, but the table prints N 529 and states no other denominator.
2. HCP functional-network sample, N 499: male 45.6 is sealed (see above).
3. UMich cortical and functional samples: male 49.3 is sealed for both (see above).
4. Table 2 regression difference: the printed MSEs 0.699 and 0.708 give a difference of -0.009 when subtracted directly, but the printed difference is -0.008. The rounding bounds give true differences between -0.0100 and -0.0080 (exclusive), and -0.008 is attainable: 0.6994 and 0.7077 give -0.0083, which rounds to -0.008. This is inside the rounding tolerance and is not a finding.

The remaining rows reproduce. The COBRE cortical-thickness and functional-network shares are each reproduced by a whole-number count (30 and 94 of 124; 28 and 93 of 121). The HCP functional female share (271 of 499 gives 54.31%) and the UMich female shares (45 of 89 and 44 of 87) reproduce. The Table 2 classification differences (0.87 minus 0.43 is 0.44; 0.69 minus 0.68 is 0.01) and the functional regression difference (0.877 minus 0.890 is -0.013) reproduce exactly. The 136 network pairs match 17 networks taken two at a time.

Not tested: the group-difference counts (117 of 187 regions, 50 of 136 pairs) have no printed test statistic that can be recomputed; the 187-region denominator is not explained in the cached text. The Mann-Whitney p-values for the extreme-deviation counts (0.0029, 0.013, 0.0067) cannot be recomputed because the U statistics and group counts for those tests are not printed. The permutation significance markers in Table 2 cannot be recomputed because the permutation statistics are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is arithmetic. When two printed shares partition a sample, the male count is the total minus the female count. For the three sealed male-only rows the printed female share fixes that count, and the complement share prints one unit of the last digit above the printed male share. The printed value is therefore not the complement of the printed female share at the printed N.

Printed values: the three sample sizes (529, 499, 89, 87) and the female and male shares (53.4/46.6, 54.3/45.6, 50.6/49.3, 50.6/49.3). Derived values: the whole-number counts and their shares. No value in this section was read off a figure image.

Rounding bounds, computed: a printed share of 49.3 with half-up rounding admits true shares from 49.25% to 49.35%. At N 89 that band corresponds to 43.83 to 43.92 participants, and at N 87 to 42.85 to 42.93. Neither interval contains an integer. A printed share of 45.6 at N 499 admits 227.29 to 227.79 participants, which contains no integer. At N 529, a printed 53.4 admits 282.22 to 282.75 participants and a printed 46.6 admits 246.25 to 246.78, and neither interval contains an integer.

Sensitivity to the denominator: smaller denominators were tested for every sealed row. The cortical HCP pair reproduces at N 528. For the other three sealed rows no denominator reproduces both printed shares under half-up rounding. The value that would reproduce the UMich cortical-thickness male share is 49.4 (44 of 89), and the value for the functional-network HCP male share is 45.7 (228 of 499).

Sensitivity to the rounding rule: under truncation, the HCP functional pair reproduces exactly (271 and 228 of 499 print as 54.3 and 45.6), while both UMich pairs fail under truncation as well. The paper does not state its rounding rule, so the HCP functional result depends on that choice. The check is kept as a finding under the half-up rule that the check uses, and it is provisional on this point.

## Falsification Checks & Alternative Explanations

Alternative 1, a smaller sex denominator because of missing sex data: tested across denominators 249 to N. The UMich and HCP functional rows reproduce under no denominator, so missing sex data cannot explain them. The HCP cortical-thickness row reproduces at 528, so one participant without a recorded sex would explain it. The paper does not state such a denominator, so the two shares stay sealed at the printed N 529, with this explanation left open.

Alternative 2, a different rounding rule: discussed above. Truncation reproduces the HCP functional row and does not reproduce either UMich row. The paper does not state a rounding rule. This alternative is not among the non-findings this audit accepts, so the HCP functional check stays sealed and is provisional.

Alternative 3, weighting: no weighting is described in the cached text for the Table 1 descriptives, so the unweighted assumption is stated and not verified against the supplement.

Alternative 4, site-level composition: the site-level sample sizes and sex distributions are in Supplementary file 1, which was not retrieved. A per-site split could show a different pooled denominator. This is a limit on the audit, and the sealed rows are provisional until the supplement is checked.

Alternative 5, labelling: the classification paragraph calls the AUC an accuracy. This is a wording mismatch. It does not change any printed number, and it is not sealed.

## Limitations & Scope of Verdict

The verdict covers five descriptive percentages in Table 1 of the cached full text. It does not assess the normative models, the benchmark design, or the Table 2 conclusions. The cached text does not show the Table 1 sex shares entering the Table 2 statistics, which is why the finding is recorded as not affecting the headline.

Not retrieved: Supplementary file 1 and Supplementary file 2, and the figure images. The Mann-Whitney and permutation p-values are not recomputed for the reasons given above. The verdict is provisional until an independent reviewer checks the sealed rows against the supplement.
