# Forensic Audit Report: psyc-pmc9729309

## Target Work & Canonical Source Anchors

This audit examines Ma et al. (2022), "Multiregional single-cell dissection of tumor and immune cells reveals stable lock-and-key features in liver cancer", published in Nature Communications (volume 13, article 7533; DOI 10.1038/s41467-022-35291-5; PMID 36476645; PMCID PMC9729309; OpenAlex W4311579386; catalog track `psych-behavior`). Verification anchors directly to the canonical NCBI PMC E-utilities JATS XML file for PMC9729309 (145,020 bytes; SHA-256 `d4c5c7897cb1974cd5f2b1120bdf61011a7db20a837af0195fbc895b4d34e343`), retrieved on 2026-12-11 at 07:00:23 CST (`2026-12-11T13:00:23Z`). All 17 contributors in the JATS `<contrib-group>` hold `contrib-type="author"`, and zero handling editors appear in the XML header (`editors = []`), while Methods notes peer review reports are hosted separately on the publisher site. Received (`2022-04-09`), accepted (`2022-11-25`), and epub (`2022-12-07`) metadata yield a 230-day editorial turnaround. Crossref (`update-to = null`), OpenAlex (`is_retracted = false`), and PubMed records list zero retractions, expressions of concern, or errata.

Prior association profiling in `priority_profile.json` links `psyc-pmc9729309` by journal (`Nature communications`) to one prior confirmed audit (`clin-pmc10984970`, which identified `CONTINGENCY_MARGIN_IMPOSSIBILITY`), and links four unclaimed catalog entries (`appl-pmc12701292`, `appl-pmc6152797`, `ml-pmc7615769`, `ml-pmc7935900`) by author name tokens. Author-string checks show those four unclaimed works stem from shared common-name tokens (`Limin Wang` / `Li-Min Wang`, `Sophia Heinrich` / `Stephanie Heinrich`) rather than the NCI/Mainz study authors. Because `clin-pmc10984970` flagged contingency count discrepancies in the same journal, this audit specifically tests every sample count, cohort partition, and cross-cohort total in PMC9729309 alongside deposited NCBI GEO single-cell records.

Six public NCBI Gene Expression Omnibus (GEO) files support offline sandboxed verification of the two single-cell cohorts:

- `data/GSE189903_series_matrix.txt.gz` (3,194 bytes; SHA-256 `df83cc3e3e9f38c426bd3be71e941b8e43223f1df7ddfbb16ddc92e3f4386729`)
- `data/GSE189903_Info.txt.gz` (571,931 bytes; SHA-256 `7b6680f61eb1110a36e59fa04f5b35853bdaf1e3ac060ec8b7480d5ef01742d9`)
- `data/GSE151530_Info.txt.gz` (330,527 bytes; SHA-256 `96a2cdff36b65490859543b246a3447724a35e223f8999dd04812f2983fe9c5f`)
- `data/GSE151530-GPL18573_series_matrix.txt.gz` (2,372 bytes; SHA-256 `813e72807f928a3e8d79b686dc498bc33d4834932b05b3bed1fa62a4d6e2e9bd`)
- `data/GSE151530-GPL20301_series_matrix.txt.gz` (2,840 bytes; SHA-256 `8706c49e72fb1c4a8b98f08e65d11b429edb3c71f6d88b8d3f3795817eb38c1e`)
- `data/GSE151530-GPL24676_series_matrix.txt.gz` (2,403 bytes; SHA-256 `ef92e0ac7246856a880930d4037d10984be5297812094807cc67dc7f60e29994`)

## Audited Claims & Verbatim Quotes

Six verifiable claims covering multiregional specimen retention, validation cohort patient counts, bulk and tissue microarray totals, quality-controlled single-cell census counts, and competing-interest metadata were anchored in `PMC9729309_fullText.xml`:

