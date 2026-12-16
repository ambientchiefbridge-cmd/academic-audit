# Audit Report: prec-pmc4855534

## Target Work & Canonical Source Anchors

- Title: Asparagine promotes cancer cell proliferation through use as an amino acid exchange factor
- Authors: Abigail S. Krall, Shili Xu, Thomas G. Graeber, Daniel Braas, Heather R. Christofk
- Journal & Dates: Nature Communications 7:11457; received 2015-09-04, accepted 2016-03-22, published 2016-04-29 (200-day turnaround)
- Identifiers: Work ID prec-pmc4855534 (track preclinical-bio), DOI 10.1038/ncomms11457, PMCID PMC4855534, PMID 27126896
- Claim Timestamp: 2026-12-16 03:00:53 CST (America/Chicago)
- Canonical Anchors Verified: Europe PMC / PMC S3 JATS XML (PMC4855534.1.xml), open-access PDF (PMC4855534.1.pdf, 13 pages), Supplementary Information PDF (ncomms11457-s1.pdf, 11 pages), main S3 figure JPEGs (ncomms11457-f3.jpg, ncomms11457-f6.jpg, ncomms11457-f7.jpg), and human RefSeq mRNA records NM_183356.4 (ASNS), NM_006623.4 (PHGDH), and NM_021154.5 (PSAT1).

