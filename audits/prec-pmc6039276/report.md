# Audit Report: prec-pmc6039276

Verdict: REPRODUCED_CLEAN (preclinical-bio; Nature Medicine, 2018; DOI 10.1038/s41591-018-0022-x)

## Target Work & Canonical Source Anchors

This audit evaluates "Targeting wild-type KRAS-amplified gastroesophageal cancer through combined MEK and SHP2 inhibition" by Gabrielle S. Wong, Jin Zhou, Jie Bin Liu, Zhong Wu, and 34 co-authors, including senior authors Daniel V. T. Catenacci and Adam J. Bass. The paper appeared in Nature Medicine (volume 24, pages 968 to 977, July 2018; epub 2018-05-28; PMID 29808010; PMCID PMC6039276; OpenAlex W2804957989, cited by 260 works as of 2026-12-21, not retracted).

The canonical target source is the NCBI PMC NIHMS author manuscript JATS XML (`NIHMS954407`, 150,584 bytes, SHA-256 `7bd7d6f6afc38a56e11133a21e80eb2eb1c7303762bf375418e322f73cee0d0f`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6039276&retmode=xml`. All 38 `<contrib>` entries carry `contrib-type="author"`, and zero handling editors appear in the JATS metadata. For sequence verification, three canonical human GRCh38 cDNA sequences were pinned by SHA-256 from the Ensembl REST API: KRAS (`ENST00000311936`, 5,306 nt), SOS1 (`ENST00000402219`, 8,906 nt), and SOS2 (`ENST00000216373`, 5,508 nt).

Cross-audit priority context from `priority_profile.json` notes eight confirmed links sharing funder `NCI NIH HHS`: `appl-pmc5358512` (`NUCLEOTIDE_REAGENT_MISMATCH`), `appl-pmc7850547` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`), `appl-pmc9140236` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`), `clin-pmc13157340` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`), `clin-pmc6656521` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`), `nutr-pmc13653217` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`), `prec-pmc10954546` (`UNDECLARED_SUBSET_DEPENDENCE`), and `psyc-pmc8939766` (`UNDECLARED_SUBSET_DEPENDENCE`). Because `appl-pmc5358512` flagged a nucleotide reagent mismatch and this manuscript contains no printed contingency tables or raw regression datasets, this audit targeted every published oligonucleotide sequence, codon-optimized coding sequence, SRM-MS transition, and competing-interest disclosure in the XML.

A published Author Correction (`10.1038/s41591-018-0168-6`, Nature Medicine 24:1627, October 2018) added a missing lane to the beta-actin blot in Supplementary Fig. 2 of the original supplementary information. That correction predates this audit and involves an image file outside the cached JATS XML.

## Audited Claims & Verbatim Quotes

Table 1 (xpath `/pmc-articleset/article/floats-group/table-wrap`) lists commercial siRNA reagents and target sequences (5' to 3'):

- `siKRAS#1` (`2472280G`): `AGAGUGCCUUGACGAUACA`
- `siKRAS#2` (`4390824-s7939`): `CUAUGGUCCUAGUAGGAAA`
- `siSOS1` (`L-005194-00-0005`, ON-TARGETplus SMARTpool): `#1: AACAGAAGCUGAUCGCAUA`, `#2: GGCAGAAAUUCGACAAUAU`, `#3: GGAUAUGUUUCAUCAAGAU`, `#4: UAGUAGCAGUCUUAGAUA`
- `siSOS2` (`L-005195-00-0005`, ON-TARGETplus SMARTpool): `#1: GGAGUAAGCCAUAAUAUUA`, `#2: ACAAGUCACUAGAAAUUGA`, `#3: GGAAUAUGUCCAACCAGUA`, `#4: UACUCUAGAUCGAAUGUUA`

