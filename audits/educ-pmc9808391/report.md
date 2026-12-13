# Audit Report: A study of factors influencing Chinese college students' intention of using metaverse technology for basketball learning: Extending the technology acceptance model

- Work ID: `educ-pmc9808391`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.1049972`
- PMCID: `PMC9808391`
- Journal: Frontiers in Psychology (published December 20, 2022)

## Target Work & Canonical Source Anchors

Ren et al. (2022) surveyed Chinese college freshmen and sophomores online between February and March 2022 using a five-point Likert instrument adapting the Technology Acceptance Model (TAM) with flow experience (FL), perceived ease of use (PEU), perceived usefulness (PU), attitude (AT), behavioral intention (BI), and use behavior (UB), plus multi-group gender invariance testing in AMOS 22.0. Out of 1,317 collected questionnaires, 478 were excluded and 839 valid responses remained (effective recovery rate 63.71%). JATS front matter records receipt on October 21, 2022, acceptance on November 30, 2022, and electronic publication on December 20, 2022 (40-day turnaround), handled by editor Antonio P. Gutierrez de Blume.

Canonical source anchored in `source_snapshot.json`:

- `pmc_pmc9808391` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9808391&retmode=xml` (SHA-256: `eb80529dc99e6bb5d69ae7c57f720660c3161030346c3f710ee542fa139a6d86`).
- Locally inspected S3 mirrors outside the commit tree (`PMC9808391.1.pdf`, 18 pages, and `fpsyg-13-1049972-g001.jpg`, Figure 1 structural diagram) were used to cross-check Figure 1 labels and verify PDF parity against the JATS XML.

## Audited Claims & Verbatim Quotes

- Sample size and demographic margins (Section 3.3 and Table 2): "During this study, 1,317 samples were collected. After removing 478 invalid samples, there were 839 remaining samples, and the effective recovery rate was 63.71%." Table 2 reports Male 292 (34.8%) and Female 547 (65.2%), Freshman 530 (63.2%) and Sophomore 309 (36.8%), seven academic majors summing to 839, and five home regions summing to 839.
- Non-response bias chi-square tests (Section 3.3 and Table 3): "Gender 1.265 2 0.531 Grade 2.486 2 0.288 Hometown 13.216 8 0.105".
- Five-point Likert constructs and descriptive statistics (Section 3.2 and Table 4): "...using a five-point Likert scale ranging from 1 for strongly disagree to 5 for strongly agree." Table 4 reports means and standard deviations FL 3.608 (0.760), PEU 3.611 (0.724), PU 3.692 (0.721), AT 3.702 (0.728), BI 3.590 (0.805), and UB 3.660 (0.743).
- Discriminant validity matrix (Table 9): FL-to-UB off-diagonal correlations range from 0.490 to 0.676, with Fornell-Larcker square roots of AVE 0.740, 0.788, 0.795, 0.787, 0.819, and 0.796 along the diagonal.
- Structural model fit (Table 11): chi2 = 467.345, df = 178, chi2/df = 2.626, RMSEA = 0.044, GFI = 0.950, IFI = 0.973, CFI = 0.973, TLI = 0.968, SRMR = 0.034.
- Multi-group gender invariance (Table 13): PEU to BI CMIN = 6.372, p = 0.012, while all other nine paths report p >= 0.134.

## Deterministic Forensic Verification

All nine anchored checks in `proof.json` reproduce cleanly (`REPRODUCED_CLEAN`):

