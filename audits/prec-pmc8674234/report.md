# Audit Report: Live tumor imaging shows macrophage induction and TMEM-mediated enrichment of cancer stem cells during metastatic dissemination.

- Work ID: `prec-pmc8674234`
- Track: `preclinical-bio`
- DOI: `10.1038/s41467-021-27308-2`
- PMCID: `PMC8674234`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc8674234` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8674234&retmode=xml` (SHA-256: `4fd032da9752d1fa98984c3aaae5dfcdd2dee0664c4087885c32cb986ac64121`)

The target study uses a SORE6>GFP lentiviral reporter, which marks tumor cells with Sox2 and Oct4 transcription-factor activity, to follow cancer stem cells (CSCs) in MDA-MB-231 xenografts, the MMTV-PyMT model, and human breast cancer excisions. The article reports intravital imaging of CSC fractions, macrophage contact-dependent induction of the reporter in co-culture, Notch and Jagged1 dependence, enrichment of CSCs at TMEM doorways, and CSC shares in circulating tumor cells and lung micro-metastases. The Figure 8 analysis of 13 to 49 human excisions is also reported. The only source used here is the PMC JATS full text. The supplementary figures S1 to S8 and the supplementary movies were not available, and no figure image was read. Values taken from legends are identified as such in the checks below.

## Audited Claims & Verbatim Quotes

The audit tested three printed quantities.

- Figure 8f: "Pearson’s correlation r = 0.86, p = 0.0002" for Sox9 mean intensity against TMEM score across n = 13 human tissues.
- Figure 3c: "n = 42 CSCs from 17 fields of 340 × 340 µm 2 in 4 mice, n = 602 non-CSCs from 11 fields", with the text "60-70% of the CSCs are in direct physical contact with a macrophage" and "only about 30% non-CSCs were found to be in contact with a macrophage", tested with a "two-sided Fisher’s exact test, **** p < 0.0001".
- Figure 7g legend: "n = 18 stem cells, six non-stem cells in five mice", used for the Results statement that more than 70% of arriving tumor cells are CSCs.

Each locator was produced with the quote tool and is stored in the proof file.

## Deterministic Forensic Verification

Three checks were run with the repository verifiers, and all returned REPRODUCED_CLEAN. Printed values are the r, n, and p-value in Figure 8f, the group sizes in the Figure 3c legend, and the 18 and six counts in the Figure 7g legend. Derived values are the t statistic, the two-sided p-value for the correlation, the contact counts 27 and 181 used for the Fisher test, and the 24 total in the Figure 7g share.

The Pearson check gave t = 5.59 on 11 degrees of freedom and a two-sided p-value of 0.000163, against printed 0.0002. The difference of 0.000037 is inside the half-unit tolerance at four decimals.

The Fisher check used derived counts because the printed text gives only percentage ranges. The central choice of 27 of 42 CSCs (64.3%) and 181 of 602 non-CSCs (30.1%) gives a two-sided Fisher p of 0.0000117. The chi-square variants give 0.0000045 uncorrected and 0.0000101 with Yates correction. The reported p-value is reproduced by this central choice.

The Figure 7g check gave 18/24 = 75.00% from the printed legend counts of 18 stem cells and six non-stem cells; the total of 24 is derived. The text describes this share as over 70% in the Results and as more than 75% in the Discussion. The exact share is 75.00%, which satisfies the first statement and equals, rather than exceeds, the second. This wording difference is noted and not counted.

The audit also recomputed several arithmetic statements in the text. Six protrusions per hour gives one protrusion every 10 minutes, matching the printed period of about 10 minutes. A speed of about 1 µm/min against about 0.2 µm/min gives a five-fold difference, matching the printed "approximately five times". The Discussion product of 7-fold, 2.4-fold, and 3.5-fold enrichments gives 58.8, which the paper states as about 60-fold; the 3.5-fold factor is taken from cited prior work and was not verified.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The Figure 3c counts are not printed, so the sensitivity analysis varies them over the range the text allows. The text gives 60 to 70% for CSCs, which corresponds to 25 to 29 of 42 cells, and about 30% for non-CSCs, which corresponds to 176 to 185 of 602 cells. Across the 50 combinations, the two-sided Fisher p-value is below 0.0001 for 40 combinations. The 10 exceptions all have 25 contacting CSCs, which is 59.5% and rounds to the printed 60%. Their p-values range from 0.000101 to 0.000253. The reported inequality therefore holds across the printed range except at the edge where 59.5% rounds to 60%.

For the Figure 8f correlation, a printed r of 0.86 with rounding to two decimals spans 0.855 to 0.865. Over that interval the two-sided p-value spans 0.000135 to 0.000196, which overlaps the printed-precision interval for 0.0002.

For the 18 of 24 share, no rounding interval is needed because the counts are integers printed in the legend. The exact share is 75.00%.

For the Figure 3c result, the counterfactual boundary is the CSC contact count. Across the grid, 26 to 29 contacting CSCs of 42 give a p-value below 0.0001 for every non-CSC count tested, and 25 contacting CSCs give a p-value above 0.0001 for every non-CSC count tested.

## Falsification Checks & Alternative Explanations

The Fisher test in the Figure 3c legend treats each cell as an independent observation. The CSC group comes from four mice and the non-CSC group from three mice, and cells within a field or mouse are not independent. A mixed-effects or per-mouse analysis would give a larger p-value. The audit reproduces the test that the legend states and does not treat this design issue as a numerical defect, but the printed significance level depends on it.

The Figure 8f correlation uses 13 human tissues. Correlation with n = 13 has wide uncertainty, and the printed p-value is a single-test value without a stated confidence interval. The check confirms only that the printed p-value matches r and n.

Several printed inconsistencies were noted and not counted. The Results state that small lung micro-metastases are about 84% stem cells, while the Discussion gives about 80%. The Figure 7 text cites "Fig. 5d" for the 7-fold CSC enrichment at TMEM doorways, which is Figure 6d in the Results, and cites "Fig. 6c" for the MenaINV enrichment, which corresponds to Figure 7c. The Figure 2m legend gives "***p < 0.0001", which would be **** under the legend's own convention. The Figure 4e legend gives "***p-values = 0.0013", which would be ** under the same convention. The Figure 7j legend gives a two-sided Mann-Whitney p of 0.002 for n = 5 and n = 6 mice. The smallest two-sided exact p-value available for those sample sizes is 2/C(11,5) = 0.0043, so the printed value implies an approximation or a different test variant, which the Methods do not state. These are recorded as inconsistencies, not as defects, because each has a plausible benign explanation such as typographical error or an unstated approximation.

## Limitations & Scope of Verdict

The verdict covers the three checks in the proof file and the printed text and legends. Most of the paper's claims rest on imaging quantities, flow cytometry, and per-cell or per-field measurements that are reported only as figure legends. Those values were not verified against source data, and no figure image was read. The supplementary figures and movies were unavailable.

A REPRODUCED_CLEAN verdict here means that the three recomputable statistics are consistent with their printed values within rounding. It does not assess the validity of the reporter as a CSC marker, the choice of Notch inhibitors, the clodronate depletion design, the statistical independence assumptions discussed above, or the clinical interpretation of TMEM density.
