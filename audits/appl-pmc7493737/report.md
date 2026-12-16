# Forensic Audit of Lednicky et al. (IJID 2020, PMC7493737)

## Target Work & Canonical Source Anchors

This audit evaluates Lednicky et al., "Viable SARS-CoV-2 in the air of a hospital room with COVID-19 patients" (International Journal of Infectious Diseases, published online 2020-09-16; DOI: 10.1016/j.ijid.2020.09.025; PMCID: PMC7493737; OpenAlex: W3087735045). All inspected canonical inputs are pinned by SHA-256 in source_snapshot.json:

- Full-text Europe PMC / NCBI JATS XML (`pmc_pmc7493737`, SHA-256 `231c78c06de7231dbf4ba2e849ee08602f98388ae3f75be2175968e9108e5c51`).
- Archival PMC Open Data PDF (`pdf_pmc7493737`, `PMC7493737.1.pdf`, 8 pages, SHA-256 `b674de1b3ac8d388d10a86d3aa88096f7014ca8721b3075c5b81108f99164f0e`).
- Supplement document `mmc1.docx` (`supp_mmc1_docx`), three PMC S3 figures (`fx1_lrg.jpg`, `gr1_lrg.jpg`, `gr2_lrg.jpg`), three NCBI nucleotide FASTA records (`MN996528.1`, `MT668716.1`, `MT670008.1`), NSF Award record `2030844`, and canonical OpenAlex snapshots for the target paper and cited works (`bib0120`, `bib0135`, `bib0175`).

Catalog association profiling (`priority_profile.json`) flagged 29 institutionally related catalog entries (`cluster:inst(29)`) and 6 clean funder links with zero `confirmed_links` (`prior_finding_contagion = 0.0`). Inspection of author metadata confirmed 19 contributors listed with `contrib-type="author"` and zero handling editors (`editors: []`). Crossref updates, PubPeer API queries, and browser inspection of preprint PubPeer URL `C1D8269557CE7F7B0145E99464673B` (404 Not Found) revealed no verified public errata, retractions, or PubPeer threads (`pubpeer.com/search` triggered a Turnstile challenge and was left un-bypassed).

## Audited Claims & Verbatim Quotes

In the Abstract (`abs0015`), the authors summarize airborne viable viral load estimates across sampled room air as: "Estimates of viable viral concentrations ranged from 6 to 74 TCID 50 units/L of air." In Results (`sec0060`), immediately preceding and citing Table 4 (`tbl0020`), the text states: "Estimates ranged from 2 to 74 TCID 50 units/L of air ( Table 4 )." Table 4 reports positive viable virus counts per liter of air as `74` (sample `1-1 BioSpot`), `18` (`1-3 BioSpot`), `27` (`2-1 VIVAS`), and `6` (`2-3 VIVAS`), with `0` reported for both HEPA-filtered control intervals (`1-2 BioSpot + HEPA` and `2-2 VIVA S+ HEPA`).

Additional quantitative claims audited from Table 1, Table 2, `sec0045` (`Eq. 1`), `sec0060` (genomic accessions), `sec0075` (Funding), `sec0080` (Declaration of interests), and `sec0085` (IRB202002102) include the `Led-N-F` / `Led-N-R` / `Led-N-Probe` N-gene rRT-qPCR assay, six air-sampling intervals against a five-point N-gene plasmid standard curve, complete and near-complete genomes `MT668716` (`UF-19`) and `MT670008` (`UF-20`) with clade B.1(GH) substitutions (`C241T`, `C3037T`, `A23403G`, `G25563T`), and grant `2030844`.

## Deterministic Forensic Verification

Kernel verification (`claim_consistency`, `mode="matched"`) comparing the anchored Abstract (`6` at `abs0015`) against the anchored Results statement (`2` at `sec0060`) confirms `CLAIM_CONSISTENCY_MISMATCH`: both passages summarize Table 4 viable concentrations in `TCID50 units/L of air` over the same four active air samplings, where the lowest positive measurement is `6 TCID50 units/L` (`2-3 VIVAS`) rather than `2`. No row in Table 4 carries a value of `2`.

Secondary quantitative and protocol inspection executed offline in `repro.py` and across supplemental files documented four non-headline observations while confirming all core virological, molecular, image, and grant controls:

