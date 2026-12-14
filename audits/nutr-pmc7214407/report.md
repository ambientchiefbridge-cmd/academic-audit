# Audit Report: Protein-altering germline mutations implicate novel genes related to lung cancer development.

- Work ID: `nutr-pmc7214407`
- Track: `nutrition-epi`
- DOI: `10.1038/s41467-020-15905-6`
- PMCID: `PMC7214407`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC7214407 (`pmc_pmc7214407`, SHA-256 `f85f72c73ccd209022779448cabe833719a319e93c5dda3c740e81a31cccbe61`). The paper is a two-phase case-control genetic association study of rare protein-altering variants in lung cancer. The text reports a discovery dataset of 28,878 European-descent participants (15,851 cases and 13,027 controls) and a replication dataset of 10,268 participants (4,916 cases and 5,352 controls). The printed counts are taken from the Results and Methods text. Table 2 of the XML lists per-genotype control and case counts for the discovery and replication phases. Those counts are the only inputs used for recomputation. Supplementary tables were not available in the cached source, and figures were not read.

Labels in this report follow the source. A value is called printed when it appears in the XML text or tables. A value is called derived when it was computed by the audit from printed inputs. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The Table 2 footnote states the test used for the starred cells: "*Values were generated from two-sided Fisher's Exact Test." The Methods state the meta-analysis model: "A fixed effect model was used to combine the studies in meta-analysis." The Results state that the discovery adjusted odds ratio for carriers of ATM-L2307F was 4.19 with P = 3.56 x 10^-7 (printed), and that the 5 homozygotes all had lung adenocarcinoma (P = 0.004, printed). These claims were tested as follows. Table 2 marks five cells as Fisher exact values. Three were counted as checks. The female lung-adenocarcinoma TT cell (0 controls and 1 case against 5,096 controls and 2,923 cases) recomputes to 0.3646 against a printed 0.36, which reproduces but carries little information and was not counted. The female all-lung-cancer TT cell does not reproduce and is described below. The fixed-effect pooled estimate was recomputed from the printed discovery and replication estimates. The printed crude odds ratios in Table 1 were compared with crude 2x2 ratios computed from the Table 2 counts.

## Deterministic Forensic Verification

Three contingency checks were run with the kernel, using the Fisher footnote as the source locator. Each check used a 2x2 table of control and case counts, with the reference genotype in the first row. Each computed two-sided Fisher p-value was compared with the printed value at the printed precision.

1. KIAA0930 AA versus GG, discovery (0 controls and 29 cases versus 12,642 controls and 14,814 cases). Recomputed p = 2.289 x 10^-8. Printed p = 2.29E-08. Reproduced.
2. ATM TT versus CC, discovery, all lung cancer (0 controls and 5 cases versus 13,005 controls and 15,767 cases). Recomputed p = 0.0683. Printed p = 0.068. Reproduced. The TT versus non-TT comparison gives 0.0685, which also rounds to 0.068.
3. ATM TT versus CC, discovery, lung adenocarcinoma (0 controls and 5 cases versus 13,005 controls and 6,267 cases). Recomputed p = 0.00364. Printed p = 0.004. Reproduced at three decimals.

