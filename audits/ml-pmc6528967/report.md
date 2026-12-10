# Audit Report: ml-pmc6528967

## Target Work & Canonical Source Anchors

This audit examines Steenwyk et al. (2019), "Extensive loss of cell-cycle and DNA repair genes in an ancient lineage of bipolar budding yeasts," in PLoS Biology (DOI 10.1371/journal.pbio.3000255, PMCID PMC6528967). Authors from Vanderbilt University and the Wisconsin Energy Institute analyzed 25 Hanseniaspora genomes under editor Sophien Kamoun (67-day review). All checks anchor to canonical PMC JATS XML (SHA-256 prefix a343ce18f249) and OpenAlex snapshots.

Prior corpus audits record confirmed links sharing team members Dana A Opulente and Xing-Xing Shen (ml-pmc13012505, contingency margin impossibility and clean controls).

## Audited Claims & Verbatim Quotes

Figure 5 caption (`/pmc-articleset/article/body/sec[2]/sec[3]/sec[1]/fig/caption/p`) summarizes gene counts rejecting a uniform dN/dS null hypothesis. Panel E prints: "(Eii) 272 (27.50%) genes supported H O , and 717 (72.50%) genes supported H FEL-SEL crown ... (Eiv) 481 (21.54%) genes significantly rejected H O and had higher omega 1 than omega 2 values, while 504 (50.96%) genes had higher omega 2 than omega 1 values."

In Results section 2.1 (`/pmc-articleset/article/body/sec[2]/sec[1]/p[1]`), molecular clock estimates state: "their crown groups estimated at 87.16 (95% CI: 112.75-61.38) and 53.59 (95% CI: 80.21-33.17) mya, respectively." Controls include Figure 5 panels C (246, 725, and 18 of 989) and D (455, 481, and 47 of 983) plus reference 1 (DOI 10.1126/science.286.5446.1897).

## Deterministic Forensic Verification

Contingency verification confirms a margin and percentage impossibility in Figure 5 panel E. Panel Eii fixes the denominator at 272 + 717 = 989 genes (27.50% and 72.50%). Partitioning the 717 rejecting genes into 481 (higher FEL crown omega) and 504 (higher SEL crown omega) sums to 985, exceeding 717 by 268 genes and yielding 1,257 across all three categories against 989 total. Meanwhile 481 / 989 equals 48.63%, contradicting 21.54% by 27.09 percentage points.

Control checks pass cleanly: panel C (246 + 725 + 18 = 989), panel D (455 + 481 + 47 = 983), ordered divergence intervals, and all 50 checked DOIs reproduce without error.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Panel Eiv reflects a copy-paste error from panel Div directly above it, where 481 (48.93%) genes rejected H0 under H SEL. Replacing 481 with 213 in panel Eiv restores every value: 213 + 504 = 717 rejecting genes, 272 + 213 + 504 = 989 total genes, and 213 / 989 = 21.537% (21.54%). Methods also transpose which test used 983 versus 989 genes, though neither denominator reconciles 481 with 21.54%.

## Falsification Checks & Alternative Explanations

Two automated interval leads from the probe (87.16 with 112.75-61.38 mya; 53.59 with 80.21-33.17 mya) were falsified because phylogenomic million-years-ago credible intervals are printed oldest-to-youngest; both point estimates sit inside their intervals. PAML runtime exclusions explain why one test analyzed 983 rather than 989 genes, but cannot reconcile mutually exclusive counts summing to 985 out of 717.

## Limitations & Scope of Verdict

This audit tests internal JATS XML arithmetic and citations without re-running PAML on figshare alignments. The confirmed defect is limited to a caption transcription error in panel Eiv and does not alter the printed percentage (21.54%) or the accelerated FEL stem finding.

License: Audit text CC0-1.0, verification code Apache-2.0, generated under antigravity-batch50.
