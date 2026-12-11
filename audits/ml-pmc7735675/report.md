# Audit Report: ClipKIT: A multiple sequence alignment trimming software for accurate phylogenomic inference

- Work ID: `ml-pmc7735675`
- Track: `ml-compbio`
- DOI: `10.1371/journal.pbio.3001007`
- PMCID: `PMC7735675`
- Journal: PLoS Biology

## Target Work & Canonical Source Anchors

- `pmc_pmc7735675` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7735675&retmode=xml` (SHA-256: `dc93a20f90c46ec6dc2ab92eb151492825bff26053c159cdd261c89b9cc66d71`)
- `gh_clipkit_modes` (`repo_code_file`): `https://raw.githubusercontent.com/JLSteenwyk/ClipKIT/bd4b03ae7d94de8f9f3e8b11ddd22a991e6809aa/clipkit/modes.py` (SHA-256: `6ca5c30c3b20616f0fbf367af0b972abc9b82bfbb996cdef9b1e4e8fa83a4f54`)
- `gh_clipkit_args` (`repo_code_file`): `https://raw.githubusercontent.com/JLSteenwyk/ClipKIT/bd4b03ae7d94de8f9f3e8b11ddd22a991e6809aa/clipkit/args_processing.py` (SHA-256: `a6bce4db52e6ebc477c8e3fbeaf37b5f61eb60c330f284abd51123c7cc4561a6`)
- `gh_clipkit_files` (`repo_code_file`): `https://raw.githubusercontent.com/JLSteenwyk/ClipKIT/bd4b03ae7d94de8f9f3e8b11ddd22a991e6809aa/clipkit/files.py` (SHA-256: `f1a8af0e63270c57341860a3e0367ec1ffd9e15d262afdff4eed0d1c23a2fe7e`)
- `gh_clipkit_ci` (`repo_code_file`): `https://raw.githubusercontent.com/JLSteenwyk/ClipKIT/bd4b03ae7d94de8f9f3e8b11ddd22a991e6809aa/.github/workflows/ci.yml` (SHA-256: `792cc840c972c0122cd4a8d63e8f221714ce458c30cb0aa1ba508ece449a596c`)

Steenwyk et al. (2020) introduce ClipKIT, a Python command-line tool that trims multiple sequence alignments (MSAs) by retaining parsimony-informative sites (and optionally constant or low-gap sites) rather than removing divergent regions. The benchmark evaluates 14 trimming strategies across four empirical datasets (amino acid and nucleotide MSAs from 24 mammals, N = 4,004, and 12 budding yeasts, N = 5,664) and four simulated datasets (50 alignments each across 93 filamentous fungi, 70 metazoans, 46 flowering plants, and 96 budding yeasts, N = 200), yielding 138,152 MSAs. PLOS Biology received the manuscript on 2020-06-24, accepted it on 2020-11-10 after two documented review rounds, and published it on 2020-12-02 (139-day turnaround).

## Audited Claims & Verbatim Quotes

All eight deterministic checks in `proof.json` anchor directly to the canonical JATS XML record `pmc_pmc7735675`:

1. Software modes (`sec001`): "ClipKIT implements a total of 5 different trimming strategies."
2. Default strategy and gap threshold (`sec004`): "Because gappy-based trimming is the default strategy, it can also be executed with the following command: clipkit <MSA>;"
3. Supported alignment formats (`sec004`): "To enable seamless integration of ClipKIT into preexisting pipelines, 8 file types can be used as input. More specifically, ClipKIT can input and output fasta , clustal , maf , mauve , phylip , phylip-sequential , phylip-relaxed , and stockholm formatted"
4. Continuous integration Python matrix (`sec004`): "This CI pipeline runs a testing matrix for Python versions 3.6, 3.7, and 3.8."
5. Benchmark alignment and strategy totals (`sec002` and Table 1): "generating a total of 138,152 MSAs [(4,004 mammalian + 5,664 yeast + 200 simulated MSAs) * (14 trimming strategies, including"
6. Peer-review chronology and handling editors (front matter and sub-articles): JATS history records `24 6 2020` received, `10 11 2020` accepted, and `02 12 2020` published, naming Academic Editor Andreas Hejnol and Senior Editor Roland G Roberts.

## Deterministic Forensic Verification

We executed eight independent checks spanning paper-code alignment, dataset arithmetic, editorial integrity, and text residue, alongside cross-checks of all 34 bibliography DOIs and the empirical source study.