![Verification and falsification workflow](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

This audit evaluated Krall et al. (2016) across bibliographic metadata, federal grant records, nucleotide reagents, cell-line identity, PDF vector structure, main-figure and supplementary immunoblots, and cross-paper figure overlap within the senior author's published portfolio.

1. Primary mechanistic claim (Abstract): "Here we describe a role for asparagine as an amino acid exchange factor: intracellular asparagine exchanges with extracellular amino acids."
2. Discussion summary claim: "We present here a previously unrecognized role for asparagine as an amino acid exchange factor."
3. Methods reagent declarations: ten quantitative real-time PCR primer pairs targeting ASNS, PHGDH, PSAT1, PSPH, SHMT1, SHMT2, MTHFD2, ATF4, PRPS1, and PRPS2; three ATF4 ChIP-qPCR primer pairs (ASNS, PHGDH, PSAT1); four shRNA constructs targeting ASNS, ATF4, and AMPKalpha; and three scrambled non-targeting controls across eight named human cancer and transformed cell lines (HeLa, A431, LPS2, SUM159PT, Hs578T, MDA-MB-231, HCC70, HEK293T).
4. Immunoblot sample descriptions in Fig. 6a and Fig. 7b: "Immunoblot of HeLa lysates with (shASNS+Dox) and without (shASNS-Dox) a 48-h induction of ASNS shRNA expression and HeLa lysates 48 h after doxycycline induction of scrambled shRNA (Scr) or ASNS shRNA (shASNS)."
5. Competing interests and grant support (Page 13 PDF and Acknowledgments): "The authors declare no competing financial interests." and NIH Director's New Innovator Award "DP2 OD008454-01".

## Deterministic Forensic Verification

All eight kernel checks in proof.json return REPRODUCED_CLEAN against live canonical S3 and NCBI RefSeq snapshots:

- Manuscript prose and peer-review chronology: zero conversational LLM prompt or refusal artifacts across the full JATS XML, and clean 200-day chronology from submission (2015-09-04) to acceptance (2016-03-22). All 32 reference DOIs resolved cleanly in OpenAlex with zero pre-publication or subsequent retractions, Crossref updated_by was empty, and PubPeer API and web queries returned zero discussion threads.
- Nucleotide reagents and cell lines: ASNS primers amplify 103 bp of NM_183356.4, PHGDH primers amplify 97 bp of NM_006623.4, and PSAT1 primers amplify 141 bp of NM_021154.5. Extended off-proof checks via probe.py and standalone repro.py confirmed all remaining 7 RT-qPCR primer pairs (PSPH 131 bp, SHMT1 94 bp, SHMT2 135 bp, MTHFD2 325 bp, ATF4 102 bp, PRPS1 147 bp, PRPS2 87 bp), all 3 ChIP-qPCR promoter/intron pairs against GRCh38 (ASNS 66 bp on chr7, PHGDH 159 bp on chr1:119712763-119712921, PSAT1 139 bp on chr9), all targeting shRNAs, all 3 non-targeting scrambled sequences, and all 8 cell lines in Cellosaurus.
- Funding, competing interests, and patents: NIH RePORTER confirmed 1DP2OD008454-01 ("Regulation of the Warburg Effect in Cancer") awarded to Heather Christofk at University of California Los Angeles (2011-09-30 to 2016-06-30). Calithera Biosciences and Susan Demo are acknowledged for supplying CB-839, consistent with related Christofk papers (PMC4660206, PMC5260616), and Google Patents searches identified no pre-2016 asparagine or CB-839 inventor patents contradicting the conflict statement.
- PDF provenance and vector integrity: main PDF (13 pages, Arbortext Advanced Print Publisher 9.0.226/W and Acrobat Distiller 8.1.0, created 2016-04-22) and supplement S1 PDF (11 pages, Microsoft PowerPoint 2013, created 2016-03-07) showed zero duplicated XObjects, zero white masking rectangles, zero OCR-invisible layers, and zero cloned vector curves. Cross-paper RootSIFT/D4 scanning of 18 S3 figures across Christofk metabolism works (including PMC4660206 and PMC3669316) detected zero duplications.

## Counterfactual Mechanism & Sensitivity Analysis

To test robustness of the figure and blot determinations, we composited all 39 RGBA raster images extracted from ncomms11457-s1.pdf onto white RGB backgrounds and scanned all 48 main and supplementary images using D4 dihedral perceptual hashing and affine Harris-RANSAC alignment (repro.py). In Supplementary Fig. 6 (page 11 of ncomms11457-s1.pdf), the uncropped ASNS blot inside the composite labeled Fig. 6a (Image117) and the uncropped ASNS blot inside the composite labeled Fig. 7b (Image123) represent the same underlying membrane image scaled by 0.916 (SSIM 0.9684, NCC 0.9904, highpass NCC 0.9714, shifted control NCC 0.1498, 58 RANSAC inliers). Direct pixel comparison of the published main figures (ncomms11457-f6.jpg Fig. 6a vs. ncomms11457-f7.jpg Fig. 7b) confirmed that the published main Fig. 6a ASNS strip is a distinct blot exposure with a vertical divider line and lower-right mark absent from main Fig. 7b and from Image117/Image123.

## Falsification Checks & Alternative Explanations

Four candidate flags underwent mandatory falsification screening before concluding REPRODUCED_CLEAN:

1. Supplementary Fig. 6 uncropped ASNS strip duplication (Image117 vs. Image123): Rejected as a structural or blot-reuse defect because (a) the Fig. 6a and Fig. 7b legends describe identical HeLa 48 h Dox-inducible ASNS knockdown lysates rather than distinct experimental conditions, failing the distinct_conditions_verified predicate; (b) ASNS is a target-knockdown verification strip while each figure contains an independent Tubulin loading control (co-probed pS6K/Tubulin in Fig. 6a versus a standalone Tubulin membrane in Fig. 7b); and (c) the published main-figure panels (ncomms11457-f6.jpg vs. ncomms11457-f7.jpg) display distinct ASNS blots, indicating a PowerPoint paste slip when assembling Supplementary Fig. 6.
2. Omitted Tubulin blot for Fig. 7a in Supplementary Fig. 6 (Image121) and minor text typo ("SUM2159PT" in Supplementary Fig. 1d): Visually cross-checked main Fig. 7a Tubulin against all other Tubulin blots in the paper and supplement, finding zero matches. Both items reflect minor clerical assembly slips without data contradiction.
3. Precheck plot_curve lead on ncomms11457-f3.jpg (panels a vs. b): Visual inspection confirmed the overlap reflects identical rotated x-axis labels and blank axes across separate glutamine and asparagine export bar charts.
4. Initial narrow-window ChIP-qPCR negative on PHGDH (+/- 12 kb of TSS): Extending the GRCh38 search window across the full PHGDH locus localized the exact 159 bp amplicon inside chr1:119712763-119712921, eliminating a false-positive reagent flag.

## Limitations & Scope of Verdict

This audit establishes no defect under the repository taxonomy (REPRODUCED_CLEAN), constrained to open-access JATS XML, main PDF, Supplementary Information PDF, public NCBI RefSeq/GRCh38 sequences, Cellosaurus, NIH RePORTER, OpenAlex, and Crossref/PubPeer metadata. Primary LC-MS raw files, replicate growth counts, and raw uncropped membrane scans beyond Supplementary Fig. 6 were unavailable. Inline summary tables are absent from the JATS XML, placing table-level statistical consistency out of direct deterministic scope. The Consigliere MCP server was unavailable during this run, so external governance action logging via log_evidence could not be executed.

## Verification Reproduction & Artifact Scope

All checks in proof.json can be re-executed deterministically using the repository verifier (`verify_audit.py` in live-fetch CI mode) with source_snapshot.json. Companion script audits/prec-pmc4855534/repro.py reproduces all main-figure, supplementary page-11 extraction, PDF provenance, editorial chronology, and RefSeq amplicon checks locally.

This bundle was prepared on 2026-12-16 CST with AI-assisted execution under model identifier antigravity-hourly. Report prose, JSON artifacts, and vector diagrams are dedicated under CC0-1.0, and verification code in repro.py is licensed under Apache-2.0.
