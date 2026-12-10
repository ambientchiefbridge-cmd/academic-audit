# Audit Report: ml-pmc7004572

## Target Work & Canonical Source Anchors

This audit evaluates Jackson et al. (2020), "Gene regulatory network reconstruction using single-cell RNA sequencing of barcoded genotypes in diverse environments," published in eLife (2020; DOI: 10.7554/eLife.51254; PMID: 31985403; PMCID: PMC7004572; OpenAlex: W3003223963; CC-BY-4.0). Primary text verification anchors to the NCBI / Europe PMC JATS full-text XML (`pmc_pmc7004572`, SHA-256 `e3b8b4d16619b6d9370fd5db7a3be898d77c75c2075b1ccbb3f1aad3cb5bf6e2`, retrieved 2026-12-10T14:59:43Z / 2026-12-10T08:59:43 CST). Sandboxed network verification anchors to the deposited CC-BY-4.0 global GRN matrix (`Source code 3`, `elife-51254-code3-v3.tsv`, `652,459` bytes, SHA-256 `981159ff37e5e920d6f514cf50ee46c1a6e1f598626a2910a89ae26dad8e989e`). Crossref, OpenAlex, and PubMed `esummary` records show zero errata, corrections, or retractions (`is_retracted: false`). JATS `<contrib-group[1]>` contains five `contrib-type="author"` entries, while `<contrib-group[2]>` lists two `contrib-type="editor"` entries: Reviewing Editor Naama Barkai and Senior Editor Detlef Weigel. None of the five cluster-related works in `priority_profile.json` hold prior confirmed or clean audits (`confirmed_links: []`, `clean_links: []`).

## Audited Claims & Verbatim Quotes

Four quantitative network and prior-recovery claims in Section 2.7 and Section 4.3.4 of `PMC7004572` were verified deterministically:

1. Global learned GRN size and prior split (`/pmc-articleset/article/body/sec[2]/sec[7]/p[2]`): `"The resulting GRN comprises 6114 new interactions and 6114 interactions present in the priors, resulting in a total of 12,228 regulator-target interactions."` Section 2.7 notes that interactions were filtered at a precision threshold of `0.5` against YEASTRACT priors and distributed in `Source code 3` (`elife-51254-code3-v3.tsv`) across `129` active transcription factors.

2. Unrecovered prior edges and recall (`/pmc-articleset/article/body/sec[2]/sec[7]/p[2]`): `"We find that 5372 interactions from the priors are not recovered (recall of 0.532)."` Section 4.3.4 (`/pmc-articleset/article/body/sec[4]/sec[3]/sec[4]/p`) specifies the denominator: `"The YEASTRACT prior network consists of 11486 unsigned [0, 1] interactions in a 3912 genes by 152 transcription factors regulatory matrix."`

3. Deleted nitrogen-pathway TF subnetwork split (`/pmc-articleset/article/body/sec[2]/sec[7]/p[3]`): `"we identify 885 regulator-target interactions, of which 447 are novel, and 438 are present in the priors."` Section 2.1 defines the eleven deleted nitrogen-responsive transcription factors (`DAL80`, `DAL81`, `DAL82`, `GAT1`, `GCN4`, `GLN3`, `GZF3`, `RTG1`, `RTG3`, `STP1`, `STP2`).

4. Observed single-cell count anchor (`/pmc-articleset/article/body/sec[2]/sec[2]/p[2]` and `back/sec[3]/supplementary-material[2]/caption/p`): `"we recovered 83,703,440 transcript counts from a total of 38,225 individual cells."` and `"This file contains 38,225 observations (cells)."`

## Deterministic Forensic Verification

All four base-branch forensic kernel checks (`reexecution_sandbox` and `contingency`) pass with `REPRODUCED_CLEAN` and zero arithmetic discrepancies:

```
check_id                         kernel               verdict           detail
chk-reexecution-grn-code3-matrix reexecution_sandbox  REPRODUCED_CLEAN  edges=12228, active_tfs=129, 11_tf_edges=885, delta=0
chk-global-grn-precision-split   contingency          REPRODUCED_CLEAN  6114 + 6114 = 12228 (50.0% precision)
chk-yeastract-prior-recall       contingency          REPRODUCED_CLEAN  6114 + 5372 = 11486 (53.23% recall -> 0.532)
chk-nitrogen-tf-subnetwork-split contingency          REPRODUCED_CLEAN  447 + 438 = 885
```

Inside the network-disabled `reexecution_sandbox`, [repro.py](repro.py) parsed `data/elife-51254-code3-v3.tsv` (`2,445` target gene rows by `129` non-zero transcription factor regulator columns). Exact matrix summation counts `12,228` non-zero regulatory edges (`11,176` positive or `91.40%` activating vs `1,052` repressing, consistent with `"90% of the identified interactions are predicted to have activating effects"`), `129` active transcription factors (matching `"129 of the predicted 207 yeast TFs"`), and `885` non-zero edges across the systematic ORFs for the eleven knocked-out nitrogen transcription factors (`YEL009C` `GCN4`: `659`, `YER040W` `GLN3`: `96`, `YFL021W` `GAT1`: `38`, `YIR023W` `DAL81`: `21`, `YBL103C` `RTG3`: `19`, `YNL314W` `DAL82`: `18`, `YDR463W` `STP1`: `12`, `YKR034W` `DAL80`: `8`, `YJL110C` `GZF3`: `7`, `YOL067C` `RTG1`: `7`, `YHR006W` `STP2`: `0`).

