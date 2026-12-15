# Audit Report: Genomic characterisation and epidemiology of 2019 novel coronavirus: implications for virus origins and receptor binding.

- Work ID: `prec-pmc7159086`
- Track: `preclinical-bio`
- DOI: `10.1016/s0140-6736(20)30251-8`
- PMCID: `PMC7159086`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper reports genomic sequencing, phylogenetic analysis, homology modelling, and RT-PCR assay design for ten 2019-nCoV genome sequences obtained from nine inpatients in Wuhan, China (DOI `10.1016/s0140-6736(20)30251-8`, PMCID `PMC7159086`). The canonical source anchors are the PubMed Central JATS XML (`pmc_pmc7159086`) and two NCBI RefSeq nucleotide FASTA records: SARS-CoV-2 Wuhan-Hu-1 (`ncbi_nc_045512_2`, accession `NC_045512.2`) and human GAPDH (`ncbi_nm_002046_7`, accession `NM_002046.7`), all recorded with SHA-256 digests in `source_snapshot.json`.

## Audited Claims & Verbatim Quotes

Three claims from the Methods and Table 1 were audited:

1. The `orf1a` RT-PCR assay in Methods (`.//sec[@id='cesec20']`): `"forward primer 5′-AGAAGATTGGTTAGATGATGATAGT-3′; reverse primer 5′-TTCCATCTCTAATTGAGGTTGAACC-3′; and probe 5′-FAM-TCCTCACTGCCGTCTTGTTGACCA-BHQ1-3′"`.
2. The human `GAPDH` internal control assay in Methods (`.//sec[@id='cesec20']`): `"forward primer 5′-TCAAGAAGGTGGTGAAGCAGG-3′; reverse primer 5′-CAGCGTCAAAGGTGGAGGAGT-3′; probe 5′-VIC-CCTCAAGGGCATCCTGGGCTACACT-BHQ1-3′"`.
3. Patient and sample counts in Methods and Table 1 (`.//sec[@id='cesec20']` and `.//table-wrap[@id='tbl1']`): `"Nine patients with viral pneumonia ... Eight of the patients had visited the Huanan seafood market ... Five of the patients (WH19001, WH19002, WH19004, WH19008, and YS8011) had samples collected by the Chinese Center for Disease Control and Prevention"`.

## Deterministic Forensic Verification

Three deterministic checks were executed:

1. `chk-primer-orf1a` (`bio_reagent_forensics`, `mode=nucleotide_reagent_mismatch`): Verifying the `orf1a` forward and reverse primers against `NC_045512.2` confirms exact orientation-matched hybridization with an amplicon length of `118 bp` (`REPRODUCED_CLEAN`). The TaqMan probe sequence also matches the antisense strand inside the amplicon.
2. `chk-primer-gapdh` (`bio_reagent_forensics`, `mode=nucleotide_reagent_mismatch`): Verifying the `GAPDH` forward and reverse primers against `NM_002046.7` confirms exact orientation-matched hybridization with an amplicon length of `120 bp` (`REPRODUCED_CLEAN`). The TaqMan probe matches the sense strand inside the amplicon.
3. `chk-t1-patient-exposure` (`contingency`): Cross-tabulating testing group (5 Chinese CDC, 4 BGI) by Huanan seafood market exposure (8 Yes, 1 No) reproduces all printed marginal counts (`5 + 4 = 9`, `8 + 1 = 9`) cleanly (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Reagent sequence verification is exact on nucleotide string matching without mismatch allowance: shifting or altering either primer prevents opposite-strand amplicon pairing against the reference transcript. For Table 1, patient `WH19001` (BALF) and `WH19005` (cultured virus) share a single table row representing two genomes from the same patient, reconciling ten sequences (`8` complete and `2` partial) with nine patients.

## Falsification Checks & Alternative Explanations

We checked whether any primer sequence hit an unintended target or wrong orientation; both pairs align uniquely in convergent orientation on their stated target sequences, and the probes match internally between the forward and reverse binding sites.

Discrepancies seen but not counted: in the Results section (`.//sec[@id='cesec110']`), the text states that the Chinese CDC real-time PCR assay yielded `"Ct values ranging from 22·85 to 32·41 (table)"`, whereas Table 1 lists the five Chinese CDC sample Ct values as `30·23`, `30·50`, `32·14`, `26·35`, and `22·85` (maximum `32·14` for sample `WH19004`, while BGI samples `WH01` to `WH04` range from `25·23` to `34·23`). Thus `32·41` appears to be a digit transposition of `32·14`. Because this is a text-versus-table range typo not governed by a statistical impossibility kernel, it is recorded here as an uncounted discrepancy.

## Limitations & Scope of Verdict

This audit verifies the published RT-PCR primer pairs against NCBI reference sequences and reconciles the Table 1 patient and sample counts. It does not re-assemble raw sequencing reads deposited in the China National Microbiological Data Center or China National GeneBank, nor does it inspect phylogenetic trees or protein homology models from figures.