- Standard curve and Table 2 scaling (`repro.py`): OLS regression across Table 2 `N-gene DNA control 1..5` reproduces Supplement Table 1 (`slope = -3.42300` vs `-3.42259`, `intercept = 47.81800` vs `47.81574`, `R^2 = 0.987619` vs `0.987475`, efficiency `95.95%` vs `95.96%`). Applying Supplement Eq. 1 and the `60 uL` elution scaling (`60/5 * 4 / 1440 = 1/30 L^-1`) reproduces Table 2 `GE/L air` for `1-1 BioSpot` (`94.00 -> 94`), `1-3 BioSpot` (`30.40 -> 30`), and `2-3 VIVAS` (`15.60 -> 16`), whereas `2-1 VIVAS` (`Cq = 37.42`, Eq. 1 `1.09E+03`, printed `1.15E+03 GE/25 uL`) gives `38.33 GE/L` (`36.33` from Eq. 1) rather than `44` printed in Table 2 and Table 4.
- Protocol and table formatting notes: Supplement `mmc1.docx` states `80 uL` elution volume in the qualitative detection section versus `60 uL` (`* 12`) in quantification, embeds an unresolved local Excel link path (`C:\Users\jlednicky\...\20200508_150215_CT042071_LED-N_airsamples_CJS - Standard Curve Results.csv`), and Table 2 marks `N-gene DNA control - 6` (`1.00E+01`) as `+` despite `Cq = -` (Eq. 1 predicts `Cq = 44.39` past the 44-cycle protocol). Table 4 truncates `2-1 VIVAS` `1.00E+04 * 4 / 1440 = 27.78` to `27` instead of rounding to `28`.
- Reagents, genomes, Cellosaurus, and images (`REPRODUCED_CLEAN`): Table 1 primers `Led-N-F` and `Led-N-R` match `MN996528.1` (`WIV04`) and `MT668716.1` (`UF-19`) at 100% identity (`127 bp` amplicon). Patient isolate `MT668716.1` (`29,860 bp`) is an exact contiguous substring of air-sample isolate `MT670008.1` (`29,894 bp`), and both carry `C241T`, `C3037T`, `A23403G`, and `G25563T`. Figure 2 microscopy quadrants (`gr2_lrg.jpg` A vs B, A vs D, C vs D) pass D4 SSIM/RANSAC screens (`SSIM 0.091 to 0.170`, `<= 3` inliers), `PMC7493737.1.pdf` shows 0 masking rectangles or anachronistic fonts, and all 30 extracted reference DOIs resolve without retractions (noting `bib0135` prints "transmission potential" where the published title says "contamination").
- Grants and disclosure context: NSF Award `2030844` (`REPRODUCED_CLEAN`) and NIH RePORTER record `1R43ES030649-01` (awarded to Aerosol Dynamics Inc., PI Arantzazu Eiguren Fernandez) verify stated funding. Eiguren-Fernandez discloses `Aerosol Dynamics Inc.` affiliation in the author list and Methods notes the authors' prototype VIVAS and commercial BioSpot-VIVAS BSS300P (Aerosol Devices Inc.), while the conflict statement reports no conflicts without listing related patents (`US9658139B2` assigned to Aerosol Dynamics Inc. and TSI Inc.; `US10859473B2` assigned to University of Florida Research Foundation Inc.).

![PMC7493737 forensic matrix](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Replacing `2` with the true Table 4 positive minimum of `6 TCID50 units/L` (`sec0060`) brings Results into agreement with the Abstract (`6 to 74 TCID50 units/L`) without affecting any hypothesis test, viral viability determination, or genomic identity claim. Similarly, recomputing `2-1 VIVAS` viral RNA abundance under Supplement scaling (`38.3` or `36.3 GE/L` instead of `44 GE/L`) preserves positive airborne detection (`16` to `94` vs `16` to `94 GE/L`) and narrows its apparent specific infectivity ratio modestly while leaving qualitative isolation of infectious SARS-CoV-2 (`6 to 74 TCID50 units/L`) intact.

## Falsification Checks & Alternative Explanations

We checked two alternative explanations for the `2` vs `6` range difference in `sec0060`. First, if negative HEPA-filtered controls (`1-2` and `2-2`) were included, the minimum in Table 4 is `0`, not `2`. Second, converting `2.15E+03 TCID50/100 uL` (`2-3 VIVAS`) via the Supplement concentrate factor (`4 / 1440`) gives `5.97` (`6`), excluding intermediate calculation differences. Inspection of the August 4, 2020 medRxiv preprint (`10.1101/2020.08.03.20167395v1`) shows the same `6 to 74` (Findings) versus `2 to 74` (Results) mismatch carried into final publication, indicating an inherited numerical transcription error (`2` likely echoed from `2-3 VIVAS` or `2.15E+03`).

## Limitations & Scope of Verdict

This audit relies on deposited JATS XML, archival PDF, supplementary `mmc1.docx`, PMC S3 image files, NCBI GenBank FASTA entries, NSF Award API, and OpenAlex records. Raw RT-qPCR amplification curves, TCID50 endpoint plate dilutions, and laboratory notebooks were not deposited publicly. Clinical trial registry verification was marked `untested` in `examination_inventory` because `nct_ids` is empty for this observational environmental study. Consigliere MCP (`log_evidence`) was inactive in this session, so local audit evidence was recorded in the repository sidecar log (`runs.jsonl`).

## Licensing & Provenance

This audit bundle was produced autonomously using `antigravity-hourly` (started 2026-12-16 01:58:31 CST; bundle finalized 2026-12-16 02:24 CST). Structured proof data, narrative report, and diagrams (`proof.json`, `source_snapshot.json`, `report.md`, `diagrams/mechanism.svg`, `manifest.json`) are dedicated under CC0-1.0, and verification code (`repro.py`) is licensed under Apache-2.0.
