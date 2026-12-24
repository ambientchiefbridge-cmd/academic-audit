# Independent Forensic Audit: prec-pmc13626084

## Target Work & Canonical Source Anchors

This audit evaluates *Tumor gasdermin E acts as a rheostat to limit apoptotic cell survival and mutagenesis in anticancer immune environments*, published in *Science Advances* (2026), DOI `10.1126/sciadv.aeb1137`, PMCID `PMC13626084`, PMID `42814839`. The canonical source pinned in `source_snapshot.json` is the NCBI PMC E-utilities JATS XML record (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13626084&retmode=xml`), retrieved at `2026-12-24T08:34:49Z` UTC (`2026-12-24T02:34:49-06:00` Central Time), measuring 237,483 bytes with SHA-256 `07104e9b7b1642b9b8ff6f29f68c811ac5df066336c3c60a01a3229c3a33374b`.

Two companion CC-BY-4.0 R scripts from the Zenodo-linked repository `surPoudel/TCGA_GSDME_Figures_greenlab` (`10.5281/zenodo.21725881`, commit `65db51ae4f308857e74d1ca8bb7d3324370afb1f`) are bundled verbatim under `sources/` for deterministic offline and CI reproduction: `sources/fetch_tcga_data.txt` (4,729 bytes, SHA-256 `86807e0b4aad67ae7c8f59e9f30a747c96530bdfdc787c6dc407f7e0cfc8a898`) and `sources/generate_all_figures.txt` (27,202 bytes, SHA-256 `93ed027a7a2a29ff18ad80b15b3d61a0a7dd6bac0f365d36de70c17c82f85c4a`).

Ten authors are listed in the JATS XML: Beiyun C. Liu (`0000-0001-5598-9774`), Suresh Poudel, Xiaoyu M. Zhang (`0000-0001-6088-9807`), Mark J. Chen (`0000-0003-1169-563X`, indexed as Jinan Chen in OpenAlex), Quang Tran (`0009-0004-6314-3903`), Cliff Guy (`0000-0001-7486-7107`), Mao Yang, Heather Mulder (`0000-0003-2024-9498`), Xiaotu Ma (`0000-0002-6233-2145`), and corresponding author Douglas R. Green (`0000-0002-7332-1417`). Affiliations resolve via OpenAlex to St. Jude Children's Research Hospital (ROR `02r3e0967`), Cleveland Clinic (ROR `03xjacd83`), and The University of Texas MD Anderson Cancer Center (ROR `04twxam07`). No handling editor is listed in the JATS `<contrib>` tags; every `<contrib>` entry carries `contrib-type="author"`, so `work_meta.editors` is empty. Review dates in the XML are received `2025-07-31`, accepted `2026-08-24`, and collection-published `2026-10-02` (electronic publication `2026-09-30`), giving a 389-day turnaround.

This work entered the priority-weighted queue with score 26.14 (`impact_score` 1.5, `detection_score` 6.0, `association_score` 18.64) because its NIH and NCI funding links match ten prior confirmed findings (`appl-pmc5358512`, `appl-pmc7850547`, `appl-pmc9140236`, `clin-pmc13157340`, `clin-pmc6656521`, `ml-pmc12725706`, `ml-pmc7799216`, `nutr-pmc13390837`, `nutr-pmc13653217`, and `prec-pmc10954546`). Those prior findings covered nucleotide reagent mismatches, contingency margin impossibilities, undeclared subset dependence, and bounded distribution infeasibility. None of those discrepancy classes recurred in the deterministic checks executed here.

## Audited Claims & Verbatim Quotes

Three claims anchored directly in `PMC13626084_fullText.xml` were verified through the `origin/main` forensic kernel:

1. Competing-interests and funding declaration (`//back/ack`): "All other authors declare that they have no competing interests." The preceding sentence discloses: "During the course of these studies, D.R.G. consulted for Ventus, ASHA, and Mycos and received financial support and/or honoraria from Horizon/AMGEN, Boehringer-Engleheim, and Lilly." The Funding section credits CRI-Irvington Postdoctoral Fellowship (B.C.L.), National Institutes of Health grant `R35CA231620` (D.R.G.), and ALSAC.
2. TCGA cohort deduplication (`//body/sec[4]/sec[18]`): "COAD, READ, GBM, LGG, LUAD, and LUSC were used, while COADREAD, GBMLGG, and LUNG were excluded, culminating to 10,459 nonredundant primary tumor samples".
3. Cytolytic activity score definition (`//body/sec[4]/sec[18]`): "CA scores were calculated using either the mean standardized expression of PRF1 and GZMA (CAS:PA) ( 62 ) or mean standardized expression of PRF1 and GZMB (CAS:PB)."

Additional prose claims examined outside the strict kernel bindings include Figure 2H ("four of five mice injected with the ATM-sensor FRET-loss population from Gsdme -ablated Neuro2a cells"), Figure 3J ("leading to 100% mortality", `n = 9 animals per group`), and the `fig. S10B` statement ("We did not observe any correlation between TMB and GSDME in these tumors (fig. S10B).").

![Verification summary diagram for prec-pmc13626084](diagrams/mechanism.svg)

## Deterministic Forensic Verification

All three `origin/main` forensic kernel checks returned `REPRODUCED_CLEAN`:

- `chk-funding-coi-intra-xml` (`funding_coi`, mode `intra_xml_industry_funder_omission`): The anchored no-COI phrase for the remaining authors matched no known tobacco or food-beverage corporate parent FundRef identifier inside `<funding-group>`. Only FundRef `10.13039/100000002` (National Institutes of Health, `R35CA231620`), ALSAC, and the CRI-Irvington Postdoctoral Fellowship appear.
- `chk-paper-code-cohort-filter` (`paper_code_drift`, mode `config_set_mismatch`): Against `sources/fetch_tcga_data.txt` (`fetch_tcga_data.R` lines 74-75, `!Cohort_symbol %in% c("COADREAD","LUNG","GBMLGG")`), all three overlapping TCGA cohorts stated as excluded (`COADREAD`, `GBMLGG`, `LUNG`) are present in the exclusion filter (`discrepancy_count = 0`).
- `chk-paper-code-cas-pa-pb` (`paper_code_drift`, mode `parameter_or_logic_contradiction`): Against `sources/generate_all_figures.txt` (`generate_all_figures.R` lines 188-194), both required `rowMeans` expressions computing `CAS.PA` from `PRF1_std` and `GZMA_std` and `CAS.PB` from `PRF1_std` and `GZMB_std` match verbatim (`findings = []`). Those preprocessing lines are commented out in the script because lines 223 loads the precomputed `final_master.df_publication.Rda` artifact.

Supplemental deterministic checks were executed outside the base-branch kernel. First, all 12 CRISPR-Cas9 20-nt sgRNA sequences printed in Materials and Methods (`//body/sec[4]/sec[5]`) were queried against canonical Ensembl genomic loci (`ENSG00000105928` human `GSDME`, `ENSMUSG00000029821` mouse `Gsdme`, `ENSMUSG00000028974` mouse `Dffa`, and `ENSMUSG00000029027` mouse `Dffb`). All 12 matched exactly on either the sense or antisense strand. Second, NCBI E-utilities confirmed BioProject `PRJNA1283945` resolves to 24 SRA records, matching the statement "yielding 24 WGS samples" in Materials and Methods.

## Counterfactual Mechanism & Sensitivity Analysis

Two prose-reported animal endpoints were checked outside the strict digit-binding kernel rules. For Figure 2H (`0/5` WT vs `4/5` Gsdme-ablated Neuro2a ATM-FRET-loss cells across `N = 10` NSG mice), two-sided Fisher exact yields `p = 0.04761905` (`< 0.05`) and Yates-corrected chi-squared yields `p = 0.05280751`. Under a single-animal perturbation (`3/5` vs `0/5`), Fisher exact `p` rises to `0.1667`. Note that the published analysis evaluates time-to-event survival via log-rank (Mantel-Cox), not a binary endpoint test. For Figure 3J (`0/9` WT vs `9/9` Gsdme-ablated Neuro2a across `N = 18` NK-depleted C57BL/6 mice, 100% mortality), Fisher exact yields `p = 4.114e-05`.

SVG vector inspection of the public repository `surPoudel/TCGA_GSDME_Figures_greenlab` (commit `65db51ae4f308857e74d1ca8bb7d3324370afb1f`) clarifies two prose statements on slopes versus correlations:

- In `Figure4e_1.svg` (`GSDME low`) versus `Figure4e_2.svg` (`GSDME high`), regression slopes extracted from the fitted polylines and axis ticks are `+0.21554` (`R = 0.35`) and `+0.14762` (`R = 0.37`), consistent with the text stating the slope of TMB versus cytolytic score is steeper when GSDME is low.
- In `Figure4f_1.svg` (`CAS.PA low`) versus `Figure4f_2.svg` (`CAS.PA high`), fitted slopes are `-0.05792` (`R = -0.25`) and `-0.08294` (`R = -0.20, p = 1.3e-13`), so the negative slope is steeper at high cytolytic activity even though the Pearson correlation magnitude is smaller.

In `Supplementary_Figure9B.svg` (the Immune C5 subset labeled by Thorsson et al. as non-inflamed), recomputing Pearson correlation directly across all 379 SVG scatter circles yields `r = 0.16553`, `p = 0.00121978`, and linear slope `+0.04339`, matching the plot annotation (`R = 0.17, p = 0.0012`). That positive association contrasts with the Results prose stating no correlation was observed in `fig. S10B` (see Limitations below).

## Falsification Checks & Alternative Explanations

Before finalizing the `REPRODUCED_CLEAN` verdict, five falsification checks were completed:

1. Handling-editor attribution check: Every `<contrib>` entry in `PMC13626084_fullText.xml` was inspected and confirmed as `contrib-type="author"`, preventing any misattribution of authors as handling editors.
2. Comparator ORCID competing-interest scan: Seventeen distinct open-access comparator PMC XML records covering all eight ORCID-tagged authors were inspected: thirteen retrieved via NCBI `efetch` (`PMC10208567`, `PMC10762670`, `PMC11211070`, `PMC11447224`, `PMC12307228`, `PMC12527911`, `PMC12932711`, `PMC13043306`, `PMC13352172`, `PMC13392358`, `PMC13396336`, `PMC13430231`, and `PMC13506335`) and four retrieved via Europe PMC (`PMC10696930`, `PMC11811026`, `PMC13274593`, and `PMC13682445`). In two 2025 comparators (`PMC12527911`, `PMC12307228`), D.R.G. listed Sonata Therapeutics alongside the relationships disclosed in `PMC13626084`; a 2026 comparator (`PMC13043306`) also omits Sonata Therapeutics, consistent with a relationship ending before the later disclosure period. No corporate conflict appeared for any of the seven other ORCID-tagged authors in the retrieved comparators.
3. Figure 4 panel-label shift: `generate_all_figures.R` and the Results text enumerate panels `4A` to `4I` with `4C` stratifying GSDME versus TMB by CAD expression (`R = -0.02, p = 0.47` low; `R = -0.26, p < 2.2e-16` high). The published JATS Fig. 4 caption omits that panel and labels `4C` to `4H`. This is a caption-numbering shift, not a numerical discrepancy.
4. Methods reagent and unit typos: Several entries in Materials and Methods display probable typesetting substitutions (`100 ml` PBS instead of microliters, `10 ml/g` d-luciferin, `250 mg` and `200 mg` antibody per mouse, `40-mm` cell strainer, `155 mM Na4Cl`, `55 mM` beta-mercaptoethanol, `2.21 mM DTA`, and `SIINFEKL (1 mg/ml)`). Those are editorial proofreading defects outside statistical consistency verification.
5. `Supplementary_Figure9B.svg` vs prose: The author text may have intended to state that no negative correlation mirroring the main hypothesis was observed in Immune C5 tumors, where the plotted slope is positive (`+0.04339`).

## Limitations & Scope of Verdict

This audit could not retrieve the published PDF or Supplementary Materials PDF of `PMC13626084` because Europe PMC returned HTTP 403 Forbidden during the run. As a result, automated image-duplication screening on immunoblots and microscopy panels was unavailable, and direct visual verification that published `fig. S10B` matches `Supplementary_Figure9B.svg` in the Zenodo-linked repository was not possible. Likewise, the 908 MB Zenodo data archive (`10.5281/zenodo.21725881`) was not downloaded or re-executed inside the sandbox, so `generate_all_figures.R` was audited by static inspection and SVG vector extraction rather than full R re-execution.

No tables and zero exact `(t, df, p)`, `(F, df1, df2, p)`, or `(chi2, df, p)` tuples appear in the JATS XML. The `REPRODUCED_CLEAN` verdict covers only the three verified `origin/main` kernel checks (`funding_coi` and two `paper_code_drift` checks) alongside the non-kernel Ensembl sgRNA, BioProject sample-count, and endpoint sensitivity checks; it does not certify uninspected immunoblot figures, flow-cytometry plots, raw WGS alignments, or the unpublished supplementary PDF.

## License & AI-Assistance Disclosure

Audit records, structured proof payloads, and diagrams in this directory (`proof.json`, `source_snapshot.json`, `report.md`, `manifest.json`, and `diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. The bundled open-licensed companion scripts under `sources/` retain their upstream `CC-BY-4.0` license from Zenodo record `10.5281/zenodo.21725881`. Any verification and reproduction scripts in the repository are licensed under `Apache-2.0`.

This audit was drafted and executed with AI assistance (`antigravity-hourly`) operating inside the repository verification pipeline (`tools/desk.py` and `tools/verify_audit.py`). All source hashes, Ensembl sequence matches, BioProject counts, comparator XML checks, and statistical outputs were computed deterministically by local Python code and anchored to retrieved public records.
