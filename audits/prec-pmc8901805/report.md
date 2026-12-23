# Forensic audit of PMC8901805 (Nature Communications 2022)

## Target Work & Canonical Source Anchors

This audit examines "Co-targeting of BAX and BCL-XL proteins broadly overcomes resistance to apoptosis in cancer," published in Nature Communications (2022, volume 13, article 1199, ISSN 2041-1723, Nature Publishing Group) by Andrea Lopez, Denis E. Reyna, Nadege Gitego, Felix Kopp, Hua Zhou, Miguel A. Miranda-Roman, Lars Ulrik Nordstrøm, Swathi-Rao Narayanagari, Ping Chi, Eduardo Vilar (ORCID 0000-0001-6404-3761), Aristotelis Tsirigos (ORCID 0000-0002-7512-8477), and Evripidis Gavathiotis (ORCID 0000-0001-6319-8331). Identifiers are DOI 10.1038/s41467-022-28741-7, PMCID PMC8901805, and PMID 35256598. The JATS XML records received date 2020-10-11, accepted date 2022-02-09, and electronic publication date 2022-03-07, giving a review turnaround of 486 days. No handling editor appears in JATS contributor tags (`editors: []`).

Canonical source retrieval occurred on 2026-12-23 at 06:25:05 CST (2026-12-23T12:25:05Z). Two public sources are pinned in `source_snapshot.json`:

