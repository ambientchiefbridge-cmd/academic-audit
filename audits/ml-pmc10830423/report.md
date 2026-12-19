# Audit Report: Motion of VAPB molecules reveals ER-mitochondria contact site subdomains (PMC10830423)

## Target Work & Canonical Source Anchors

This audit examines "Motion of VAPB molecules reveals ER-mitochondria contact site subdomains." by Christopher J. Obara, Jonathon Nixon-Abell, Andrew S. Moore, Federica Riccio, David P. Hoffman, Gleb Shtengel, C. Shan Xu, Kathy Schaefer, H. Amalia Pasolli, Jean-Baptiste Masson, Harald F. Hess, Christopher P. Calderon, Craig Blackstone, and Jennifer Lippincott-Schwartz, published in Nature in 2024 (DOI 10.1038/s41586-023-06956-y, PMCID PMC10830423). The JATS XML records received date 2022-08-27, accepted date 2023-12-08, and online publication date 2024-01-24, yielding a 468-day submission-to-acceptance interval. The JATS front matter lists no handling editor and notes peer review contributions from Sharon Wolf and anonymous reviewers. Acknowledgements list funding from the Howard Hughes Medical Institute and the National Institute of Neurological Disorders and Stroke. Competing interests disclose that C.P.C. is the founder and employee of Ursa Analytics, which provides nonparametric Bayesian analysis services.

All checks anchor to SHA-256-verified public open-access files fetched from NCBI E-utilities and the PMC Open Access S3 archive:

- JATS XML (`pmc_pmc10830423`): 161,459 bytes, SHA-256 `90e62334a5c35d407c4765fe3dda452e011081bf297fa58864b40b7cde39dace`
- Source Data Fig. 2 (`41586_2023_6956_MOESM8_ESM.xlsx`, local sandbox alias `blob_supp_moesm8_xlsx.xlsx`): 44,498 bytes, SHA-256 `b110fcb3837a673ad33f4bb17aa9319c86161a10f5a3e0df41863e3d61c5aae4`
- Source Data Fig. 3 (`41586_2023_6956_MOESM9_ESM.xlsx`, local sandbox alias `blob_supp_moesm9_xlsx.xlsx`): 43,396 bytes, SHA-256 `ea107e09c77d4e06628bc7685bfef0059aa07357cc975081570b00d76ad468fb`
- Source Data Fig. 4 (`41586_2023_6956_MOESM10_ESM.xlsx`, local sandbox alias `blob_supp_moesm10_xlsx.xlsx`): 32,049 bytes, SHA-256 `85219436d9c880542673890928f9a135b99229197c7837c00e014bffc83aaa79`
- Source Data Extended Data Fig. 3 (`41586_2023_6956_MOESM13_ESM.xlsx`, local sandbox alias `blob_supp_moesm13_xlsx.xlsx`): 11,921 bytes, SHA-256 `d11d4aabe549c861515f96c9a23b7a54693eaaac2d00cc9bed339c379a178af6`

Visual inspection also checked the published Extended Data Fig. 3 raster image (`41586_2023_6956_Fig7_ESM.jpg`, 107,504 bytes, SHA-256 `78eedfbd35a2cedbb3817a4b7a6133db57eeef374ee07d1cc3d4d34a0053eb06`) and Fig. 3 raster image (`41586_2023_6956_Fig3_HTML.jpg`, 164,439 bytes, SHA-256 `30ec7f6dddc7bba77a859dda14b5558a31307fc6dc5b09ef6f58a3da912bd0f4`), neither of which is committed to git. All 67 PMID-indexed references in the bibliography were checked via PubMed E-utilities and yielded zero retracted or flagged citations. Web search located no correction, erratum, retraction, Matters Arising comment, or PubPeer thread for DOI `10.1038/s41586-023-06956-y`. The linked GitHub repository `cjobara/Obara-Nixon-Abell-2023-Nature` (`README.md`, 3,040 bytes, GPL-3.0) indexes five component analysis repositories (`sptPALM_general`, `ERMCS_specific`, `LocalDiffusion`, `UrsaAnalyticsCode`, and `FIB-SEM_curvature`), a bioRxiv preprint (`10.1101/2022.09.03.505525v1`), and the Figshare archive (`10.25378/janelia.c.6916543.v1`).

## Audited Claims & Verbatim Quotes

Primary discrepancy (Extended Data Fig. 3e caption, XML XPath `.//sec[@id='Sec21']`):

