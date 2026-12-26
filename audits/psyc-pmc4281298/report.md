# Audit Report: Developmental regulation of human cortex transcription and its clinical relevance at single base resolution

- Work ID: `psyc-pmc4281298`
- Track: `psych-behavior`
- DOI: `10.1038/nn.3898`
- PMCID: `PMC4281298`
- Journal: Nature Neuroscience

## Target Work & Canonical Source Anchors

- `pmc_pmc4281298` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4281298&retmode=xml` (SHA-256: `78998333a364a1529ad7149a79dff3eaa09c5495bf0afb06c528087c706c6cc3`)

The paper reports RNA sequencing of dorsolateral prefrontal cortex from 36 discovery samples and an independent replication set of 36 samples, across six life stages. It identifies differentially expressed regions (DERs) whose expression changes with age, then annotates them against Ensembl and RefSeq features and compares them with brain-region, histone, GWAS and cell-type data. The source used here is the JATS full text. The figures and the supplementary tables (S1 to S11 and Figures S1 to S11) were not retrieved, so no value that appears only in a supplement or an image was tested.

## Audited Claims & Verbatim Quotes

The audit tested counts and percentages that appear in the Results text and in Table 1, and the total used for the analysed DER set. The total is printed in two forms: 50,650 in the Results text (for example "We identified 50,650 DERs"), 50,560 in Table 1 ("All (N=50,560)") and in the Methods ("the significant replicated brain DERs (N=50,560)"). Both are described as the DERs that replicated out of 63,135 discovery DERs. The Bonferroni threshold is printed as "0.05/50,560, or p < 9.89×10−7", which reproduces only with 50,560 (computed: 0.05/50,560 = 9.89 × 10^-7; 0.05/50,650 = 9.87 × 10^-7).

Four printed quantities did not reproduce at their printed precision:

1. Exonic and non-exonic DER counts. The Results give 29,813 exonic DERs, and the Methods give 20,837 DERs that do not overlap an exon, within a set printed as N=50,560. The two counts sum to 50,650 (derived), which is 90 more than the printed total. The two totals differ by a transposition of the third and fourth digits.
2. Intergenic DER count. The annotation paragraph gives 4,214 intergenic DERs (8.3%). The H3K36me3 paragraph gives 960/4,221 intergenic DERs, and Table 1 gives 4,221 under the label "Intragenic". The Methods subset (20,837) and the intronic count (16,616) both imply 4,221 (derived), not 4,214.
3. Share of genes with both intronic and exonic DERs. The Results state "of the 3,056 Ensembl genes containing intron-annotated DERs, 1,765 (57.7%)". The exact share is 57.755% (derived), which rounds to 57.8. The printed 57.7 corresponds to a count of 1,764 (derived).
4. Mouse-mapped DERs. The Results state "25,372 had an average coverage > 5 reads in at least one sample (22,195, 423, and 2,764 in human-annotated exonic, intergenic, and intronic sequence, respectively)". The three parts sum to 25,382 (derived), 10 more than the printed total.

Other quoted statements matched the tables: the Table 1 header counts (4,221 + 16,616 + 29,813 are printed, and 50,650 is their sum), the 80.1% replication share (50,560 / 63,135 = 80.08%, derived), and the percentages 58.9%, 41.1% and 81.7%, which reproduce at 50,650 and not at 50,560 (derived).

## Deterministic Forensic Verification

Seven checks were run. Four are sealed as findings and three as reproduced checks.

- `chk-01` (`claim_consistency`, flow): parts 29,813 and 20,837 against reported total 50,560. The parts sum to 50,650 (derived), a gap of 90. Verdict: CLAIM_CONSISTENCY_MISMATCH.
- `chk-02` (`claim_consistency`, matched): 4,214 against 4,221 for the intergenic DER count, gap 7. Verdict: CLAIM_CONSISTENCY_MISMATCH.
- `chk-03` (`contingency`): 1,765 of 3,056 at one decimal, printed 57.7. Exact value 57.755% (derived). Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY, with a rounding-scale gap of 0.055 percentage points.
- `chk-07` (`claim_consistency`, flow): parts 22,195, 423 and 2,764 against reported total 25,372. The parts sum to 25,382 (derived), a gap of 10. Verdict: CLAIM_CONSISTENCY_MISMATCH.
- `chk-04` (`contingency`): 49,698 (98.1%), 605 (1.2%) and 346 (0.7%) at denominator 50,650. All three reproduce (98.12%, 1.19%, 0.68%, derived). Verdict: REPRODUCED_CLEAN. The three counts sum to 50,649 (derived); no partition is stated, so no total was tested.
- `chk-05` (`contingency`): fetal 41,405 (81.7%), adolescent 3,104 (6.1%), adult 2,621 (5.2%) at denominator 50,650. All reproduce (81.75%, 6.13%, 5.17%, derived). Verdict: REPRODUCED_CLEAN.
- `chk-06` (`contingency`): 1,454 of 5,985 RefSeq genes (24.3%). Reproduces (24.29%, derived). Verdict: REPRODUCED_CLEAN.

Rows run: seven checks in the bundle, covering four failing relations and three passing percentage groups. Rows sealed as failing: four. Rows sealed as passing: three. Other rows were checked by hand and are listed under Limitations, not sealed.

Values that were printed in the paper are: 50,650; 50,560; 29,813; 20,837; 4,214; 4,221; 16,616; 1,765; 3,056; 49,698; 605; 346; 41,405; 3,104; 2,621; 1,454; 5,985; 22,195; 423; 2,764; 25,372. Values derived here are: the sums 50,650, 50,649 and 25,382; the gaps 90, 7 and 10; the exact shares 57.755%, 98.12%, 1.19%, 0.68%, 81.75%, 6.13%, 5.17% and 24.29%; the implied counts 1,764 and 4,221; and the Bonferroni thresholds. No value was read off a figure image.

Checks that could not be sealed, with the reason:

- Table 1 correlation coefficients (0.627 to 0.871). No test statistic, p-value or standard error is printed, so no kernel mode applies.
- Table 2 enrichment p-values. No underlying counts are printed, so the enrichment test cannot be recomputed.
- Table 3 percentages of expressed regions (exonic, intronic, intergenic, exons and introns). The denominators for these percentages are not printed. The genome-coverage percentages (4.1% for 121.8 MB in the fetal column) back-solve to a denominator of about 2.97 to 3.0 Gb (derived), which is consistent with the human genome and was not treated as a finding.
- Text "4.0%" for 121.8 Mb of fetal coverage against 4.1% in Table 3. Gap 0.1 percentage points, equal to the sum of the two half-units, so it is inside tolerance. Not sealed.
- The PC assignment counts sum to 50,649 against 50,650. One DER is not accounted for in the printed categories, and no partition is stated. Not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counts that fail depend on which total the paper uses. Three of the printed percentages (58.9%, 41.1%, 81.7%) and the Results-text total of 50,650 are consistent with each other. The Methods total (50,560), Table 1 and the Bonferroni threshold are consistent with each other. The two totals differ by 90 DERs, which is 0.18% of 50,560 (derived). Under the 50,650 total, the flow check in `chk-01` closes exactly. Under the 50,560 total, the percentages 58.9%, 41.1% and 81.7% would print as 59.0%, 41.2% and 81.9% (derived). The paper therefore uses both totals in different places, and neither total alone accounts for every printed figure.

For `chk-02`, the printed 4,214 and 4,221 cannot both be the intergenic count under the partition arithmetic. The partition gives 4,221 from the printed totals (50,650 minus 29,813 minus 16,616), so the intergenic count of 4,214 is the value that does not reconcile. Using 4,221 as the value, the printed 8.3% share still rounds correctly (4,221 / 50,650 = 8.33%, derived), so the share cannot tell the two counts apart.

For `chk-03`, the printed 57.7% corresponds to a count of 1,764 out of 3,056 (57.72%, derived). The printed count 1,765 gives 57.755% (derived). The difference is one gene.

For `chk-07`, one changed digit in the total (25,382) or in one of the parts would close the gap of 10. The paper does not say which count is off.

## Falsification Checks & Alternative Explanations

The benign alternatives below were considered and not cleared, because the paper does not state them.

- For `chk-01`, the 50,650 total reconciles the partition exactly. The paper prints 50,560 for the same analysed set in Table 1, in the Methods and in the Bonferroni threshold, and prints 50,650 for the same set in the Results text. Nothing in the paper states that the two totals refer to different sets, so this alternative is not cleared.
- For `chk-02`, both sentences use the label "intergenic" for DERs with no Ensembl gene overlap. The paper does not define a second rule that would give 4,214. The Table 1 label "Intragenic" for the 4,221 count is a different label; it was not used as the second location, to avoid pairing non-identical labels.
- For `chk-03`, the paper prints the denominator 3,056 explicitly. Under a denominator of 3,057 the printed 57.7% would reproduce (derived), but the paper does not print that value, so this alternative is not cleared.
- For `chk-07`, overlap between the three annotation categories could make the parts exceed the total. Table 1 uses the same three categories for the full set without overlap, and no overlap is stated for the mouse counts, so this alternative is not cleared.
- The three passing rows (`chk-04` to `chk-06`) were checked under the same denominators printed in the text. None of them depends on an unstated denominator.

Other printed shares were recomputed by hand and reproduce: 37,428 of 50,650 (73.9%), 21,033 of 50,650 (41.5%), 14,582/29,813 (48.9%), 8,204/16,616 (49.4%), 4,955/5,985 (82.8%) and 42 of 108 (38.9%). Two text statements were compared with the tables and found consistent: the 80.1% replication share (50,560 / 63,135 = 80.08%, derived) and the Bonferroni threshold (9.89 × 10^-7 at 50,560, derived). The 80.1% share uses 50,560 as the replicated count, which supports 50,560 as the analysed total. The 50,650 figure in the Results and the percentages that reproduce at 50,650 are the source of the discrepancy. The paper does not reconcile the two.

## Limitations & Scope of Verdict

This verdict covers the seven checks listed above, the counts and percentages printed in the Results text and Table 1, and the Methods totals. It does not cover the Table 2 enrichment p-values, which cannot be recomputed from the printed values, the Table 1 correlation coefficients, which have no printed test statistic, or the Table 3 percentages, which have no printed denominators.

The supplementary tables and figures cited in the text were not retrieved, so statements that rely on them (for example the overlap analysis in Figure S3) were not tested. The four findings are provisional. They concern printed counts and shares that differ by 90 DERs, 7 DERs, 10 DERs and one gene. None of the four was checked against the underlying data, and none of them bears on the enrichment or correlation results reported in the paper. Each finding is recorded as not affecting the headline, because none of the four bears on the enrichment or correlation results that the paper's conclusions rest on.