Methods S23 (xpath `/pmc-articleset/article/body/sec[1]/sec[22]`) states: "The following oligonucleotide sequence using for cloning into the tetracycline-inducible pTRIPz vector (shSOS) targets both human SOS1 and SOS2 and was previously published by Dr. Bar Sagi and colleagues18. shSOS: 5'-GACAGTGTTGTAATGAATT-3'" followed by three 567-nt codon-optimized human KRAS coding sequences.

Methods S20 (xpath `/pmc-articleset/article/body/sec[1]/sec[19]`) reports the selected reaction monitoring (SRM) target peptide and transitions: "The peptide SFEDIHHYR comprising residues 89-97 was found to be the only tryptic peptide that was unique to KRAS" with unlabeled transitions "401.86/475.24 (y3+1), 485.23 (y7+2), and 558.76 (y8+2) (Q1/Q3)" and heavy `[13C6,15N4]` transitions "405.19/485.25 (y3+1), 490.23 (y7+2), and 563.77 (y8+2) (Q1/Q3)."

Competing Financial Interests Statement (xpath `/pmc-articleset/article/back/fn-group/fn[2]`) states verbatim: "G.S.W is now an employee of Novartis Institutes for Biomedical Research, Inc." Methods S16 states that "SHP099 was a kind gift from Novartis Institutes of Biomedical Research." Affiliation A8 identifies Karin Jensen with "Sanofi Oncology, Cambridge, Massachusetts," and Acknowledgements notes funding from "Sanofi Oncology (A.J.B, G.S.W, O.S.K and K.J.)."

## Deterministic Forensic Verification

Three deterministic checks ran against the SHA-256-pinned XML and Ensembl transcript files. The workflow and quantitative alignment results appear in [mechanism.svg](diagrams/mechanism.svg).

![Deterministic reagent, ORF, and SRM-MS verification for PMC6039276](diagrams/mechanism.svg)

Check 1 (`chk_oligo_transcript_alignment`, `reexecution_sandbox` via `repro.py`) tested all published siRNA and shRNA entries against canonical human Ensembl cDNAs. All ten full-length 19-nt sequences matched the sense strand identically (19/19 nt): `siKRAS#1` at `ENST00000311936` pos 236, `siKRAS#2` at pos 518, `siSOS1#1` at `ENST00000402219` pos 2593, `siSOS1#2` at pos 1255, `siSOS1#3` at pos 1147, `siSOS2#1` at `ENST00000216373` pos 2527, `siSOS2#2` at pos 3320, `siSOS2#3` at pos 2325, `siSOS2#4` at pos 1932, and the dual-targeting `shSOS` hairpin at both `SOS1` pos 1941 and `SOS2` pos 1601. One Table 1 entry, `siSOS1 #4`, prints an 18-nt string (`UAGUAGCAGUCUUAGAUA`) that omits a single adenine at position 16 relative to the canonical 19-nt `SOS1` sequence `UAGUAGCAGUCUUAGAAUA` (`ENST00000402219` positions 1017 to 1035).

Check 2 (`chk_kras_orf_and_srm_transitions`, `reexecution_sandbox` via `repro_kras_srm.py`) translated all three 567-nt codon-optimized KRAS coding sequences from Methods S23 and recomputed the exact monoisotopic masses for `SFEDIHHYR` and its `[13C6, 15N4]` arginine-labeled standard. All three ORFs encode the identical 188-amino-acid wild-type human KRAS4B sequence plus stop codon (`MTEYKLVVVGAGGVGKSALT...KKKKKKSKTKCVIM*`), differing by 70, 83, and 75 pairwise silent synonymous substitutions. The peptide `SFEDIHHYR` maps uniquely to residues 89 to 97. All eight reported Q1/Q3 transitions agree with exact theoretical monoisotopic values to within 0.01 Da: light `[M+3H]3+` 401.8562 (reported 401.86), `y3+1` 475.2412 (475.24), `y7+2` 485.2305 (485.23), `y8+2` 558.7647 (558.76); heavy `[M+3H]3+` 405.1923 (405.19), `y3+1` 485.2495 (485.25), `y7+2` 490.2346 (490.23), and `y8+2` 563.7688 (563.77).