- `chk_table2_gender_split` (`contingency`): Verified 292 + 547 = 839 (34.80% and 65.20% vs. printed 34.8% and 65.2%), and across all four blocks of Table 2 the maximum percentage rounding deviation at N = 839 is 0.048 percentage points.
- `chk_table3_chi2_gender` and `chk_table3_chi2_hometown` (`nhst`): Exact chi-square survival p-values yield 0.53126 (df = 2, reported 0.531), 0.28852 for Grade (df = 2, chi2 = 2.486, reported 0.288), and 0.10463 (df = 8, reported 0.105).
- `chk_table4_grim_fl` and `chk_table4_grim_peu` (`grim`): Under N = 839 on a 1-to-5 scale with 3 items (denominator 2,517) and 4 items (denominator 3,356), integer item sums exist matching all 3-decimal Table 4 means (`9,081` or `9,082` for FL = 3.608; `12,117` to `12,120` for PEU = 3.611), and all six SDs sit well below Bhatia-Davis upper bounds (minimum cap 1.874).
- `chk_table9_corr_psd` (`correlation_matrix_forensics`): The 6x6 correlation matrix in Table 9 is strictly positive definite with minimum eigenvalue +0.285752 and maximum eigenvalue +4.027223.
- `chk_table11_sem_rmsea` (`clinical_psych_algebra`): With chi2 = 467.345, df = 178, and N = 839, closed-form RMSEA equals 0.04404 (`N - 1` denominator) or 0.04402 (`N` denominator), matching printed 0.044. The CFA model in Table 8 (21 indicators across 6 factors, df = 174, chi2 = 2.227 x 174 = 387.498) likewise yields RMSEA = 0.03826, matching printed 0.038.
- `chk_table13_cmin_peu_bi` (`nhst`): 1-df chi-square survival p for CMIN = 6.372 equals 0.01159 (reported 0.012), and all 10 CMIN tests in Table 13 match exact 1-df p-values within 0.0006.
- `chk_llm_prompt_residue` (`llm_and_reference_forensics`): Full-text scan found zero unquoted LLM assistant or refusal boilerplate hits. Complementary checks verified Table 6 EFA commonalities equal squared loadings summing to eigenvalues, Table 7 AVE (0.547-0.670) and CR (0.782-0.874) match factor loadings within 0.0005, and 368 three-decimal table values show uniform terminal digits (chi2 = 5.696, p = 0.770).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

A direct comparison between Figure 1 and Table 12 illustrates why the tabular model takes precedence numerically. Treating Table 12's standardized direct path coefficients as matrix `B` and solving total effects `(I - B)^(-1) - I` with `PEU -> PU = 0.789` reproduces every indirect and total effect reported in Table 12 within 0.0006: `PEU -> AT` indirect = 0.40949 (reported 0.409), `PEU -> BI` indirect = 0.15750 (reported 0.158), `PEU -> UB` indirect = 0.55989 (reported 0.560), `PU -> BI` indirect = 0.07733 (reported 0.077), `PU -> UB` indirect = 0.29393 (reported 0.294), `FL -> BI` indirect = 0.03859 (reported 0.038, total 0.19559 vs. 0.196), `FL -> UB` indirect = 0.20485 (reported 0.205), and `AT -> UB` indirect = 0.07733 (reported 0.077, total 0.47633 vs. 0.476). Conversely, substituting Figure 1's printed value of `0.649` for `PEU -> PU` drives the implied indirect effects down to `0.33683` (`PEU -> AT`), `0.13408` (`PEU -> BI`), and `0.51874` (`PEU -> UB`), proving that `0.789` governed the underlying AMOS estimation while Figure 1 carries an incorrect label.

## Falsification Checks & Alternative Explanations

We tested three potential structural-impossibility hypotheses against alternative benign explanations and ruled each out:

