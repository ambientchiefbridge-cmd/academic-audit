# Audit Report: psyc-pmc7335069

Overall verdict: FINDING_CONFIRMED (CONTINGENCY_MARGIN_IMPOSSIBILITY).

## Target Work & Canonical Source Anchors

This audit examines Seidlitz et al. (2020), "Transcriptomic and cellular decoding of regional brain vulnerability to neurogenetic disorders," published in Nature Communications (ISSN 2041-1723, volume 11, DOI 10.1038/s41467-020-17051-5, PMCID PMC7335069, PMID 32620757, 330 citations in OpenAlex). PubMed Central JATS XML records submission on 2019-11-15, acceptance on 2020-05-11, and publication on 2020-07-03 (178-day review turnaround). All 22 JATS contributors carry `contrib-type="author"`, and the XML lists zero handling editors.

Canonical source files pinned in `source_snapshot.json` are PubMed Central JATS XML `PMC7335069` (173,358 bytes, SHA-256 `e4ccf50fbadd900284c89cb3b1687310833992d69244eb821998843918e77cbd`) and the subsequent Author Correction `PMC7672093` (DOI 10.1038/s41467-020-19362-z, 21,185 bytes, SHA-256 `2317f745777815f78ec711239e2bfc1784571b1c71d6ef4c7427914ac99dd316`). The Data availability note points to `https://github.com/jms290/PolySyn_MSNs` (HEAD commit `9bb6e778`, 2020-08-03), from which 13 plain-text files are pinned by SHA-256 under `audits/psyc-pmc7335069/data/` for network-isolated sandbox verification.

Priority profiling flagged prior confirmed links to the same first author (`Jakob Seidlitz` in `psyc-pmc9272767`, verdict `UNDECLARED_SUBSET_DEPENDENCE` involving Table 3 ROI counts vs. a distributed CSV) and to `Nature communications` (nine prior confirmed audits across multiple taxonomy classes, alongside four clean audits in the same journal). In the present paper, the confirmed kernel finding is an arithmetic conservation failure in reported subgroup counts (`CONTINGENCY_MARGIN_IMPOSSIBILITY`), distinct from `psyc-pmc9272767`. However, the deposited GitHub leave-one-feature-out (LOFO) files exhibit an analogous dataset-to-text integrity anomaly documented below as a separate diagnostic finding.

## Audited Claims & Verbatim Quotes

Claim 1 (Methods Sec26, `//sec[@id='Sec26']`):

> a subset of 55 CNV carriers in our study from whom we had gathered measures of LCL gene expression as well as sMRI brain scans. These study participants all carried an extra X-chromosome (11 XXX, 23 XXY, 11 XXYY)

Results Sec7 (`//sec[@id='Sec7']`) repeats the same total without subgroup counts:

> A subset of 55 patients in our study that carried an extra X-chromosomes had previously provided a blood sample for gene expression analysis ( N = 55, karyotypes: XXX, XXY, XXYY).

Claims 2 and 3 (Results Sec3, `//sec[@id='Sec3']`):

> + Network + CNV × Network; F(6) Class = 6.323, P = 1.6 × 10 −6 ; F(30) Group × Class = 3.466, P = 2 × 10 −9 ). For example, MS increases in participants with Down syndrome relative to controls were si

Claim 4 (Methods Sec27, `//sec[@id='Sec27']`):

> yielding a list of N = 7971 genes with detected brain expression

Diagnostic reference (Results Sec3, `//sec[@id='Sec3']`, paraphrased here because inline XML tags split its anchor string): the authors report that excluding each individual cortical feature before MSN construction showed that mean curvature (+X, +Y) and gray matter volume (-X, +21, -22q11, -11p13) contributed most to the topography of observed MS changes (Supplementary Fig. 2b).

## Deterministic Forensic Verification

![Arithmetic conservation check for Sec26 karyotype counts and deposited LOFO diagnostic across six CNVs](diagrams/mechanism.svg)

