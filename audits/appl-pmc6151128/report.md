# Verification Audit Report: appl-pmc6151128

## Target Work & Canonical Source Anchors

This report audits "Required growth facilitators propel axon regeneration across complete spinal cord injury" by Mark A. Anderson et al. (2018), published in Nature (DOI `10.1038/s41586-018-0467-6`, PMCID `PMC6151128`, PMID `30158698`, OpenAlex `W2889283495`). The canonical text source is the PubMed Central NIHMS full-text JATS XML retrieved on `2026-12-12` (122,306 bytes, SHA-256 `1ebe973c8cc3538a82ef071d5e51c2677d1b34889502e268dc8f7b151f7ba8ae`). Computational RNA-Seq verification also draws on the public NCBI Gene Expression Omnibus series `GSE111529` (`GSE111529_series_matrix.txt.gz`, `GSE111529_Complete_geneList_EdgeR_HA.csv.gz`, and `GSE111529_Complete_geneList_EdgeR_FT.csv.gz`).

Crossref metadata queried on `2026-12-12` shows `update-to: []`, `updated-by: []`, and three Peer Review relation links (`has-review`), confirming zero corrections, errata, or retractions, and OpenAlex records `is_retracted: false`. All 18 `<contrib>` entries in the JATS XML carry `contrib-type="author"`, leaving `work_meta.editors` empty (`[]`). In `priority_profile.json`, `confirmed_links` is empty; `clean_links` lists two prior `Nature` audits (`prec-pmc7111210` and `psyc-pmc8494642`), and `related_work_ids` lists two unaudited catalog neighbors sharing an author (`prec-pmc6062473`, `psyc-pmc8418871`).

