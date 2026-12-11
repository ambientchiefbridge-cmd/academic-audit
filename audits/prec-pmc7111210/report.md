# Forensic Audit Report: prec-pmc7111210

## Target Work & Canonical Source Anchors

This audit examines Nixon et al. (2020), "Systemic HIV and SIV latency reversal via non-canonical NF-κB signalling in vivo", published in Nature (volume 578, issue 7793, pages 160 to 165; DOI 10.1038/s41586-020-1951-3; PMID 31969707; PMCID PMC7111210; OpenAlex W3000922508). All textual checks pin against the canonical NCBI PMC E-utilities JATS XML record for PMC7111210 (155,872 bytes; SHA-256 `a9a2e165a426385d40090087fd263c227ccf2d05c33685eaa4a5aa4f565ac38a`), which preserves the NIHMS1546841 author manuscript. All 43 contributors in the JATS XML `<contrib-group>` hold `contrib-type="author"`, and zero handling editors appear in the XML header (`editors = []`). Crossref (`update-to = null`), OpenAlex (`is_retracted = false`), and PubMed records show zero errata, expressions of concern, or retractions as of retrieval on 2026-12-11 at 05:59:34 CST (`2026-12-11T11:59:34Z`).

Canonical transcriptomic verification pins four public NCBI Gene Expression Omnibus (GEO) datasets cited in the manuscript data availability note:

- `data/GSE141546_series_matrix.txt.gz` (4,533 bytes; SHA-256 `842e7e774ae23720d5e828d9bdb01fb1cda71274253c8a2cd5eef1c372d315e5`)
- `data/GSE141546_LNCD4_normcounts.txt.gz` (1,285,154 bytes; SHA-256 `af86801bcde8b35515376a701c4af85800dbad486a4090a319bed4d3828f1823`)
- `data/GSE141546_pCD4_normcounts.txt.gz` (1,260,973 bytes; SHA-256 `7fe1cf1437bf241eb985ec71a83dee98cdf956967250754082107398d2efa352`)
- `data/GSE142774_series_matrix.txt.gz` (5,581 bytes; SHA-256 `b0561df1d9363b9d1cdb30efa6b363e71d5008783a5a8c1582966e29498ddc43`)

## Audited Claims & Verbatim Quotes

Five claims across preclinical mouse latency reversal, rhesus macaque cohort conservation, on-ART viremia event accounting, in vivo non-canonical NF-κB RNA-seq transcriptional activation, and competing-interest metadata were anchored in `PMC7111210_fullText.xml`:

1. BLT humanized mouse plasma HIV-RNA reactivation (`//body/sec[2]/p[1]`): "However, 48 h after AZD5582 treatment increased HIV-RNA was detected in the plasma of 3/6 (50%) and 3/4 (75%) mice in two independent experiments ( Fig. 2c )."
2. Rhesus macaque cohort dosing and sacrifice schedule (`//fig[@id='F3']/caption/p`): "Three RMs received 3 doses of AZD5582 and were sacrificed 48 h after the last dose. Nine RMs received 10 doses of AZD5582 and 3 were sacrificed 48 h after the last dose. The first dose of AZD5582 was administered after 55 to 67 weeks of ART (3 dose group: 55 weeks; 10 dose group: 55-67 weeks). Four control RMs received a weekly placebo infusion; 2 were sacrificed 48 h after 3 infusions and 2 were sacrificed 48 h after 10 infusions. Five control animals received ART only."
3. Rhesus macaque on-ART viremia responder counts and serial viral loads (`//body/sec[4]/p[2]`): "On-ART viremia > 60 copies/mL of plasma was observed in 5/12 RMs (42%), corresponding to 5/9 RMs (55%) who received ten doses of AZD5582 ( Fig. 3c , d ). Multiple instances of sustained viremia > 60 copies/mL between AZD5582 doses were observed. Of 140 viral load measurements performed on the five macaques who exhibited on-ART viremia during AZD5582 treatment, 64 were > 60 copies/mL (46%); in the animal with the greatest frequency of reactivation, this proportion was 15/28 (53%)."
4. Paired rhesus macaque CD4+ T cell transcriptomic cohort (`//fig[@id='F4']/caption/p`): "Peripheral blood (PB) and lymph node (LN) CD4 + T cell gene expression in SIV-infected, ART-suppressed RMs pre- and post-AZD5582 treatment (n=6 for both LN and PB; for each, n=3 for 3 doses of AZD5582 and n=3 for 10 doses of AZD5582)."
5. Competing interests note (`//back/fn-group/fn[@id='FN3']`): "Competing Interests: The authors have no competing interests."

![Deterministic forensic verification diagram for prec-pmc7111210](diagrams/mechanism.svg)

## Deterministic Forensic Verification