The fixed-effect meta-analysis was also recomputed as a derived consistency check, not as a counted check. For ATM TC+TT in all lung cancer, the printed discovery estimate 4.19 (2.4 to 7.3) and replication estimate 1.31 (0.65 to 2.65) were combined on the log scale with weights from the CI-implied standard errors. The derived pooled odds ratio is 2.68 (1.73 to 4.14), p = 9.6 x 10^-6. Propagating the half-unit rounding of each printed input gives a feasible pooled odds ratio of 2.625 to 2.730, lower limit 1.688 to 1.775, upper limit 4.082 to 4.199, and p from 4.8 x 10^-6 to 1.8 x 10^-5. The printed 2.7 (1.75 to 4.16), p = 7.82 x 10^-6, lies inside these bounds. The TC-only pooled estimate (derived 2.53, printed 2.52) also lies inside its bounds.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The crude odds ratios in Table 1 for discovery do not match crude 2x2 ratios computed from the Table 2 counts. The crude ratio for rs56009889 carriers of TC+TT (82 cases, 18 controls) against CC (15,767 cases, 13,005 controls) is derived as 3.76 (95% Wald CI 2.25 to 6.26). Table 1 prints 3.98 (2.40 to 6.61). The printed value is reproduced if the carrier control count is 17 rather than 18, which gives 3.979. Holding the carrier control count at 18, no integer case count reproduces 3.98 at printed precision; the required value is about 86.8 cases against 82 printed. For rs150665432 carriers of AG+AA (384 cases, 126 controls) against GG, the derived crude ratio is 2.60 (2.12 to 3.18), while Table 1 prints 2.78 (2.27 to 3.39). Holding the cases fixed, a control count of 118 rather than 126 gives a ratio inside the printed rounding range. These are arithmetic statements about which single cell would need to differ. They do not identify a cause. Table 1 states its crude estimates come from logistic regression, while the Methods name a Cochran-Mantel-Haenszel test in PLINK. The method difference may account for the gap, and the paper does not report the stratified inputs needed to test that.

The replication crude ratios agree closely with the counts. The derived crude ratio for TC+TT is 1.38 against 1.39 printed, and for the female subgroup it is 3.37 against 3.36 printed.

## Falsification Checks & Alternative Explanations

Each starred Fisher value is reproduced under the reference group named in the footnote, so no alternative reference was needed to match the printed p-values. Two alternative explanations were considered for the Table 1 crude mismatch. The first is a different sample, for example one that excludes or adds individuals not shown in Table 2. The count totals (below) show that Table 2 sums already differ from the text, so a different sample is plausible but not established. The second is a different estimator, such as the stratified CMH test named in the Methods. Neither was tested because the stratified tables are not in the source.

A female-subgroup Fisher p-value was also checked and did not reproduce. For ATM TT versus CC in discovery females (0 controls and 1 case versus 5,096 controls and 5,777 cases) the recomputed two-sided p is 1.00, while Table 2 prints 0.49. Both values are above 0.05, so the significance decision is unchanged, and the mismatch was not counted.

## Limitations & Scope of Verdict

The verdict covers three recomputed exact tests from the printed Table 2 counts and a derived meta-analysis consistency check. It does not cover the adjusted odds ratios, which depend on individual-level covariates (age, sex, smoking status, and principal components) that are not published. The adjusted ORs and their P values in Table 2 were therefore taken as printed and were not recomputed. The supplementary tables cited in the text were not in the cached source, so the genotype concordance rates, allele frequencies, histology stratifications, and the ancestry analysis could not be checked. The MSK-IMPACT loss-of-heterozygosity analysis and the expression analyses were not recomputed.

Discrepancies seen but not counted, under the bundle rules:

- Table 1 crude ratios in discovery do not reproduce from Table 2 counts (see the counterfactual section). Replication crude ratios do reproduce closely.
- Table 1 adjusted OR for rs150665432 in discovery is printed as 2.61 (2.15 to 3.18), while Table 2 and the Results text print 2.59 (2.1 to 3.2). The two printed values do not agree at two decimals.
- Count totals in Table 2 do not match the text. Discovery controls sum to 13,023 (text 13,027) and cases to 15,849 (text 15,851). Replication controls sum to 5,346 (text 5,352) and cases to 4,910 (text 4,916). The gaps are small and no missing-genotype count is printed in the text, so this is not counted as a denominator finding.
- The female all-lung-cancer TT Fisher p-value mismatch described above. The female lung-adenocarcinoma TT value (0.36) reproduces.

The verdict is REPRODUCED_CLEAN on three substantive exact-test checks. It is not a finding that the adjusted associations are wrong, and it does not test the biological or clinical interpretation of the variants.