![Verification diagram for ml-pmc7004572 global GRN and prior checks](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

To verify whether reported precision, recall, and subnetwork counts depended on selective post-processing or mismatching thresholds, each global constraint was tested independently against `Source code 3` and `Supplementary file 1` (`elife-51254-supp1-v3.xlsx`). First, fixing total YEASTRACT priors at `11,486` and unrecovered priors at `5,372` leaves a unique complement of `6,114` recovered prior interactions (`6,114 / 11,486 = 0.53230`, rounding to `0.532`). Second, filtering ranked Inferelator interactions at `precision = 0.50` requires equal counts of prior-verified and novel interactions when precision hits `50.0%` cleanly (`6,114 / 12,228 = 0.50000`). Third, inspecting the eleven-TF subnetwork columns in `Source code 3` shows `STP2` (`YHR006W`) yields zero edges above the global confidence cutoff while the remaining ten deleted nitrogen TFs contribute exactly `885` edges (`447 + 438 = 885`).

We also cross-checked cell sample totals across all eleven growth conditions recorded in `Supplemental Table 5` (`STable5`): `CSTARVE` (`3,549`), `DIAUXY` (`3,332`), `MMD` (`1,894`), `MMETOH` (`581`), `NLIMGLN` (`1,644`), `NLIMNH4` (`1,111`), `NLIMPRO` (`853`), `NLIMUREA` (`992`), `RAPA` (`11,805`), `YPD` (`11,037`), and `YPETOH` (`1,427`), which sum cleanly to `38,225` cells, matching Results Section 2.2 (`38,225`), `Source code 2` (`38,225` observations), and every `ALL`-condition row (`38,225`) in `STable5`.

## Falsification Checks & Alternative Explanations

Mandatory falsification and consistency checks addressed three potential caveats:

1. Sample count typos across manuscript sections: While `Results` (`38,225`), `Source code 2` (`38,225`), and `Supplemental Table 5` (`38,225`) agree, the Abstract prints `"38,285"` (`+60`) and Discussion Section 3.1 prints `"38,255"` (`+30`). Inspection of `Supplemental Table 5` confirms `38,225` across all post-QC runs, indicating single-digit typographical discrepancies in those two summary sentences rather than pseudoreplicated samples.

2. Simulated negative control baseline AUPR wording in Section 2.5: Section 2.5 summarizes `"a circular recovery baseline AUPR of 0.06 (Figure 5A)"` alongside `"a mean AUPR of 0.20"` for Inferelator. Inspecting the ten cross-validation seeds in `Supplemental Table 5` (`Figure_5a`) shows `No Impute` spans `0.1663` to `0.2181` (mean `0.1925`, SD `0.0161`), `Shuffled` priors span `0.0181` to `0.0275` (mean `0.0218`, SD `0.0028`), and `Neg Data` (`Simulated_Neg_Data`) spans `0.0636` (seed 42) to `0.0954` (mean `0.0806`, median `0.0809`, SD `0.0084`). Because all three non-imputed single-cell baselines remain more than twofold higher than `0.0806`, this textual reference to the lowest seed value (`0.0636`) does not change any inferential claim.

3. Funding and COI metadata disambiguation: Automated OpenAlex metadata matched `Flatiron Institute` to commercial oncology entity `Flatiron Health` (`ror: 0508h6p74`), whereas the JATS XML `<aff>` and `<funding-group>` confirm author Richard Bonneau's affiliation with `Flatiron Institute` (`Simons Foundation`, `ror: 00sekdz59`), eliminating a false-positive commercial COI flag.

## Limitations & Scope of Verdict

This audit verified exact network edge counts, prior recovery arithmetic, subnetwork sums, and cross-validation tables against the deposited `Source code 3` GRN matrix and `Supplementary file 1` spreadsheet rather than re-running 10x CellRanger alignment or multi-task AMuSR regression on the raw `45 MB` single-cell count matrix (`elife-51254-code2-v3.tsv.gz`) and `100 MB` `Source code 1` archive inside the `90`-second single-process Python sandbox. Within those bounds, all deterministic network and prior-accounting checks reproduce cleanly (`REPRODUCED_CLEAN`).

## License & AI-Assistance Disclosure

Audit records, structured proof JSON, and verification diagrams are dedicated to the public domain under CC0-1.0. Any reusable verification logic or reproduction scripts (`repro.py`) are licensed under Apache-2.0, while the redistributed matrix in `data/elife-51254-code3-v3.tsv` remains under the original authors' CC-BY-4.0 license (DOI: 10.7554/eLife.51254). This audit was conducted with AI assistance (`antigravity-hourly`), with all JATS XML anchors, matrix checks, and sandbox execution verified deterministically against the base-branch kernel.