Check 1 (`chk-sec26-karyotype-sum`, `contingency`): `verify_contingency(table=[[11, 23, 11]], reported_row_totals=[55])` computes a row sum of 45 against the stated total of 55, returning `row_total_mismatch` (deficit of 10 participants) and verdict `CONTINGENCY_MARGIN_IMPOSSIBILITY`.

Check 2 (`chk-github-hpa-repro`, `reexecution_sandbox`): sandboxed execution of `repro.py` against SHA-256-pinned `data/brain_genes_HPA.txt` counts exactly 7,971 non-empty gene symbols, matching Sec27 (`REPRODUCED_CLEAN`).

Analytical consistency note (Results Sec3 ANOVA): because the text omits residual `df2`, the two F-tests are evaluated in prose rather than bound as strict literal-df kernel checks. Using inferred `df2 = 870` (6 CNVs times 152 left-hemisphere regions = 912 minus 42 model parameters), `F(6, 870) = 6.323` yields `p = 1.5959e-06` (reported `P = 1.6 x 10^-6`), and `F(30, 870) = 3.466` yields `p = 2.0101e-09` (reported `P = 2 x 10^-9`).

In the same sandboxed run, `repro.py` audited all six deposited `*_MSNs_LOFO.txt` tables alongside `*_GM_DXvNV.txt` from `https://github.com/jms290/PolySyn_MSNs`:

```text
Group   | Min feat | r(MSN,min) | r(LOFO_GM, GM_DXvNV) | Max OLS resid | Identical cols (152/152)
SCAx    | MC       |   0.836938 |            +0.253191  |     3.343e+00 | none
SCAy    | MC       |   0.815855 |            -0.066299  |     4.218e+00 | none
VELOC   | GM       |   0.080189 |            +0.616639  |     7.975e-01 | none
Turner  | GM       |   0.099559 |            +1.000000  |     1.243e-14 | none
Downs   | GM       |   0.324224 |            +1.000000  |     1.421e-14 | none
WAGR    | GM       |   0.172050 |            +1.000000  |     1.155e-14 | CT==SA==MC==IC
```

In `Turner_MSNs_LOFO.txt`, `Downs_MSNs_LOFO.txt`, and `WAGR_MSNs_LOFO.txt`, the column labeled `GM` (intended to represent a 4-feature leave-GM-out MSN contrast map) is an exact affine transformation of the single-feature `*_GM_DXvNV.txt` map across all 152 left-hemisphere regions (`slope = 1.54080485`, `2.22401783`, and `1.42206757`; `intercept = +0.30285514`, `-2.41443063`, and `-1.79184438`; maximum absolute residual `<= 1.421e-14`, consistent with float64 machine precision). Furthermore, in `WAGR_MSNs_LOFO.txt`, columns `CT`, `SA`, `MC`, and `IC` are string-identical in all 152 rows (`r(MSN, col) = 0.565244`, mean `0.067764`, SD `0.668730`), even though the separate single-feature files `WAGR_CT_DXvNV.txt`, `WAGR_SA_DXvNV.txt`, `WAGR_MC_DXvNV.txt`, and `WAGR_IC_DXvNV.txt` are distinct.

## Counterfactual Mechanism & Sensitivity Analysis

For `chk-sec26-karyotype-sum`, integer conservation implies one of the three karyotype counts in Sec26 undercounts the cohort by 10 participants (for example, `11 XXX + 33 XXY + 11 XXYY = 55`, or `21 XXX + 23 XXY + 11 XXYY = 55`), or the true subset size analyzed in the LCL-MRI PLS model was 45 rather than 55. Because individual-level LCL expression matrices are not included in the GitHub repository, external audit cannot determine which figure was passed to the PLS regression without access to the source table or cited reference 29 (Raznahan et al., 2018, closed access in Europe PMC).

For the ANOVA checks in Sec3, sensitivity testing across plausible residual degrees of freedom (`df2` from 864 to 900) leaves both p-values consistent with the reported rounded figures (`1.579e-06` to `1.599e-06` for `F = 6.323`; `1.917e-09` to `2.030e-09` for `F = 3.466`).