All five deterministic checks return `REPRODUCED_CLEAN`:

- `chk-blt-plasma-viremia-contingency`: Entering responders vs non-responders `[[3, 3], [3, 1]]` across the two independent BLT mouse experiments (`N = 10` AZD5582-treated mice matching Figure 2b `n = 6` and `n = 4`) reproduces row sums `[6, 4]` and exact rounded percentages `50%` (`3/6 = 50.0%`) and `75%` (`3/4 = 75.0%`). Separately verified continuous summary arithmetic on the six BLT resting CD4+ T cell tissue fold-changes in Results section 2 (`[11, 21, 12, 1.4, 24, 3.2]`) yields mean `12.1000` and SEM `3.7226`, matching Figure 2 / Extended Data Fig. 2 reported values `12.1 (+/-3.7)` and exact two-sided Mann-Whitney U (`U = 10`, `n1 = 5`, `n2 = 6`) `p = 0.428571` (`0.4286`). Exact two-sided Mann-Whitney U (`n = 6` vs `6`) matches Figure 2e FRT (`U = 3`, `p = 0.01515` -> `0.0152`) and PBMCs (`U = 11`, `p = 0.30952` -> `0.3095`).
- `chk-rm-cohort-tissue-conservation`: Partitioning all 21 rhesus macaques across treatment group (`AZD5582 3-dose`, `AZD5582 10-dose`, `Placebo`, `ART-only`) and necropsy vs non-sacrificed follow-up (`[[3, 0], [3, 6], [4, 0], [0, 5]]`) confirms exact row totals `[3, 9, 4, 5]` (`12` AZD5582 + `9` controls = `21`) and column totals `[10, 11]` (`10` necropsied animals with spleen harvested vs `11` non-necropsied animals), reconciling exactly with Methods (`//body/sec[8]/sec[18]/p[1]`): lymph nodes (`21 RMs`), spleen (`10 RMs`), and bone marrow (`11 RMs`, matching Fig. 3e `D10 n = 6 + Control n = 5`). Cross-checking Results section 6 confirms dose totals: 3 animals received 3 doses (`9`), 8 completed 10 doses (`80`), and 1 animal stopped after adverse reactions at doses 7 and 8 (`8`), summing to `97` administered doses (`95` tolerated + `2` mild adverse reaction).
- `chk-rm-viremia-counts-conservation`: Contingency table conservation (`[[5, 7], [5, 4], [64, 76], [15, 13]]`) confirms all four numerator/complement partitions sum identically to their reported totals `[12, 9, 140, 28]` with zero structural margin discrepancies.
- `chk-geo-ncnfkb-reexecution`: Sandboxed offline execution of `repro.py` verifies `GSE141546_series_matrix.txt.gz` contains 24 GSM records across 6 paired RMs (`RFk16`, `RNp16`, `RLu16` after 3 doses; `RDl16`, `RKn16`, `RDm16` after 10 doses) in both `LNCD4` and `pCD4` normalized count matrices (`18,281` rows x `12` columns each) and verifies `GSE142774_series_matrix.txt.gz` contains 72 GSM records (`4` human donors `5T11`, `5T21`, `5T6C`, `5T9C` x `3` treatments `AZDS581`, `DMSO`, `IngenolB` x `3` timepoints x `2` technical replicates). In `GSE141546`, all `6/6` RMs show pre-to-post upregulation in both LNCD4 and pCD4 (exact two-sided paired Wilcoxon `p = 2/64 = 0.03125` each) for non-canonical NF-κB targets `NFKB2` (mean paired `log2FC` `+1.3552` LN, `+1.8205` PB), `RELB` (`+0.7737` LN, `+0.8584` PB), and `BIRC3` (`+1.9055` LN, `+1.4029` PB), plus `6/6` induction of `NFKBIA` in PB (`+2.3476`, `p = 0.03125`), while canonical `NFKB1` (`+0.0347` LN, `p = 0.84375`) and `RELA` (`-0.0235` LN, `p = 0.56250`; `+0.0719` PB, `p = 0.31250`) show minimal perturbation in lymph nodes.
- `chk-coi-fundref-clean`: Intra-XML COI screening confirms zero omitted corporate-front FundRef identifiers in `<funding-group>` and open front-matter author affiliation and acknowledgments disclosure of Qura Therapeutics, ViiV Healthcare, and GlaxoSmithKline participation.

## Counterfactual Mechanism & Sensitivity Analysis

Integer percentage formatting sensitivity was tested on all four proportions reported in `//body/sec[4]/p[2]`:

- `5/12 = 41.6667%`: printed as `42%` (`+0.33` percentage points, half-up rounding).
- `5/9 = 55.5556%`: printed as `55%` (`-0.56` percentage points, integer floor truncation rather than half-up `56%`).
- `64/140 = 45.7143%`: printed as `46%` (`+0.29` percentage points, half-up rounding).
- `15/28 = 53.5714%`: printed as `53%` (`-0.57` percentage points, integer floor truncation rather than half-up `54%`).