Against the linked repository `JLSteenwyk/ClipKIT` pinned at commit `bd4b03ae7d94de8f9f3e8b11ddd22a991e6809aa` (2020-12-04, two days after publication), `clipkit/modes.py` defines all five reported strategies (`kpi`, `kpi-gappy`, `kpic`, `kpic-gappy`, and `gappy`), `clipkit/args_processing.py` sets the defaults to `TrimmingMode.gappy` and `gaps = 0.9`, `clipkit/files.py` defines all eight reported formats in `FileFormat`, and `.github/workflows/ci.yml` executes test suites across Python `3.6`, `3.7`, and `3.8`. Sandboxed re-execution (`repro.py`) over `PMC7735675_fullText.xml` confirmed 14 strategy rows in Table 1 and verified `(4,004 + 5,664 + 200) * 14 = 138,152` MSAs exactly. Cross-checking Shen et al. (2016, `PMC5010910`, ref 8) confirmed 2,002 mammalian genes (4,004 AA + NT alignments) and 2,832 budding yeast genes (5,664 AA + NT alignments).

Editorial timeline verification confirmed monotonic chronology over 139 days with two published decision letters (`pbio.3001007.r002` and `r004`). Citation-concentration analysis across all 37 references showed zero citations to Academic Editor Andreas Hejnol or Senior Editor Roland G Roberts (0.0%). Crossref lookup of all 34 DOI-bearing references resolved every entry to its cited authors and title with zero retractions. Full-text scanning of `PMC7735675_fullText.xml` detected zero LLM prompt or refusal artifacts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Two minor notation discrepancies emerged during inspection, neither of which alters any reported benchmark outcome or qualifies as a substantive defect. First, in Methods pseudocode (`sec004`), the `gappy`, `kpi-gappy`, and `kpic-gappy` rules state `IF site has <90% gaps >> keep the site`, whereas `clipkit/modes.py` implements `gappyness <= gaps` with `gaps = 0.9` (matching the CLI help string in `clipkit/parser.py`, which specifies trimming positions strictly greater than the threshold). Testing exact `0.90` gap realizability (`9 * N / 10` integer) across the six study taxon counts (`24, 12, 93, 70, 46, 96`) shows that an exact `0.90` column fraction is mathematically impossible in five of the six datasets (`21.6`, `10.8`, `83.7`, `41.4`, and `86.4` taxa) and can occur only at `63 / 70` gaps in simulated metazoan alignments.

Second, the published `desirability_low` equation (`pbio.3001007.e001`) sets `A` to the maximum nRF value and `B` to the minimum nRF value while retaining the piecewise guards `Y > B` (value 0), `A <= Y <= B` (value `(Y - A) / (B - A)`), and `Y < A` (value 1). Because `A >= B`, the middle interval `A <= Y <= B` is empty whenever `min(nRF) < max(nRF)`. Comparison with the cited `integRATE` framework (`PMC6245874`, ref 14) shows that `A` and `B` were swapped in the linear term and prose definitions without reversing the inequality signs; the fraction `(Y - A) / (B - A)` equals `(max - Y) / (max - min)` and maps `min(nRF)` to `1` and `max(nRF)` to `0` as intended.

## Falsification Checks & Alternative Explanations

Before finalizing the clean verdict, we checked whether any benign or hidden drift existed across repository history, test counts, or supplementary matrices. Inspecting earlier repository commits at submission (`30f641ee0c`, 2020-06-11) and acceptance (`6de78d6af7`, 2020-11-08) confirmed 123 `def test_*` functions across unit and integration suites, exceeding the 118 tests reported in Methods, alongside the exact `biopython==1.76` and `numpy==1.18.2` dependencies listed in `setup.py`. Inspecting `pbio.3001007.s014.xlsx` (S1 Table) from the PMC S3 archive confirmed a symmetric 4x4 general time-reversible nucleotide substitution matrix matching the simulation parameters in Methods. Because no NHST p-values, contingency tables, regression CIs, or summary mean/SD tables appear in the article, parametric fabrication or p-curve checks are inapplicable rather than omitted.

## Limitations & Scope of Verdict

This audit verified the JATS XML full text, Table 1, S1 Table (`pbio.3001007.s014.xlsx`), editorial and bibliography metadata, and the pinned `JLSteenwyk/ClipKIT` Python repository at commit `bd4b03ae7d94de8f9f3e8b11ddd22a991e6809aa`. Raw alignment archives and per-gene IQ-TREE/nRF outputs hosted on Figshare (`doi:10.6084/m9.figshare.12401618`) returned HTTP 202 AWS WAF challenges to automated non-browser clients and were not re-executed; phylogenetic tree inference across the 138,152 alignments therefore lies outside the deterministic scope of this verification. Within the audited code, XML, arithmetic, editorial, and bibliographic surfaces, all eight kernel checks reproduced cleanly.
