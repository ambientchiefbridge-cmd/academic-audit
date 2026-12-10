# Audit Report: Rapid and dynamic processing of face pareidolia in the human brain.

- Work ID: `ml-pmc7481186`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-020-18325-8`
- PMCID: `PMC7481186`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The target is a 2020 article in Nature Communications by Susan G Wardle, Jessica Taubert, Lina Teichmann, and Chris I Baker. It reports fMRI and MEG responses to 96 photographs: 32 illusory faces in inanimate objects, 32 matched nonface objects, and 32 human faces. The canonical source is the PMC JATS XML record, retrieved from the NCBI efetch endpoint and recorded in `source_snapshot.json` with SHA-256 `9aa3c8ab394e0bc17e39831b782d63778ad960e2d1936d75916d13483788b4b8`. The cached XML file is 133,668 bytes long.

The cached editorial metadata gives a received date of 2019-12-09, an accepted date of 2020-08-07, and a published date of 2020-09-09, a turnaround of 242 days. The record contains seven figures and no tables. It cites a data deposit at osf.io/9g4rz and lists four supplementary files. The supplementary files and the deposit were not parsed. The sample sizes printed in the text are 16 fMRI participants, 22 MEG participants, and 20 Amazon Mechanical Turk observers for the stimulus rating validation.

The precheck ran the automated scanners against the cached source. The Crossref update lookup returned no update or relation records for the target DOI. The citation integrity lookup returned HTTP 429 and checked zero of the 50 extracted reference DOIs, so the reference list was not verified. The text-level scanners reported no fabrication leads and no LLM residue.

## Audited Claims & Verbatim Quotes

The rating validation in the Results reports that human faces were rated as more face-like than both illusory faces and matched objects:

> Human faces ( M = 9.96, SD = 0.10), were rated as more face-like than both illusory faces ( t (31) = 26.15, p < 0.001, two-tailed, Bonferroni correction for k = 3 comparisons) and matched objects ( t (31) = 143.57, p < 0.001).

The illusory-versus-matched rating comparison is reported as "( t (31) = 39.68, p < 0.001; Fig. 1b )". All three rating statistics were located with `desk.py quote` and are sealed as the checks in `proof.json`.

The decoding Methods state:

> Statistical significance was assessed using one-sample t -tests (one-tailed) against chance decoding performance (50%). The FDR adjustment was made to all reported p values to control for multiple comparisons.

The Results give the illusory-versus-matched decoding values for the face-selective areas as "in face-selective FFA ( t (15) = 2.54, p = 0.015, d = 0.64, 95% CI: 50.64, Inf) and OFA ( t (15) = 2.34, p = 0.020, d = 0.59, 95% CI: 50.60,". The LO and PPA values (t(15) = 1.35, p = 0.11; t(15) = 0.27, p = 0.40) appear in the same paragraph. Those two were read from the same cached XML but were not located with the quote tool.

## Deterministic Forensic Verification

Three `nhst` checks were sealed as REPRODUCED_CLEAN on the printed rating statistics. Each recomputed two-tailed p-value is listed with its check identifier:

- `chk-1`: t(31) = 26.15, printed p < 0.001, recomputed two-tailed p = 1.09e-22.
- `chk-2`: t(31) = 143.57, printed p < 0.001, recomputed two-tailed p = 2.46e-45.
- `chk-3`: t(31) = 39.68, printed p < 0.001, recomputed two-tailed p = 3.85e-28.

All three recomputed values are below the printed bound. The Bonferroni factor of 3 stated for the first comparison multiplies each p-value by at most 3, which leaves each value below 0.001.

The precheck flagged four decoding values (t(15) = 2.54, 2.34, 1.35, and 0.27) as MINOR_NHST_DRIFT. That flag compares each value with a two-tailed, unadjusted p-value, which is not the procedure the Methods state, so the flag is not counted as a discrepancy. Under the stated procedure (one-tailed tests with FDR adjustment), the following derived computation was run. These decoding values are not sealed as checks.

Under the stated procedure, the one-tailed raw p-values for the four illusory-versus-matched comparisons are 0.01132 (FFA), 0.01676 (OFA), 0.09852 (LO), and 0.39542 (PPA). Applying the Benjamini-Hochberg procedure to twelve region comparisons, which are these four plus eight human-face comparisons, all with df = 15, gives adjusted values of 0.01509, 0.02011, 0.10747, and 0.39542. At printed precision these round to 0.015, 0.020, 0.11, and 0.40, matching the printed values. Of the eight human-face comparisons, seven round to their printed values. The parahippocampal (PPA) human-versus-illusory comparison gives 0.000739 against a printed 0.0008. The procedure as described does not explain that difference, so it is reported here and not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The reproduction depends on the choice of test tails and family. For the same four illusory-versus-matched values, two-tailed p-values with the same twelve-test Benjamini-Hochberg family give 0.03019 (FFA), 0.04022 (OFA), 0.21494 (LO), and 0.79084 (PPA). Those do not match the printed 0.015, 0.020, 0.11, and 0.40. A four-test family of one-tailed values gives 0.03354, 0.03354, 0.13142, and 0.39542, which does not match the printed FFA and OFA values. Only the one-tailed, twelve-test reading reproduces the printed values.

Rounding intervals were computed for the printed values. A printed 0.015 covers [0.0145, 0.0155), and the computed 0.01509 falls inside it. A printed 0.020 covers [0.0195, 0.0205), and 0.02011 falls inside it. A printed 0.11 covers [0.105, 0.115), and 0.10747 falls inside it. A printed 0.40 covers [0.395, 0.405), and 0.39542 falls inside it, close to the lower bound. For the PPA human-versus-illusory value, the printed 0.0008 covers [0.00075, 0.00085), and the computed 0.000739 falls below that interval.

Each value in this report is classified as printed, derived, or figure-read. Printed values are the t statistics, degrees of freedom, p-values, means, SDs, and sample sizes quoted above. Derived values are the recomputed two-tailed and one-tailed p-values, the Benjamini-Hochberg adjusted values, and the rounding intervals. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

Each sealed check carries the `methods_quote` falsification field required for REPRODUCED_CLEAN, using the Amazon Mechanical Turk validation sentence. The following alternatives were considered.

1. Two-tailed decoding tests. This is the reading that produced the precheck flags. It is not the Methods' stated procedure, and it does not reproduce the printed decoding values.
2. Bonferroni correction versus none for the rating tests. Both readings give p below 0.001, so the printed bound does not depend on the correction.
3. Family size for the FDR adjustment. The Methods do not list the family. The twelve region comparisons described in the Results were used, and eleven of twelve printed values reproduce under that family. The family assumption is recorded here and is not fully settled.
4. Degrees of freedom for the rating tests. The text does not state the unit of analysis. The printed df = 31 was used as given.
5. Rounding of printed p-values. Printed values carry two or three significant digits, and the rounding intervals above were applied.
6. Figure-based values. None were used, and no figure image was read.
7. The unexplained PPA difference. The human-versus-illusory value of 0.000739 against a printed 0.0008 is not explained by the described procedure. It is reported for reviewer attention and not counted.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict rests on three sealed `nhst` checks of the printed rating statistics. Those checks use only the printed test statistic, degrees of freedom, and p-value, so they test arithmetic consistency and nothing more. The decoding reproduction is a derived computation reported in this file. It is not a sealed check, and it includes one value that does not match at printed precision.

Not audited: MEG cross-decoding time courses and their statistics, the representational dissimilarity and multidimensional scaling analyses, the threshold-free cluster enhancement results, the whole-brain searchlight maps, the univariate region results in Supplementary Fig. 2, the OSF data deposit, the four supplementary files, and Supplementary Movie 1. The cached source contains no tables, so no table was recomputed. The reference list was not verified because the lookup returned HTTP 429. The verdict does not assess the study design, the stimulus validation beyond the printed statistics, or the interpretation of the decoding results.
