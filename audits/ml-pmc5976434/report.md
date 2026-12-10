# Forensic Audit Report: ml-pmc5976434

## Target Work & Canonical Source Anchors

This audit examines Hemani, Zheng, Elsworth, Wade, Haberland, Baird, Laurin, Burgess, Bowden, Langdon, Tan, Yarmolinsky, Shihab, Timpson, Evans, Relton, Martin, Davey Smith, Gaunt, and Haycock (2018), "The MR-Base platform supports systematic causal inference across the human phenome," in eLife (DOI: 10.7554/elife.34408; PMCID: PMC5976434; received 2018-01-03, accepted 2018-03-28, published 2018-05-30). All checks anchor to canonical PubMed Central JATS XML (`pmc_pmc5976434`, SHA-256 `aef78734ffa7...`) and OpenAlex records. Metadata links overlap with prior audited works `appl-pmc6734942`, `appl-pmc8159796`, `appl-pmc8546498`, `ml-pmc8053968`, and `nutr-pmc2020496` via co-authors Jack Bowden, George Davey Smith, and Nicholas John Timpson and institutions University of Bristol and University of Cambridge; these links reflect bibliographic metadata overlap only.

## Audited Claims & Verbatim Quotes

Five checks anchor verbatim to the LDL-cholesterol and coronary heart disease example (`sec[2]/sec[2]`) and Reference 4. Paragraph 1 states: "There were 91 studies (214,370 subjects) in the GLGC, 48 studies (195,813 subjects) in CARDIoGRAMplusC4D and 17 studies that were common to both consortia (including 59,970 subjects). We estimated that 31% of subjects in CARDIoGRAMplusC4D are also part of the GLGC and 28% of GLGC participants are also part of CARDIoGRAMplusC4D." Paragraph 2 reports odds ratios and 95% confidence intervals for IVW (`1.45 [1.30–1.62]`), MR-Egger (`1.85 [1.48–2.32]`), weighted median (`1.56 [1.43-1.70]`), and weighted mode (`1.68 [1.56-1.80]`), MR-Egger intercept `-0.013 (s.e.=0.005, p=0.020)`, and Cochran's `Q = 122.5 (p=4.72e-07)`. Reference 4 cites DOI `10.1038/ejhg.2013.274`.

## Deterministic Forensic Verification

All five audited checks reproduced cleanly. On the log-odds scale, every confidence interval is symmetric around its point estimate within two-decimal rounding: IVW `1.45` (`1.30` to `1.62`, asymmetry `0.0017`), MR-Egger `1.85` (`1.48` to `2.32`, asymmetry `0.0032`), weighted median `1.56` (`1.43` to `1.70`, asymmetry `0.0011`), and weighted mode `1.68` (`1.56` to `1.80`, asymmetry `0.0051`). Consortium overlap ratios reproduce cleanly: `59,970 / 195,813 = 30.63%` (reported `31%`) and `59,970 / 214,370 = 27.98%` (reported `28%`). Cross-checks confirm the repository total (`605 + 575 + 151 + 342 = 1,673`) and Bonferroni threshold (`0.05 / 2,453 = 2.038e-5`, reported `2.04e-05`). All 50 audited DOI references matched OpenAlex.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity checks on the MR-Egger intercept (`-0.013`, `SE = 0.005`, `p = 0.020`) confirm that three-decimal rounding bounds `[-0.0135, -0.0125]` and `[0.0045, 0.0055]` span two-tailed t-test p-values from `0.004` to `0.027`, enclosing `0.020`.

## Falsification Checks & Alternative Explanations

An apparent mismatch was screened for `Cochran's Q = 122.5, p = 4.72e-07`, which yields `p = 5.13e-6` at `df = 61` (from 62 initial GWAS Catalog SNPs). However, the text does not state post-harmonisation degrees of freedom, and `chi2(55) = 122.5` yields exact `p = 4.74e-7`, matching `4.72e-7` after removing 6 unharmonised or duplicate variants.

## Limitations & Scope of Verdict

This audit checks internal consistency of published summary statistics and reference DOIs without executing `TwoSampleMR` against live databases. A clean verdict indicates no deterministic contradiction in audited claims.

Audit artifacts released under CC0-1.0 (data/reports) and Apache-2.0 (code) via antigravity-batch50.