1. Multiregional sample collection and dropout (`//body/sec[4]/sec[1]/p[1]`): "Among them, three patients were diagnosed with iCCA and four were diagnosed with HCC. Tumor size for each patient can be found in Supplementary Table 1 . All patients received surgical resection. A total of five samples from the tumor core, tumor border, and adjacent non-tumor tissue were collected for each patient. Specifically, we collected three samples from the tumor core that were not adjacent, one sample from the tumor border, and one sample from the adjacent non-tumor tissue that was not locally close to the tumor. Each sample was measured about 5 mm diameter in size before single-cell library preparation. Sample collection was performed with written informed consent from patients. We removed one sample (T3) from patient 3C due to single-cell library failure and thus a total of 34 samples were included in this study."
2. NIH single-cell validation cohort size (`//body/sec[2]/sec[4]/p[1]`): "To determine if patient-specific tumor-immune interaction networks are biologically important and are associated with tumor aggressiveness, we extended our search for ligand-receptor interactions in additional 46 tumor samples from 25 HCC and 12 iCCA patients described recently 20 ."
3. Bulk transcriptomic validation cohorts (`//body/sec[4]/sec[11]/p[2]`): "To further evaluate the communication networks for patient stratification, we analyzed bulk transcriptomic data from three HCC cohorts including both tumor and paired non-tumor samples, i.e., LCI cohort (tumor, n = 239; non-tumor, n = 229), TCGA HCC cohort (tumor, n = 247, non-tumor, n = 48), and TIGER-LC HCC cohort (tumor, n = 56; non-tumor, n = 53)."
4. RNAscope multiplex fluorescent in situ hybridization tissue microarrays (`//body/sec[2]/sec[5]/p[1]`): "We determined their expression patterns in tissue microarrays consisting of paraffin blocks of both TIGER-LC cohort (HCC, n = 68) and LCI cohort (HCC, n = 190) using the RNAscope multiplex fluorescent in situ hybridization assay (Fig. 7b )."
5. Quality-controlled single-cell census (`//body/sec[4]/sec[4]/p[1]`): "A total of 112,506 cells passed this initial quality control, with an average of 1067 genes and 3359 unique UMIs detected per cell."
6. Competing interests disclosure (`//back/notes[@id='FPar2']`): "Competing interests The authors declare no competing interests."

![Deterministic forensic verification summary for psyc-pmc9729309](diagrams/mechanism.svg)

## Deterministic Forensic Verification

All six deterministic checks pass with verdict `REPRODUCED_CLEAN`:

- `chk-multiregion-sample-conservation`: Structuring the 3 iCCA patients (`15` planned regions: `14` included plus `1` dropped `3C` T3) and 4 HCC patients (`20` planned regions: `20` included plus `0` dropped) as `[[14, 1], [20, 0]]` preserves exact patient totals (`[15, 20]`), retained vs failed column sums (`[34, 1]`), and the 35-specimen design (`5` regions x `7` patients = `35`).
- `chk-nih-sc-patient-cohort-conservation`: Summing `25` HCC and `12` iCCA patients (`[[25], [12]]`) reproduces the stated 37-patient validation cohort cited in Introduction (`//body/sec[1]/p[4]`, "additional 37 HCC and iCCA patients") with zero margin error.
- `chk-bulk-542-cohort-conservation`: Summing LCI (`239` tumor, `229` non-tumor), TCGA HCC (`247` tumor, `48` non-tumor), and TIGER-LC HCC (`56` tumor, `53` non-tumor) as `[[239, 229], [247, 48], [56, 53]]` reproduces `542` HCC tumor samples (matching `//body/sec[1]/p[4]`, "bulk transcriptome profiles of 542 HCC samples from three independent cohorts") and `330` non-tumor samples.
- `chk-rnascope-tma-conservation`: Summing TIGER-LC (`68`) and LCI (`190`) HCC tissue microarrays as `[[68], [190]]` reproduces `258` HCC samples (matching `//body/sec[1]/p[4]`, "multiplexed fluorescence in situ hybridization-based profiles of 258 HCC samples from two cohorts").
- `chk-geo-sc-cohort-reexecution`: Offline sandboxed execution of `repro.py` across the six pinned GEO files verifies `GSE189903_series_matrix.txt.gz` (34 GSM records) and `GSE189903_Info.txt.gz` (`112,506` cells across `34` samples; sample `3CT3` absent; cell types: `87,534` T-cell, `8,632` TAM, `8,444` unclassified, `3,138` B-cell, `1,696` CAF, `1,574` Malignant cell, `1,488` TEC; `17` samples across `6` patients contain `>10` malignant cells while patient `2C` contains `0` malignant cells) as well as `GSE151530_Info.txt.gz` (`56,721` cells across `46` tumor samples [`32` H and `14` C] from `37` unique patients [`25` HCC and `12` iCCA]; `30` samples contain `>15` malignant cells).
- `chk-coi-nci-fundref-clean`: Intra-XML COI screening confirms all four `<funding-group>` records reference NIH National Cancer Institute intramural funds (`10.13039/100000054`; `Z01 BC 010876`, `Z01 BC 010313`, `ZIA BC 011870`, `Z01 BC 010877`), and Acknowledgements discloses non-commercial grants from the Volkswagen Foundation and Wilhelm-Sander Foundation (`2021.089.1`), with zero corporate-front FundRef identifiers omitted.

## Counterfactual Mechanism & Sensitivity Analysis