![Verification architecture for NHST ANOVA, t-test, and GSE111529 RNA-Seq checks in appl-pmc6151128](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

All eight deterministic checks verify claims anchored verbatim inside `PMC6151128_fullText.xml`:

```text
Extended Data Figure 3d (.//fig[@id='F7']):
(ns not significant versus SCI-only, # P <0.01 versus SCI-only and ns versus each other, ** P <0.01, *** P <0.001 versus all other groups, one-way ANOVA/Bonferroni, F (12, 57) = 22.3).

Extended Data Figure 5a (.//fig[@id='F9']):
Graphs show quantification of fibronectin or collagen and dot blots (mean±SEM of density, n = 4 mice per group).). (ns non-significant, * P <0.01, one-way ANOVA/Bonferroni, F (3, 12) = 13.0 for Fibronectin dot blot and F (3, 12) = 10.2 for Collagen dot blot).

Extended Data Figure 9b (.//fig[@id='F13']):
Bottom, total laminin in rats summarized as mean±SEM area under the curve as calculated from graph above. (ns non-significant, ** P <0.005, one-way ANOVA/Bonferroni, F (2, 9) = 15.04).

Figure 2e (.//fig[@id='F2']):
IHC images (d) and graphs of mean±SEM axon contact with laminin (e) (*** P <0.0001; Student’s two-tailed t-test, t (9)=107.4),

Extended Data Figure 7b (.//fig[@id='F11']):
Relative to SCI-only, over 900 astrocyte genes and over 300 non-astrocyte genes were significantly up- or down-regulated in mice with 12 days of growth factor treatment, which were not significantly altered by treatment with empty depots.

Competing Interests (.//back/fn-group/fn):
Author information The authors declare no competing financial interests.
```

Methods passages specify one-way ANOVA with `df1 = k - 1` and `df2 = n - k`, two-tailed Student's t-tests (`GraphPad Prism 7.0c`), Bioconductor `EdgeR` (`3.20.1`) differential expression after removing genes below `5 counts for at least two samples`, and exclusion of three low-RIN (`< 5.7`) astrocyte samples alongside zero exclusions for non-astrocyte samples.

## Deterministic Forensic Verification

Every verifiable statistical test and RNA-Seq differential expression count reproduces cleanly (`overall_verdict: REPRODUCED_CLEAN`, eight checks passing across NHST, sandboxed dataset re-execution, and competing-interest metadata):

1. Extended Data Figure 3d (`chk-extfig3d-anova-f-clean`, `nhst`): One-way ANOVA `F(12, 57) = 22.3` corresponds to `13` experimental groups and `N = 70` mice (`df1 = 12`, `df2 = 57`), yielding exact `P = 1.62e-17` and matching `P < 0.001`.

2. Extended Data Figure 5a Fibronectin (`chk-extfig5a-fibronectin-f-clean`, `nhst`): One-way ANOVA `F(3, 12) = 13.0` with `n = 4` mice across `4` groups (`N = 16`) yields exact `P = 0.000445`, consistent with `P < 0.01`.

3. Extended Data Figure 5a Collagen (`chk-extfig5a-collagen-f-clean`, `nhst`): One-way ANOVA `F(3, 12) = 10.2` on the same `4 x 4` design yields exact `P = 0.001276`, consistent with `P < 0.01`.

4. Extended Data Figure 9b (`chk-extfig9b-rat-laminin-f-clean`, `nhst`): Rat total laminin AUC one-way ANOVA `F(2, 9) = 15.04` with `n = 4` rats across `3` groups (`N = 12`) yields exact `P = 0.001350`, consistent with `P < 0.005`.

5. Figure 2e (`chk-fig2e-laminin-contact-t-clean`, `nhst`): Two-tailed Student's t-test `t(9) = 107.4` (`N = 11` mice across two groups) yields exact `P = 3.92e-15`, consistent with `P < 0.0001`.

6. Astrocyte RNA-Seq differential expression (`chk-gse111529-ha-edger-reexec`, `reexecution_sandbox`): Sandboxed re-analysis of all `10,389` transcripts in `data/gse111529_edger_ha.csv` across `10` HA samples (`3` GF, `3` empty, `4` SCI-only) reproduces Benjamini-Hochberg `FDR` from `PValue` across all three contrasts to within `1.13e-7`, confirms zero violations of the `>= 5` reads in `>= 2` samples filter, and finds `907` transcripts (`420` up-regulated, `487` down-regulated) with `FDR < 0.1` for growth-factor hydrogel versus SCI-only that remain non-significant (`FDR >= 0.1`) under empty hydrogel versus SCI-only, matching `"over 900 astrocyte genes"`.

7. Non-astrocyte RNA-Seq differential expression (`chk-gse111529-ft-edger-reexec`, `reexecution_sandbox`): Sandboxed re-analysis of all `5,001` transcripts in `data/gse111529_edger_ft.csv` across all `13` flow-through samples (`5` GF, `4` empty, `4` SCI-only) reproduces Benjamini-Hochberg `FDR` to within `1.90e-7`, confirms zero filter violations, and finds `310` transcripts (`30` up-regulated, `280` down-regulated) with `FDR < 0.1` exclusively in growth-factor hydrogel versus SCI-only, matching `"over 300 non-astrocyte genes"`.

8. Competing-interest and FundRef audit (`chk-coi-fundref-clean`, `funding_coi`): Confirms zero commercial-front FundRef identifiers; Acknowledgements credit NIH, ERC, SNSF, Adelson Medical Foundation, IRP, ALARME, Association Song Taaba, Craig H. Neilsen Foundation, Paralyzed Veterans Foundation of America, and Wings for Life.

## Counterfactual Mechanism & Sensitivity Analysis

Two structural details in `GSE111529` warrant quantitative verification. First, the EdgeR spreadsheet column headers name the growth-factor hydrogel condition `WT_SCI_BDNF_NT3Gel`, whereas `data/gse111529_samples.csv` (from `GSE111529_series_matrix.txt.gz`) explicitly records animal IDs `1645, 1685, 1687, 1729, 1732` under `condition: SCI + hydrogel +growth factors` and the GEO series title specifies `"hydrogel depot containing FGF+EGF"`. That naming difference reflects a reused script label, not a mismatch in experimental samples. Second, GEO lists `13` flow-through samples alongside `10` HA samples (`23` total GSMs) because `1645HA`, `1729HA`, and `1683HA` were removed as low-RIN outliers, matching Methods' exact statement that three astrocyte samples and zero non-astrocyte samples were excluded. Sensitivity checks show that counting total `FDR < 0.1` transcripts without excluding empty-gel hits gives `1,059` HA and `659` FT transcripts, whereas subtracting empty-gel overlaps yields the published counts (`907` and `310`).

## Falsification Checks & Alternative Explanations

We evaluated four potential anomalies before accepting `REPRODUCED_CLEAN`: (1) Sample size notation in Extended Data Figure 7: the legend states `n = 3 mice per group` while GEO holds `n = 3, 3, 4` (HA) and `n = 5, 4, 4` (FT). Because Methods explicitly reports excluding three low-RIN HA samples (`1645HA`, `1729HA`, `1683HA`) and zero FT samples, every group retains at least `n = 3`, and the deposited EdgeR contrasts use all `10` HA and `13` FT samples. (2) Low read counts in `FT`: total RefSeq-assigned HTSeq counts in treated FT libraries (`19,607` to `145,365`) are lower than in HA or `9596-9935` control FT libraries (`2.2M` to `5.4M`), explaining TMM normalization and filtering of `FT` down to `5,001` genes versus `10,389` in `HA`. (3) RNA integrity variance: Methods prints `"average RIN = 7.9 + 1.4"` (ASCII `+` for `+-`), which passes basic continuous-scale plausibility across `23` libraries. (4) Contemporaneous author COI: Europe PMC records from 2018 (`PMC6268129`, `PMC6070513`) list Gregoire Courtine's equity in GTX Medical for bioelectronic electrical spinal cord stimulation, a separate modality from biological AAV/hydrogel axon regeneration studied in `PMC6151128`.

## Limitations & Scope of Verdict

Direct download attempts against PMC supplemental binary endpoints returned automated reCAPTCHA gates, and Nature HTML returned an interstitial page without accessible Springer ESM links under automated headers. Accordingly, pixel-level image forensics on `Extended Data Figures 1-9` and `Supplementary Figure 1` dot blots, as well as the proprietary GraphPad individual-animal source spreadsheets mentioned in Data Availability, could not be audited here. The `REPRODUCED_CLEAN` verdict covers all five ANOVA/t-test tuples in the canonical JATS XML, competing-interest metadata, and full transcript-level EdgeR verification on `GSE111529`.

## License & AI-Assistance Disclosure

The audit record (`proof.json`, `source_snapshot.json`, `report.md`, `manifest.json`), RFC 3161 timestamp metadata, extracted `data/*.csv` summaries, and `diagrams/mechanism.svg` are dedicated to the public domain under `CC0-1.0`. The reproduction script (`repro.py`) and repository verification tools are licensed under `Apache-2.0`. This audit was produced with AI assistance (`antigravity-hourly`) and verified deterministically via `tools/verify_audit.py` on `2026-12-12` (America/Chicago).