Check 3 (`chk_coi_disclosure_consistency`, `funding_coi`) confirmed that the XML contains no false "no competing interests" declaration masking Novartis or Sanofi Oncology ties. Both corporate entities are named openly in the competing-interests statement, Methods S16, affiliation A8, and Acknowledgements.

## Counterfactual Mechanism & Sensitivity Analysis

For `siSOS1 #4`, substituting the omitted adenine at position 16 restores `UAGUAGCAGUCUUAGAAUA` (19 nt), yielding an exact sense-strand match at `ENST00000402219` coordinates 1017 to 1035 with zero mismatches. Because the reagent is a commercial Dharmacon ON-TARGETplus SMARTpool (`L-005194-00-0005`) ordered by catalog number rather than custom-synthesized from the printed Table 1 string, this single-character omission represents a transcription typo in the manuscript table rather than a wrong-gene or wrong-strand reagent error like the sense-strand primer swap previously confirmed in `appl-pmc5358512`.

For the 3X KRAS construct, the substantial pairwise synonymous divergence (70 to 83 nucleotide changes per pair across 567 nt) prevents recombination among tandem lentiviral copies while keeping the translated wild-type protein sequence completely invariant. Mass-spectrometry transition calculations are insensitive to rounding at two decimal places, with every reported value falling within 0.006 Da of the exact theoretical peak.

## Falsification Checks & Alternative Explanations

Before finalizing the `REPRODUCED_CLEAN` verdict, alternative explanations were tested for each observed minor anomaly. First, `siSOS1 #4` was checked on both sense and antisense strands across the full 8,906-nt `ENST00000402219` transcript; only the 1-nt deletion at position 16 separates the printed 18-nt sequence from the exact match at pos 1017. Second, minor prose typos were noted during full-text inspection: Methods S19 prints `GSK112012` instead of `GSK1120212` for trametinib, Methods S13 writes "48 hours days after infection," and Acknowledgements lists initials `O.S.K` under Sanofi Oncology funding without a matching author among the 38 listed contributors. Third, the NIHMS XML records no `<funding-group>` element, so the absence of structured FundRef XML tags reflects NIHMS conversion conventions rather than omitted funding disclosures, which appear in full prose under `<ack>`. Fourth, screening of the prose returned zero spinbot tells and zero unedited AI boilerplate phrases.

## Limitations & Scope of Verdict

This audit is restricted to the deterministic elements accessible in `PMC6039276_fullText.xml` and pinned Ensembl GRCh38 cDNA sequences. No exact NHST test statistics, contingency tables, regression parameter tables, or ClinicalTrials.gov registry identifiers appear in the JATS XML body, and raw experimental datasets (viability, G-LISA, Annexin V, and xenograft tumor volumes) are not deposited publicly in the cached records. Both supplementary PDFs (`NIHMS954407-supplement-1.pdf` and `NIHMS954407-supplement-2.pdf`) returned HTTP 403/404 from Europe PMC `/bin/` endpoints or an HTML interstitial from PMC `/pdf/`, so blot images, supplementary tables, and the October 2018 Supplementary Fig. 2 beta-actin correction could not be inspected pixel-by-pixel. A `REPRODUCED_CLEAN` verdict covers only the verified sequences, ORFs, SRM-MS transitions, and disclosure checks listed above.

## License & AI-Assistance Disclosure

This audit report, its structured metadata (`proof.json`, `source_snapshot.json`, `manifest.json`), and its local diagram (`diagrams/mechanism.svg`) are dedicated to the public domain under CC0-1.0. Executable verification scripts (`repro.py` and `repro_kras_srm.py`) are licensed under Apache-2.0. Automated repository synchronization, JATS XML extraction, Ensembl sequence verification, mass-spectrometry mass calculation, SVG diagram generation, and report drafting were assisted by AI model `antigravity-hourly` under deterministic verification gates. All claims, quotes, checksums, and script outputs were verified against canonical source bytes prior to submission.