For the GitHub LOFO files, the three clean cohorts (`SCAx`, `SCAy`, `VELOC`) confirm that leaving one feature out of a 5-feature MSN does not yield a machine-precision affine copy of that feature's single-feature effect map. By contrast, substituting the single-feature `GM_DXvNV` vector for the leave-GM-out column in `Turner`, `Downs`, and `WAGR` reproduces the exact low correlations (`0.0996`, `0.3242`, `0.1720`) that drive `PolySyn_MSfeature_heatmap.R` to flag `GM` as the minimum-correlation ablation in those three syndromes.

## Falsification Checks & Alternative Explanations

1. Author Correction check: `PMC7672093` (published 2020) corrected `MAPK1` to `SLC7A4` in Results Sec4 and Sec6, updated Figures 1b and 2d, and replaced Supplementary Data 1 (del22q11.2 gene list). That correction does not address the Sec26 karyotype sum (`11 + 23 + 11 = 45` vs. `55`), the `WAGR_MSNs_LOFO.txt` duplicate columns, or the `LOFO_GM` affine identity in `Turner`, `Downs`, and `WAGR`.
2. Missing-category or exclusion search: Sec7 and Sec26 name only three extra-X karyotypes (`XXX`, `XXY`, `XXYY`) and describe no fourth group, ungenotyped subset, or post-hoc exclusion reconciling 45 with 55.
3. Unresolved cohort-count gap: Results Sec3 states 518 total scans (`N = 231` patients, `287` controls), whereas Methods Sec10 sums to 403 patients (`297 + 26 + 31 + 20 + 29`) and 293 controls (`165 + 42 + 23 + 36 + 27`), totaling 696 scans. Because `Supplementary Table 1` (`41467_2020_17051_MOESM1_ESM.docx`) returned HTTP 503 from Springer Nature and was unavailable for automated retrieval, that gap is not scored as a confirmed finding; matching or quality-control exclusions documented in Supplementary Table 1 could account for it.
4. ClinicalTrials.gov records: `NCT00001246` (NIMH umbrella observational protocol, started 1990-06-19, actual enrollment 4,276) and `NCT00758108` (NICHD WAGR observational protocol, started 2008-09-11, completed 2015-04-29, actual enrollment 197) are multi-study observational protocols rather than single-cohort randomized trials, so no `REGISTERED_ENDPOINT_DIVERGENCE` check is applied.
5. `VELOC_MSNs_LOFO.txt` nuance: `VELOC` shows a moderately high correlation (`r = +0.6166`) between `LOFO_GM` and `GM_DXvNV` without machine-precision affine equality (`max_abs_resid = 0.7975`), so only `Turner`, `Downs`, and `WAGR` show exact affine identity.

## Limitations & Scope of Verdict

This audit establishes `FINDING_CONFIRMED` strictly on the objective arithmetic mismatch verified by `verify_contingency` (`11 + 23 + 11 = 45` vs. `N = 55` in Sec26). The repository-level LOFO anomalies (`WAGR` duplicate columns and `Turner`/`Downs`/`WAGR` affine identity with `GM_DXvNV`) are reproducible from the pinned GitHub files in `repro.py` and reported descriptively without assigning them an ill-fitting kernel verdict code, because the local verification schema lacks a dedicated `PAPER_CODE_IMPLEMENTATION_DRIFT` handler. This report makes no claim regarding the biological conclusions of the core PLS transcriptomic enrichment analyses, which depend on large matrices (`gene_expression_n15043.csv`, 41.7 MB) and supplementary workbooks (`MOESM1` through `MOESM11`) not retrievable in full here.

## License & AI-Assistance Disclosure

This audit report, `source_snapshot.json`, `proof.json`, and `diagrams/mechanism.svg` are released under CC0-1.0. Reproduction code in `repro.py` is licensed under Apache-2.0. This audit was assisted by `antigravity-hourly` (automated drafting, XML parsing, deterministic kernel verification, and SVG generation). All quoted text, SHA-256 checksums, kernel outputs, and numerical computations were verified directly against canonical PubMed Central JATS XML and pinned public GitHub text files.