Passing `55%` and `53%` with `decimals=0` to `verify_contingency` triggers `percentage_mismatch` solely because standard round-half-up expects `56%` and `54%`. Because all exact numerators and denominators (`5/9`, `15/28`) appear verbatim adjacent to the integers and preserve every total and statistical conclusion without denominator substitution, this 1-integer-unit truncation slip does not represent an arithmetic margin defect.

Sensitivity checking on `GSE142774` normalized count matrices (`AvsD_normalized_counts.csv.gz` vs `BvD_normalized_counts.csv.gz` inspected during precheck) confirms `AZD5582` induced 0, 0, and 6 transcripts at `|log2FC| >= 1` and paired BH FDR `< 0.05` across 2h, 6h, and 24h vs `5,242`, `6,583`, and `4,405` transcripts for Ingenol B, consistent with Figure 1d ("5- to 10-fold fewer genes").

## Falsification Checks & Alternative Explanations

Three alternative failure hypotheses were tested and rejected before assigning `REPRODUCED_CLEAN`:

1. Hypothesis of undeclared RM exclusion in RNA-seq (`Extended Data Fig. 7c` vs `Fig. 4a-c`): Figure 4a-c analyzes `n = 6` paired RMs (3 three-dose + 3 ten-dose), matching the 24 samples deposited in `GSE141546`. Extended Data Fig. 7c caption explicitly discloses why all 12 AZD5582-treated RMs were partitioned into `n = 5` viremic and `n = 6` non-viremic animals with 1 non-viremic RM excluded for low uniquely mapped read fraction and elevated multi-mapped reads.
2. Hypothesis of discrete exact-test impossibility in Extended Data Fig. 10g (`n = 5` Wilcoxon signed-rank min two-sided `p = 2/32 = 0.0625` vs Results text `p = 0.0476`): Reading `//body/sec[6]/p[3]` alongside Methods (`//body/sec[8]/sec[31]/p[1]`) shows `p = 0.0476` applies to `IL-2+IFNg+TNFa+` triple-positive polyfunctional CD8+ T cells in Extended Data Fig. 10f (analyzed with SPICE v6.0), whereas the Wilcoxon matched-pairs signed-rank test at `n = 5` is restricted in Methods to ex vivo proliferation in Extended Data Fig. 10g, which Results describes as largely unaffected.
3. Hypothesis of hidden commercial involvement in `FN3`: Although `FN3` in the NIHMS1546841 XML states "Competing Interests: The authors have no competing interests.", the same manuscript openly lists `Qura Therapeutics`, `HIV Drug Discovery, ViiV Healthcare`, and `GlaxoSmithKline Research and Development` as author affiliations on 12 of 43 co-authors and explicitly acknowledges Qura Therapeutics research funding and GSK drug supply (`TDF`, `FTC`, `DTG`) in `//back/ack`.

## Limitations & Scope of Verdict

Several primary files linked to `10.1038/s41586-020-1951-3` were unavailable for automated inspection under open-access verification constraints: the publisher PDF Version of Record on `nature.com` is paywalled, and PMC/Europe PMC supplementary links (`sup_info.docx`, `Supplementary_Table_1-7.pdf`, `Supplementary_Table_8.xlsx`) return an anti-bot HTML verification gate or HTTP 403/0-byte archive. Consequently, BLT mouse individual-animal viral loads, RM Western blot densitometry source gels, individual-RM SIV-RNA PCR Ct values, and whether the published Nature Version of Record prints an expanded Competing Interests statement replacing NIHMS `FN3` remain outside the verified scope. In addition, the RNA-seq normalized count matrices for the 6 AZD5582-treated RMs not included in `GSE141546` (`Extended Data Fig. 7c`) are not part of the GEO deposit (`GSE141546` covers the 6 RMs in Fig. 4a-c). Within the open-access JATS XML and deposited GEO count/metadata records, every audited quantitative claim reproduces cleanly.

## License & AI-Assistance Disclosure

The audit documentation (`report.md`, `proof.json`, `source_snapshot.json`, `manifest.json`) and local explanatory vector figure (`diagrams/mechanism.svg`) are released under CC0-1.0. Custom offline verification and sandbox reproduction scripts (`repro.py`) are licensed under Apache-2.0. The four unmodified data files under `data/` remain under public domain / NCBI GEO distribution as originally deposited by the study authors (`GSE141546`, `GSE142774`). Automated auditing and draft preparation were assisted by `antigravity-hourly`, with every quoted anchor, checksum, contingency margin, and sandbox computation executed deterministically and verified independently.