> to VAPB expression level, suggesting the law of mass action is satisfied (n = 24 cells; p = 0.2028 VAPB, p = 0.0316 VAPB at ERMCS; two-sided F-test, dFn=1 dFd=22, testing significance of the

Earlier in the same caption, panel c states:

> that physically encounter an ERMCS, showing the majority of VAPB is freely diffusing in the ER (n = 23 cells).

Three positive-control claims anchored in `.//sec[@id='Sec1']` were audited against the deposited Excel workbooks:

- Fig. 2d dwell-time median:

> Inset shows leaving frequency of molecules within the ERMCS ( n = 427 binding interactions, median = 556 ms). e , VAPB localization density of an ERMCS with representative interacting single VAPB trajectory

- Fig. 3f mitochondrial enrichment coefficient:

> enrichment coefficient derived from the same cells ( n = 22 cells (control), 14 cells (+PTPIP51); P = 0.0003; Dunnett’s T3 multiple comparisons test, two-sided). g , Airyscan micrograph of TA (cyan)

- Fig. 4g bound-state dwell-time medians:

> bound state ( n = 734 (WT), 483 (P56S) binding interactions; median values: WT, 715 ms; P56S, 1.358 s). Scale bars, 5 µm ( b ), 2 µm ( c , left), 500 nm ( c , right), 200 nm ( d ), 250 nm ( e

## Deterministic Forensic Verification

A standalone Python script (`audits/ml-pmc10830423/repro.py`) using only the standard library (`zipfile`, `xml.etree.ElementTree`, `hashlib`, `json`, `math`, and `statistics`) runs inside the isolated, network-disabled verification sandbox. It checks the SHA-256 hash of each Source Data workbook before parsing OOXML sheets and computing exact regularized incomplete beta tail probabilities for F and t distributions.

![Extended Data Fig. 3e caption transposition and Source Data controls](diagrams/mechanism.svg)

In `41586_2023_6956_MOESM13_ESM.xlsx`, sheet `Fig S3e` (`xl/worksheets/sheet3.xml`) holds trajectory counts in column B (rows 3 to 26, n = 24), total VAPB values in column C (n = 24), and `VAPB at CS` values in column D (n = 23, with cell `D13` empty where `B13 = 90` and `C13 = 0.011111`). Two-sided ordinary least squares slope F-tests give:

- Total VAPB (columns B and C): `n = 24`, `dFn = 1`, `dFd = 22`, slope `-0.00098626`, `R^2 = 0.193233`, `F = 5.269348`, `p = 0.031607`
- VAPB at ERMCS (columns B and D): `n = 23`, `dFn = 1`, `dFd = 21`, slope `-0.00085449`, `R^2 = 0.076037`, `F = 1.728192`, `p = 0.202819`

The published caption transposes these two p-values and lists only `dFd=22`. It attaches `p = 0.2028` to total `VAPB` and `p = 0.0316` to `VAPB at ERMCS`, even though `VAPB at ERMCS` has `n = 23`, `dFd = 21`, and `p = 0.2028`. Visual inspection of the published panel image (`41586_2023_6956_Fig7_ESM.jpg`) confirms that the figure itself prints the correct values: cyan `VAPB p=0.0316` with a dashed negative trend line and red `VAPB at CS p=0.2028` without a trend line. The sentence immediately preceding the parenthetical in the caption also matches the non-significant ERMCS result (`"the probability of ERMCS-associated VAPB engagement is uncorrelated to VAPB expression level"`).

All three formal positive-control sandbox checks pass cleanly:

- Fig. 2d (`MOESM8_ESM.xlsx`, sheet `Fig 2d`, column A, `n = 427`): recomputed median is `556.4516 ms` versus published `556 ms` (absolute delta `0.4516 ms`, tolerance `1.0 ms`).
- Fig. 4g (`MOESM10_ESM.xlsx`, sheet `Fig4f`, columns A and B): recomputed WT median is `715.0538 ms` (`n = 734`) versus published `715 ms`, and recomputed P56S median is `1.357527 s` (`n = 483`) versus published `1.358 s` (absolute delta `0.000473 s`, tolerance `0.002 s`).
- Fig. 3f (`MOESM9_ESM.xlsx`, sheet `Fig 3f`, columns K and M, log10-transformed positive values matching the visual log10 axis in `Fig3_HTML.jpg`): control `n = 22` (one zero omitted) versus PTPIP51 overexpression `n = 14` (two zeros omitted) yields Welch/Dunnett T3 `t = 4.596190`, `df = 25.0375`, raw `p = 0.00010579`, and Sidak-adjusted `p = 0.000317` (three comparisons vs. control) versus published `P = 0.0003` (absolute delta `0.000017`, tolerance `0.0001`).

## Counterfactual Mechanism & Sensitivity Analysis

Under the literal caption assignment (`chk_ed3e_caption_p_swap`), the `VAPB at ERMCS` slope test should yield `p = 0.0316` with `dFd = 22`. Re-executing the `VAPB at CS` column (`B` vs. `D`, `n = 23`, `dFd = 21`) produces `p = 0.202819`, diverging from the caption value by `0.171219` (above the `0.05` divergence threshold). In the counterfactual run encoded in `repro.py`, swapping the two series labels so that the `n = 24` total `VAPB` regression (`dFd = 22`, `p = 0.031607`) is assigned to `VAPB at ERMCS` reproduces the caption text to within `0.000007` (tolerance `0.001`).

This audit classifies the sandbox check under `UNDECLARED_SUBSET_DEPENDENCE` solely because that is the repository schema token triggered when a published statistic diverges from the declared series and matches a different series/sample size (`n = 24` vs. `n = 23`). Substantively, the evidence points to a caption copy-edit transposition and omitted `dFd = 21`, not to hidden observation filtering or selective reporting. No rows were altered, and the plotted panel image displays the unswapped p-values.

## Falsification Checks & Alternative Explanations

Before classifying Extended Data Fig. 3e as a confirmed discrepancy, several alternative explanations were tested against the primary files:

1. Could cell `D13` (`B13 = 90`, `C13 = 0.011111`, `D13` blank) be an undocumented exclusion? Unlikely. The `Statistics and reproducibility` section states that not all imaged regions contained mitochondria-associated contact sites, and Extended Data Fig. 3c in the same caption explicitly reports `n = 23 cells`. No text in the JATS XML contains `"exclud"`.
2. Could the `0.0316` vs. `0.2028` mismatch reflect a rounded p-value or an alternative regression method (such as Deming or weighted least squares)? No. Standard OLS slope F-tests reproduce both four-decimal p-values (`0.031607` and `0.202819`) exactly to the fourth decimal place, only attached to the opposite series relative to the caption.
3. Could the discrepancy reflect a problem in Fig. 3f's multiple-comparisons adjustment? No. Initial linear-scale calculations failed to match `P = 0.0003`, but inspecting `41586_2023_6956_Fig3_HTML.jpg` revealed a `log10` y-axis spanning `-2` to `+2`. Re-running Dunnett's T3 with Sidak correction on `log10`-transformed positive values reproduced `P = 0.0003` (`0.000317`) and explained the exact `n = 22` and `n = 14` sample sizes.
4. Broader workbook spot checks outside the sandbox also reproduced cleanly across `MOESM7` to `MOESM16`, including Fig. 1i (`P = 0.9724`), Extended Data Fig. 1d (`p > 0.9999`), Fig. 1m (`p < 0.0001` and `p > 0.9999`), Fig. 2g (`p < 0.0001`), Fig. 3d/3j/ED Fig. 9c minor axis P56S (`0.001336` vs. `0.0013`), Fig. 3f contact-site counts (`0.657` and `0.0005`), Fig. 3m/ED Fig. 9d (`0.0068` and `0.0528`), and ED Fig. 8e (`> 0.9999` and `0.9682` vs. `0.9719`).

One secondary data-completeness observation arose while inspecting `MOESM10_ESM.xlsx`: sheet `Fig4f` contains the 734 WT, 483 P56S, and 427 Complete Only dwell-time entries plotted in Fig. 4g, and sheet `Fig4g` contains the derived CDF and normalized histogram bins. The raw trapped-proportion data plotted in Fig. 4f (`n = 160` WT and `120` P56S contact sites) are absent from `MOESM10_ESM.xlsx`.

## Limitations & Scope of Verdict

The overall verdict `FINDING_CONFIRMED` carries severity tier `tier2_table_arithmetic` and headline impact `does_not_affect_headline`. It records a minor caption-level transposition in Extended Data Fig. 3e (`p = 0.2028` and `p = 0.0316` swapped, `dFd = 21` omitted for `n = 23` cells) alongside the accurate published panel image, plus the secondary sheet-mislabeling omission in `MOESM10_ESM.xlsx` where Fig. 4f trapped-proportion data are missing.

This audit did not re-run raw sptPALM trajectory tracking, 3D FIB-SEM curvature segmentation, or the nonparametric Bayesian local-diffusion estimator hosted on Figshare and the five linked GitHub repositories. Those upstream pipelines and the headline structural claims remain untested here. This report was prepared by `antigravity-hourly` under `CC0-1.0` (data and proof bundle) and `Apache-2.0` (repository tooling) and describes observable file contents and statistical outputs only.