1. Discrepancy between Table 9 correlations (`r(PEU, PU) = 0.672`, `r(AT, UB) = 0.622`, `r(BI, UB) = 0.676`) and Table 12 standardized structural paths (`PEU -> PU = 0.789`, `AT -> UB = 0.399`, `BI -> UB = 0.519`): In Table 9, off-diagonal entries represent observed composite Pearson correlations attenuated by measurement error rather than disattenuated latent correlations. Dividing `0.672` by `sqrt(CR_PEU * CR_PU) = sqrt(0.868 * 0.873) = 0.870` yields `0.772`, consistent with the latent path `0.789`, and disattenuating the `AT/BI/UB` submatrix predicts OLS weights `0.365` (`AT -> UB`) and `0.527` (`BI -> UB`), reconciling Table 9 with Table 12.
2. Retracted bibliography screening via Crossref and PubMed: Screening 105 DOIs and 16 PMIDs flagged two retracted citations, Chen and Wang (2021, ref17, `10.1186/s13638-021-01943-1`) and Lin and Liu (2021, ref67, `10.1155/2021/9497388`). However, both retraction notices were issued after this article's December 20, 2022 publication date (January 10, 2023 and August 2, 2023), so pre-publication citation criteria are not met. Minor Frontiers XML parser anomalies (`ref43`/`ref44` duplicate, missing `ref36` ID, `ref119` concatenated DOI/PMID, and copied journal titles on four references) represent reference-formatting artifacts rather than phantom DOI mismatches, and DOI-less records spot-checked in Crossref and web indexes matched real works.
3. Same-team overlap check against Yang, Ren, and Gu (2022, `PMC9483595`, N = 1,074, published September 8, 2022): Although both studies share authors, basketball metaverse survey items (`BI`, `AT`, `UB`), and overlapping Chinese student sampling frames, psychometric metrics differ (`alpha`, `AVE`, loadings, and N = 839 vs. 1,074), and JATS body 8-gram overlap is only 34 shared 8-grams across 8,299 tokens.

## Limitations & Scope of Verdict

Raw item-level survey responses (`N = 839`) are not publicly deposited and remain unavailable except upon request from the authors. No supplementary spreadsheets, clinical trial registry records, or preprints exist to verify raw factor extractions, model modification indices, or exact group sample allocations in Table 3 (`gender`, `grade`, `hometown`). Verification therefore applies strictly to the published aggregate tables, structural matrices, fit formulas, XML metadata, and cited reference metadata.

While no mathematical impossibility under `catalog/taxonomy.json` occurred, readers should note six internal reporting discrepancies in `PMC9808391`:

- Abstract sample-size typo: the Abstract states `849` effective samples whereas Section 3.3 (`1,317 - 478`), Table 2, and RMSEA math establish `N = 839`.
- Figure 1 label and coefficient swaps: Figure 1 places `PU1`, `PU3`, and `PU4` under latent `FL`, places `FL1`, `FL2`, `FL3`, and `FL1` under latent `PU`, copies `PU` R-squared values onto its loading arrows (`0.649, 0.645, 0.629, 0.608`), prints `0.663` instead of `0.634` above `PEU2`, and prints `0.649` instead of `0.789` on the `PEU -> PU` path.
- Construct acronym drift: Section 4.1 mislabels Table 4 extremes as `CI`, `FE`, and `CH` instead of `UB`, `FL`, and `BI`; Table 1 uses `AC1-AC4` and `F1-F3` versus `UB1-UB4` and `FL1-FL3` in Tables 5-7; Table 8 prints `JCFA Value`; Section 5 prints "cloud universe technology"; and Section 7 uses `UI`.
- Direct versus total effects conflated in Section 4.5: prose reports `PEU -> AT` (`beta = 0.560, p = 0.001`) and `AT -> UB` (`beta = 0.476`) as direct effects, whereas Table 12 shows direct `PEU -> AT` is `0.171` (`p = 0.183`, non-significant), `0.560` is `PEU -> UB` indirect effect, and `0.476` is `AT -> UB` total effect (direct `0.399`).
- Moderation overclaim in Section 7: Conclusion asserts gender moderated `AT -> BI` and `FL -> AT`, contradicting Table 13 (`CMIN = 2.244, p = 0.134` and `CMIN = 1.238, p = 0.266`) and Results Section 4.5.
- Post-publication retractions in bibliography: Chen and Wang (2021, ref17) and Lin and Liu (2021, ref67) were retracted in January and August 2023 after this study appeared on December 20, 2022, leaving this study's published model estimates unaffected.

## License & AI Disclosure

Audit prose, tables, and the SVG diagram in this report are dedicated to the public domain under `CC0-1.0`; verification scripts and schema tooling are licensed under `Apache-2.0`. This audit bundle was generated and verified by autonomous model `antigravity-hourly` on December 13, 2026 (Central Time, `America/Chicago`). The Consigliere MCP server was inactive in this session, so action logging via `log_evidence` could not be executed.
