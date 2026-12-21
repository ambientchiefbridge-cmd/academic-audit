# Audit Report: prec-pmc12749186

## Target Work & Canonical Source Anchors

Target article: "Disruption of Krox20-Notch1 signaling blocks meibomian gland development and homeostasis leading to dry eye disease," published in Nature Communications on November 23, 2025 (received February 26, 2025; accepted November 13, 2025; editorial turnaround 260 days).

Identifiers and canonical open-access anchors:
- Work ID: prec-pmc12749186 (track: preclinical-bio, stratum: stratified_random)
- DOI: 10.1038/s41467-025-66740-6
- PMCID: PMC12749186 (PMID: 41276517; OpenAlex: https://openalex.org/W4416551976)
- Authors (with verified ORCIDs): Yumeng Zhang (0000-0001-5220-0491), Edem Tchegnon (0000-0003-2874-6472), Elnaz Ghotbi (0000-0002-6568-9553), Zhiguo Chen (0000-0001-6451-2265), Stefanie L. Moye (0000-0002-9699-5406), Yi He (0000-0002-0072-8566), Renée M. McKay (0000-0001-5976-1996), and Lu Q. Le (0000-0003-2817-5382)
- Institutions: University of Virginia (ROR 0153tk833) and University of Texas Southwestern Medical Center (ROR 05byvp690)
- Handling editors in JATS XML: none listed (editors array left empty after verifying no contrib-type editor records exist)
- JATS XML SHA-256: 2f8982a4a8b0e32557b52d274be57b2b272bf795129b53ff8332b1e7b81afe4f
- Supplementary Information PDF (41467_2025_66740_MOESM1_ESM.pdf) SHA-256: 7d0a3002babad46611cfc3cd560b30885c05b761da47d2b6a2d4c177f23b5845
- Source Data archive (41467_2025_66740_MOESM4_ESM.zip) SHA-256: d79a081920e8b38c41a5f5e5929cf54ed1c60b0f79bec08c4dab6fb2dcc385ca (contains SourceData.xlsx, SHA-256 25b229d0cfec32749ae6d7fa6dbabb4b68f4660e67676aacefa331d7e1b51fb1)
- Verbatim CSV extract committed for sandboxed re-execution: data/supp_fig4_rtqpcr.csv (SHA-256 0c92c687d10ac9bd80599f0616aad7ca037c8afc18a02c3f004c70f2b0a3ac7d)

Cross-audit context from priority_profile.json: prior confirmed findings linked by the same funder (NCI NIH HHS) include appl-pmc5358512 (NUCLEOTIDE_REAGENT_MISMATCH), appl-pmc7850547, appl-pmc9140236, clin-pmc13157340, clin-pmc6656521, and nutr-pmc13653217 (CONTINGENCY_MARGIN_IMPOSSIBILITY), plus prec-pmc10954546 and psyc-pmc8939766 (UNDECLARED_SUBSET_DEPENDENCE). Prior confirmed findings in the same journal (Nature Communications) include appl-pmc7360574 (ARITHMETIC_IMPOSSIBILITY) and clin-pmc10984970 (CONTINGENCY_MARGIN_IMPOSSIBILITY). None of those prior audits share authors with prec-pmc12749186, and the discrepancy documented here represents a separate statistical class: degrees-of-freedom inflation caused by applying an unpaired two-sample equal-variance t-test to a control group normalized to constant 1.0.

## Audited Claims & Verbatim Quotes

In the Methods section of PMC12749186 (JATS XML), the paper states:
"Statistical analyses were performed using unpaired 2-tailed t test or one-way ANOVA with Tukey's multiple comparisons test by GraphPad Prism 10."

For RT-qPCR quantification in the Methods section:
"The relative amounts of the amplified nucleotide fragments were calculated by the 2^(-ΔCt) method."

In Supplementary Figure 4 (MOESM1_ESM.pdf, page 7 labels and page 8 legend), the legend states:
"c, f-h, j, data are presented as mean ± SEM and statistics were performed using one-way ANOVA with Tukey's multiple comparisons test (c, j) or unpaired two-tailed t test (f-h)."

Page 7 of MOESM1_ESM.pdf prints exact two-tailed p-values directly beneath each gene header in Supplementary Figure 4f-h (x-coordinate alignment within 3.7 pt of each gene title):
- PRDM1 (4f, x=38.0 pt): "p=0.0036" (x=37.4 pt)
- S100B (4g, x=226.8 pt): "p=0.0016" (x=224.7 pt)
- ADAM17 (4h, x=310.4 pt): "p=0.0260" (x=312.1 pt)
- PSENEN (4h, x=364.9 pt): "p=0.0213" (x=366.5 pt)
- HES1 (4h, x=425.2 pt): "p<0.0001" (x=421.5 pt)
- HEY1 (4h, x=483.8 pt): "p=0.0163" (x=480.1 pt)
- NRARP (4h, x=535.6 pt): "p=0.0021" (x=535.2 pt)

For the non-normalized positive control in Supplementary Figure 1h (MOESM1_ESM.pdf, page 1), the printed label reads "p=0.0189".

For competing interests in PMC12749186 (JATS XML):
"The authors declare no competing interests."
A cross-check of six contemporaneous 2024-2025 Europe PMC/NCBI PMC papers co-authored by senior author Lu Q. Le (PMC12406716, PMC12180511, PMC12172277, PMC11601947, PMC12308011, PMC11093615) found no competing-interest disclosure for Lu Q. Le in any of them.

## Deterministic Forensic Verification

Kernel verification executes repro.py inside a network-disabled sandbox against data/supp_fig4_rtqpcr.csv (verbatim extract from SourceData.xlsx), establishing three confirmed specification-divergence findings in Supplementary Figure 4h and one clean positive control. Because the Supplementary Information PDF prints only p-values without t or df tokens, the audit encodes these checks through reexecution_sandbox (kernel code UNDECLARED_SUBSET_DEPENDENCE), representing degrees-of-freedom inflation from treating constant [1, 1, 1] control replicates as three independent zero-variance observations.

1. Non-degenerate one-sample test (declared_methods_run, df = 2) versus degenerate unpaired two-sample test (mechanism_counterfactual_run, df = 4): when each control replicate is normalized to exactly 1.0, its sample variance is zero by construction and only the three treatment ratios carry stochastic degrees of freedom (df = 3 - 1 = 2). The unpaired two-sample pooled variance equals s2^2 / 2, leaving the t-statistic numerically identical to the one-sample t-test against 1.0 while doubling degrees of freedom from 2 to 4 and thinning the tail probability. Running repro.py reproduces every printed p-value in Supplementary Figure 4f-h to four decimal places under df = 4 (PRDM1 = 0.003569, S100B = 0.001561, NRARP = 0.002092, HES1 = 0.000085, plus the three crossing genes below). Three printed p-values in Supplementary Figure 4h cross alpha = 0.05 under the non-degenerate df = 2 test:
- ADAM17 (check supp4h_adam17_reexec, UNDECLARED_SUBSET_DEPENDENCE): pLenti-Krox20 values [1.952465, 1.312739, 1.966052] (mean 1.743752, SD 0.373330), t = 3.450610. Published df = 4 p = 0.0260 (reproduced 0.026040) vs df = 2 p = 0.074698 (delta +0.0487).
- PSENEN (check supp4h_psenen_reexec, UNDECLARED_SUBSET_DEPENDENCE): pLenti-Krox20 values [4.451871, 3.390857, 2.230550] (mean 3.357759, SD 1.111030), t = 3.675650. Published df = 4 p = 0.0213 (reproduced 0.021285) vs df = 2 p = 0.066697 (delta +0.0454).
- HEY1 (check supp4h_hey1_reexec, UNDECLARED_SUBSET_DEPENDENCE): pLenti-Krox20 values [2.052323, 1.563969, 1.490973] (mean 1.702422, SD 0.305214), t = 3.986160. Published df = 4 p = 0.0163 (reproduced 0.016317) vs df = 2 p = 0.057555 (delta +0.0413).

2. Positive control (check supp1h_tear_volume_reexec, REPRODUCED_CLEAN): Supplementary Figure 1h reports raw, non-normalized tear volume measurements (Non-induced: 3.0, 3.5, 3.6 mm; Induced: 2.6, 2.5, 2.0 mm). Here both arms retain non-zero sample variance, so the unpaired two-tailed df = 4 Student t-test yields t = 3.810004 and p = 0.018940, matching the printed p = 0.0189 cleanly.

![Mechanism comparing df=4 unpaired t-test versus df=2 one-sample and log2 one-sample tests](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The diagram diagrams/mechanism.svg compares three two-tailed p-value calculations for the same underlying SourceData.xlsx observations: the published df = 4 unpaired equal-variance t-test, the linear one-sample t-test against 1.0 (df = 2), and a log2-transformed fold-change one-sample t-test against 0 (df = 2, mathematically equivalent to a paired t-test on ΔCt values).

Sensitivity results across all nine targets in Supplementary Figure 4f-h (SourceData.xlsx):
- ADAM17 (4h): df = 4 p = 0.026040, linear df = 2 p = 0.074698, log2 df = 2 p = 0.056204. Exceeds alpha = 0.05 under both non-degenerate tests.
- PSENEN (4h): df = 4 p = 0.021285, linear df = 2 p = 0.066697, log2 df = 2 p = 0.028162. Flips on the linear scale; remains below 0.05 after log2 transformation.
- HEY1 (4h): df = 4 p = 0.016317, linear df = 2 p = 0.057555, log2 df = 2 p = 0.034488. Flips on the linear scale; remains below 0.05 after log2 transformation.
- POU5F1 (4f, no text p-value extracted from page 7): df = 4 p = 0.013863, linear df = 2 p = 0.052632, log2 df = 2 p = 0.011313.
- PRDM1 (4f, printed 0.0036): df = 4 p = 0.003569, linear df = 2 p = 0.025521, log2 df = 2 p = 0.008158.
- NES (4g, no text p-value extracted): df = 4 p = 0.007062, linear df = 2 p = 0.036583, log2 df = 2 p = 0.001019.
- S100B (4g, printed 0.0016): df = 4 p = 0.001561, linear df = 2 p = 0.016620, log2 df = 2 p = 0.002292.
- HES1 (4h, printed <0.0001): df = 4 p = 0.000085, linear df = 2 p = 0.003784, log2 df = 2 p = 0.001380.
- NRARP (4h, printed 0.0021): df = 4 p = 0.002092, linear df = 2 p = 0.019331, log2 df = 2 p = 0.001449.

The same zero-variance control normalization ([1, 1, 1]) also appears in Figure 1i, Figure 2h, Supplementary Figure 6b, 6d, and 6f (where all six comparisons remain below 0.011 even at df = 2), and in the Mock column of Supplementary Figure 4j (one-way ANOVA with Tukey HSD). No cross-sheet numeric anomalies or negative/out-of-range percentage values were detected in SourceData.xlsx. Note also that the sheet label for Supplementary Figure 7e Lower eyelids prints "Average length of MGs (mm)" rather than area, a minor spreadsheet header typo outside the statistical checks in proof.json.

## Falsification Checks & Alternative Explanations

1. One-tailed test hypothesis: ruled out because Supplementary Figure 4 legend (page 8) specifies "unpaired two-tailed t test (f-h)" and Methods specifies "unpaired 2-tailed t test". Moreover, one-tailed df = 2 p-values would differ from the printed 0.0260, 0.0213, and 0.0163, whereas two-tailed df = 4 reproduces all seven printed values to four decimal places.
2. Welch unequal-variance adjustment: not applicable because SciPy/Prism Welch-Satterthwaite degrees of freedom when one group has zero variance collapses directly to df = n2 - 1 = 2, reproducing the higher non-significant p-values (0.0747, 0.0667, 0.0576).
3. Covariate or batch adjustment: ruled out by exact reproduction in repro.py directly from the unadjusted three-per-group SourceData.xlsx numbers.
4. Data exclusion or rounding error: all three replicates per condition were included without exclusion. Rounding cannot account for deltas of +0.0413 to +0.0487.
5. Upstream provenance: SourceData.xlsx is the publisher-hosted primary source archive for this exact DOI.

## Limitations & Scope of Verdict

This audit establishes FINDING_CONFIRMED with headline_finding_impact set to does_not_affect_headline. All three confirmed findings reside in secondary RT-qPCR validation panels (Supplementary Figure 4h), and for PSENEN and HEY1 a log2-transformed one-sample test on fold changes remains below 0.05. Only ADAM17 exceeds 0.05 under both linear (p = 0.0747) and log2 (p = 0.0562) one-sample tests. Raw ΔCt values prior to 2^(-ΔCt) normalization were not deposited in SourceData.xlsx, so paired testing on unnormalized ΔCt could not be executed. The main conclusions of the paper regarding Krox20-Notch1 regulation of meibomian gland development rest on separate in vivo knockout/overexpression experiments, histology, RNA-seq (GSE288952), ChIP-seq (GSE289069), and HES1/NRARP effects that remain significant at df = 2. Those raw sequencing matrices and microscopy images were not re-analyzed here.

## License & AI-Assistance Disclosure

Audit text, structured proof records (proof.json, source_snapshot.json, manifest.json), and diagrams/mechanism.svg are released under CC0-1.0. Reproduction code (repro.py) is released under Apache-2.0. The extracted numeric subset data/supp_fig4_rtqpcr.csv originates from the open-access publisher Source Data archive (41467_2025_66740_MOESM4_ESM.zip). This audit was prepared with AI assistance using model identifier antigravity-hourly; every cited hash, verbatim quote, and statistical test was verified deterministically against canonical public files by the audit verification kernel.