1. Europe PMC / NCBI E-utilities JATS XML for PMC8901805 (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8901805&retmode=xml`, 171,868 bytes, SHA-256 `09282671f7e38c9cc0c2e8ea08623ba72c3b86f2e1311ea68b67fcf0ae873415`).
2. Springer Nature open-access Supplementary Information PDF `41467_2022_28741_MOESM1_ESM.pdf` (`https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-022-28741-7/MediaObjects/41467_2022_28741_MOESM1_ESM.pdf`, 20,267,353 bytes, SHA-256 `79a6eb466ec2ce333e57a84d4c9e054e87e80807215d50d100427d1c9359a819`).

For supplementary falsification and cross-checking, the audit also inspected Springer Nature Reporting Summary `41467_2022_28741_MOESM2_ESM.pdf` (387,610 bytes, SHA-256 `8a32d8bc378891585c7aadef26b7aca532248c4d5aa807b2de62466ca651ab30`) and the Source Data archive `41467_2022_28741_MOESM3_ESM.zip` (40,463,939 bytes, SHA-256 `fba338a425dc15279890ba947602ca61fa4e5601b638d4bd1e30881310b55993`), specifically the extracted numerical workbook `Source data_updated_FINAL.xlsx` (2,212,568 bytes, SHA-256 `88351a41f724872dc6858088f40ab13aec88c60733d608382e6ae98583513db0`). Because PMC8901805 is licensed under CC-BY-4.0, compact verbatim extracts (`sources/pan32_correlations.csv`, `sources/bcl2_n15_correlations.csv`, and `sources/source_data_summary.json`) are included under `sources/` with full attribution to anchor the exact sample sizes (`n = 32`, `df = 30` and `n = 15`, `df = 13`) verified from the workbook. Neither PDF binary nor the full Excel workbook is committed to the repository.

Cross-audit catalog context from `priority_profile.json` links PMC8901805 via shared funding agencies (`NCI NIH HHS` and `NIGMS NIH HHS`) to ten previously confirmed findings across the catalog, including `ml-pmc9249733` (Nature Communications, NIGMS NIH HHS, which also carries `DECISION_P_MISMATCH`), `prec-pmc10954546` (Nature, NCI NIH HHS), and `appl-pmc5358512` (Nature, NCI NIH HHS). Shared federal biomedical funding agencies are broad institutional sponsors rather than evidence of any shared research team or editorial process, and no author, co-author team, or handling editor links PMC8901805 to a prior confirmed finding.

## Audited Claims & Verbatim Quotes

In the main article, Figure 1b and Figure 1f captions state that Pearson correlation p-values between BCL-2 family protein levels and drug log IC50 were calculated using a "two-tailed student t-test." The Supplementary Figure 4 caption (`MOESM1_ESM.pdf`, page 9) makes the same explicit statement: "p value was calculated using two-tailed student t-test." By contrast, the captions for Supplementary Figure 6c (`MOESM1_ESM.pdf`, page 14) and Supplementary Figure 10e (`MOESM1_ESM.pdf`, page 23) state only "p value was calculated using student t-test." No passage in the JATS XML, `MOESM1_ESM.pdf`, or the Reporting Summary (`MOESM2_ESM.pdf`) states that one-tailed Pearson correlation tests were used.

Verbatim anchors verified inside `MOESM1_ESM.pdf` include:

- Page 8 (Supplementary Figure 4): `r=0.0678 p=0.3562`, `r=-0.377 p=0.0830`, `r=0.102 p=0.2894`, `r=-0.772 p<0.0001`, and `r=0.372 p=0.0179`.
- Page 13 (Supplementary Figure 6c): `Relative Bim protein expression Navitoclax log IC 50 r=0.348 p=0.0255`, `BCL-2 : anti-apoptotics protein expression Navitoclax log IC 50 r=-0.469 p=0.0390`, and `Relative BAK protein expression Navitoclax log IC 50 r=0.352 p=0.0241`.
- Page 22 (Supplementary Figure 10e): `BAX:BCL-XL protein expression Combination log IC50 r= -0.284 p= 0.0576` and `Relative BAK protein expression Combination log IC 50 r=0.372 p=0.0179`.

Three ClinicalTrials.gov identifiers (`NCT01989585`, `NCT02079740`, and `NCT03222609`) appear in a single Discussion sentence describing external active clinical trials rather than experiments performed in this paper. They are recorded as background citations and are not tested for endpoint divergence.

## Deterministic Forensic Verification

Ten distinct kernel checks (`tools/forensics/stat_consistency.py`, `verify_nhst`, `test_type="r"`, `tails=2`, `alpha=0.05`) were executed against the anchored verbatim quotes in `MOESM1_ESM.pdf`. Nine checks produced discrepancies and one served as a clean control:

1. `chk-sf6c-bim-decision` (`DECISION_P_MISMATCH`): For BIM versus Navitoclax log IC50 (n = 32 cell lines, df = 30), `r = 0.348` yields a two-tailed p-value of 0.050967, exceeding alpha = 0.05, whereas the printed p-value is 0.0255 (one-tailed).
2. `chk-sf6c-bcl2-decision` (`DECISION_P_MISMATCH`): For BCL-2:anti-apoptotics versus Navitoclax log IC50 (n = 15 cell lines with detectable BCL-2, df = 13), `r = -0.469` yields a two-tailed p-value of 0.077804, exceeding alpha = 0.05, whereas the printed p-value is 0.0390 (one-tailed).
3. `chk-sf4-bak-drift` (`MINOR_NHST_DRIFT`): Page 8 prints `r = 0.372`, `p = 0.0179` despite the page 9 caption specifying a two-tailed test. Two-tailed p at df = 30 is 0.036035.
4. `chk-sf4-mcl1-drift` (`MINOR_NHST_DRIFT`): Page 8 prints `r = 0.0678`, `p = 0.3562`, whereas two-tailed p at df = 30 is 0.712351.
5. `chk-sf4-bcl2-drift` (`MINOR_NHST_DRIFT`): Page 8 prints `r = -0.377`, `p = 0.0830`, whereas two-tailed p at df = 13 is 0.165992.
6. `chk-sf4-bim-drift` (`MINOR_NHST_DRIFT`): Page 8 prints `r = 0.102`, `p = 0.2894`, whereas two-tailed p at df = 30 is 0.578556.
7. `chk-sf6c-bak-drift` (`MINOR_NHST_DRIFT`): Page 13 prints `r = 0.352`, `p = 0.0241`, whereas two-tailed p at df = 30 is 0.048185.
8. `chk-sf10e-bax-bclxl-drift` (`MINOR_NHST_DRIFT`): Page 22 prints `r = -0.284`, `p = 0.0576`, whereas two-tailed p at df = 30 is 0.115196.
9. `chk-sf10e-bak-drift` (`MINOR_NHST_DRIFT`): Page 22 prints `r = 0.372`, `p = 0.0179`, whereas two-tailed p at df = 30 is 0.036035.
10. `chk-sf4-bax-bclxl-clean` (`REPRODUCED_CLEAN`): Page 8 prints `r = -0.772`, `p < 0.0001`. Two-tailed p at df = 30 is approximately 2.3e-7, consistent with the reported bound.

![Comparison of reported one-tailed and recomputed two-tailed Pearson p-values](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Recomputation of the authors' `Source data_updated_FINAL.xlsx` workbook confirms both the exact sample sizes (32 unique cancer cell lines for pan-panel blots and 15 for the BCL-2 subset) and the exact statistical mechanism producing the divergence. Every tested exact p-value across Supplementary Figures 4, 6c, and 10e matches `t.sf(|t|, df)` (one-tailed) rather than `2 * t.sf(|t|, df)` (two-tailed). Specifically, in Supplementary Figure 4, the Excel workbook gives MCL-1 `r = 0.06777` (one-tailed p = 0.356229, two-tailed p = 0.712457), BCL-2 `r = -0.37706` (one-tailed p = 0.082959, two-tailed p = 0.165918), BIM `r = 0.10195` (one-tailed p = 0.289378, two-tailed p = 0.578755), and BAK `r = 0.37250` (one-tailed p = 0.017884, two-tailed p = 0.035769). In Supplementary Figure 6c, matching the 32 protein vectors against `Fig 1f` Navitoclax log IC50 yields BIM `r = 0.34797` (one-tailed p = 0.025492, two-tailed p = 0.050985) and BAK `r = 0.35202` (one-tailed p = 0.024085, two-tailed p = 0.048170), and matching the 15 BCL-2 ratios from `Supplementary Fig 4` column 10 against `Fig 1f` Navitoclax log IC50 yields `r = -0.46863` (one-tailed p = 0.039036, two-tailed p = 0.078071).

Three additional workbook-versus-figure discrepancies appear in `Source data_updated_FINAL.xlsx`:

- In sheet `Supplementary Fig 10` (rows 128 to 159, n = 32), BAK versus combination log IC50 gives `r = 0.1709` (one-tailed p = 0.1749, two-tailed p = 0.3498) and versus linear combination IC50 gives `r = 0.0817` (two-tailed p = 0.6568). The printed values on page 22 (`r = 0.372`, `p = 0.0179`) match single-agent BTSA1.2 log IC50 versus BAK from Supplementary Figure 4 rather than the combination dataset.
- In that same sheet, four other panels printed on page 22 under the axis label `Combination log IC50` match Pearson correlations against linear combination IC50 (`10^log_IC50`): BIM (linear `r = 0.2018`, printed `0.202` vs. log `r = 0.3414`), MCL-1 (linear `r = 0.1723`, printed `0.172` vs. log `r = 0.1544`), BCL-XL (linear `r = 0.1513`, printed `0.151` vs. log `r = 0.2839`), and BAX (linear `r = 0.0464`, printed `0.0464` vs. log `r = 0.0525`), whereas BAX:BCL-XL matches log combination IC50 (`r = -0.2840`, printed `-0.284`).
- In sheet `Supplementary Fig 6`, column 36 (labeled `BCL-2 protein expression ratio to anti-apoptotics`) contains the Navitoclax log IC50 values from `Fig 1f` rather than the BCL-2 ratios stored in `Supplementary Fig 4` column 10.

GraphPad Prism computes two-tailed p-values by default unless one-tailed output is selected. The factor-of-two ratio between every reported exact p-value and the corresponding two-tailed p-value matches the mechanical signature of one-tailed software output exported without adjusting the figure caption text.

## Falsification Checks & Alternative Explanations

We tested four alternative explanations before recording any finding:

1. Disclosed one-tailed hypothesis testing: Full-text searches of the JATS XML, `MOESM1_ESM.pdf`, and `MOESM2_ESM.pdf` found zero occurrences of "one-tailed" or "one-sided." By contrast, `Fig 1b`, `Fig 1f`, and `Supplementary Fig 4` explicitly state "two-tailed student t-test."
2. Sample-size mismatch: To match printed `p = 0.0255` from `r = 0.348` under a two-tailed test would require n = 41 cell lines (df = 39). Both the Western blot panels and the Source Data sheets establish exactly 32 quantified pan-panel cell lines and 15 BCL-2-positive cell lines.
3. Supplementary Figure 7d text extraction artifact: Raw PDF text extraction of page 15 appears to concatenate counts summing to 12 (`n=2 n=1 n=3 n=4 n=2`) beside `Total=10`. Checking `Source data_updated_FINAL.xlsx` sheet `Supplementary Fig 7` resolves this as a PDF label artifact: the underlying counts are 2, 1, 0, 3, and 4, which sum to exactly 10. No finding is issued for Supplementary Figure 7d.
4. Covariate adjustment or non-parametric correlation: Ordinary Pearson correlations recomputed directly from the raw Excel columns match the printed `r` values to three or four significant figures, ruling out partial correlations, rank transforms, or covariate adjustment.

## Limitations & Scope of Verdict

This verdict applies strictly to the reported Pearson correlation p-values in Supplementary Figures 4, 6c, and 10e of `MOESM1_ESM.pdf` and the noted Source Data workbook entries. The primary mechanistic conclusions of PMC8901805, including the strong BAX:BCL-XL correlation with BTSA1.2 activity (`r = -0.772`, two-tailed p approximately 2.3e-7), `Fig 1b` and `Fig 1f` Excel correlations (two-tailed p < 0.02), and in vivo xenograft and PDX efficacy experiments, were not contradicted by these checks. Raw immunoblot images in `Source data Blots_FINAL.xlsx` (121.9 MB) were not examined, and no primary image duplication or Western blot audit was performed.

## License & AI-Assistance Disclosure

This audit record, `proof.json`, `source_snapshot.json`, `manifest.json`, and `diagrams/mechanism.svg` are dedicated to the public domain under CC0-1.0. Any verification or reproduction code executed in this repository is licensed under Apache-2.0.

This audit was drafted and verified with AI assistance using the `antigravity-hourly` automated workflow, operating against deterministic Python verification checks in `tools/forensics/stat_consistency.py` and canonical SHA-256-pinned open-access sources.