To check whether downstream sub-cohort sample sizes in the bulk validation series were consistent with upstream GEO releases rather than inflated beyond deposited counts, series matrices for both public microarray datasets were inspected during precheck:

- In `GSE76297_series_matrix.txt.gz` (TIGER-LC, 304 total GSMs), paired sample characteristics contain `61` Liver Tumor HCC arrays and `58` Liver Non-Tumor HCC arrays (`119` HCC GSMs plus `185` CCA GSMs). The analyzed survival cohorts (`56` HCC tumors and `53` non-tumors) lie strictly within the deposited `61` and `58` HCC samples (`5` patients lack survival follow-up). Meanwhile, the larger `68`-case TIGER-LC RNAscope TMA cohort uses formalin-fixed paraffin-embedded tissue cores beyond the frozen-tissue microarray subset.
- In `GSE14520_Extra_Supplement.txt.gz` (LCI, 488 arrays across GPL3921 and GPL571), Tissue Type counts contain `247` Tumor and `239` Non-Tumor arrays (`242` tumors with non-NA survival status). The paper's `239` LCI tumor and `229` LCI non-tumor subset lies strictly within deposited counts.

Because every numeric check in `PMC9729309_fullText.xml` reproduces identically without subset manipulation or rounding impossibility, counterfactual divergence testing yields zero defect signatures.

## Falsification Checks & Alternative Explanations

Three potential anomaly hypotheses were tested and eliminated before confirming `REPRODUCED_CLEAN`:

1. Appended T-cell count discrepancy hypothesis (`87,534` in `GSE189903_Info.txt.gz` vs `n = 61,561` in `Fig. 3e`): Cross-checking Methods (`//body/sec[4]/sec[8]/p[1]`) shows the authors explicitly filtered Louvain T-cell subclusters by `CD3D`, `CD3E`, and `CD3G` positivity and removed clusters with `<80%` triple-marker positivity, accounting for the reduction from `87,534` broad T-lineage cells to `61,561` purified T cells.
2. NIH single-cell sample vs patient count conflation hypothesis (`30` samples `> 15` malignant cells vs `46` samples from `37` patients in `Fig. 5a`): Inspection of `GSE151530_Info.txt.gz` confirms `32` H samples and `14` C samples come from `25` unique HCC patients and `12` unique iCCA patients (`H34a/b/c`, `H49a/b`, `H58a/b/c`, `H68a/b`, `H73a/b`, `C26a/b`, `C46a/b` represent multiregional or longitudinal biopsies), and Methods (`//body/sec[4]/sec[11]/p[1]`) explicitly selects one longitudinal tumor sample per patient exceeding 15 malignant cells.
3. Unprinted journal defect pattern check (`clin-pmc10984970` link): Unlike `clin-pmc10984970` in Nature Communications, `PMC9729309` contains zero JATS tables (`table_count = 0`) and every text-reported cohort sum and subtype subtotal satisfies exact additive conservation.

## Limitations & Scope of Verdict

Several publisher-hosted supplements referenced in `PMC9729309` (`Supplementary Information` containing `Supplementary Table 1`, `Supplementary Data 1`, and the figure-level `Source Data` Excel workbook) could not be fetched programmatically because `nature.com` returned a 3,036-byte automated verification gate page. Raw sequencing FASTQs (`phs003117.v1.p1`) are access-controlled in NCBI dbGaP. Numerical p-values plotted inside figures (Fig. 4f Student t-test; Fig. 5b, Fig. 6c, Fig. 7g log-rank tests; Fig. 7c Pearson coefficients) and per-cell UMI/gene averages requiring the `373 MB` sparse count matrix (`GSE189903_matrix.mtx.gz`, `mean 1,067` genes / `3,359` UMIs across `112,506` cells and `3,106` genes / `16,658` UMIs across malignant cells) were not re-computed in the lightweight offline bundle. Within the open-access JATS XML and all deposited cell-metadata and sample-matrix files (`GSE189903`, `GSE151530`, `GSE76297`, `GSE14520`), every audited quantitative claim and cohort count reproduces cleanly.

## License & AI-Assistance Disclosure

This audit report (`report.md`), proof specification (`proof.json`), source snapshot (`source_snapshot.json`), bundle manifest (`manifest.json`), and local vector graphic (`diagrams/mechanism.svg`) are released under CC0-1.0. Custom offline verification and sandboxed reproduction scripts (`repro.py`) are licensed under Apache-2.0. Unmodified GEO metadata archives in `data/` (`GSE189903`, `GSE151530`) remain publicly distributed by NCBI GEO as deposited by the original study authors. Audit execution and reporting were assisted by `antigravity-hourly`, with every quoted XPath anchor, SHA-256 digest, contingency margin check, and offline GEO census verified deterministically.
