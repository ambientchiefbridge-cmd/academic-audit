# Audit Report: Parallel analysis of transcription, integration, and sequence of single HIV-1 proviruses.

- Work ID: `ml-pmc8809251`
- Track: `ml-compbio`
- DOI: `10.1016/j.cell.2021.12.011`
- PMCID: `PMC8809251`
- Journal: Cell

## Target Work & Canonical Source Anchors

- `pmc_pmc8809251` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8809251&retmode=xml` (SHA-256: `cfbdd12e061dac8cdc9b803cd84533097ba831023483efa5d6b06aad1d6ed223`)

The paper reports PRIP-seq, a single-cell assay that reads HIV-1 RNA, the chromosomal integration site (IS) and the proviral sequence from the same infected CD4 T cell. It was applied to peripheral blood mononuclear cells from six persons on suppressive antiretroviral therapy (ART), with a seventh participant used in a stimulation experiment. The analysis covers 1,270 single proviruses, of which 147 are genome-intact. IS were identified for 701 proviruses. The paper also reports a stimulation experiment on 222 proviruses (97 stimulated with PMA/ionomycin and 125 unstimulated) and clonal clusters (n = 42). The cached source is the PMC JATS XML record. The figures are images and were not read for values. Three supplementary files are linked and were not retrieved. Three code repositories are linked and were not retrieved.

## Audited Claims & Verbatim Quotes

Four printed numbers were tested against their own counts and denominators. Each quotation was taken from the cached JATS text.

1. Results, proviral transcription: "HIV-1 long LTR transcripts were detected in 429 (33.8%) of all 1,270 analyzed HIV-1 proviruses when all sequences were considered." This is `chk-1`.
2. The same sentence continues: "and in 296 (31.1%) of 953 analyzed proviruses when sequences from aviremic time points were selectively evaluated." This is `chk-2`.
3. Results, nongenic integration: "Among all 701 proviruses for which chromosomal IS were identified, 117 (17%) were located in such nongenic/pseudogenic locations." This is `chk-3`.
4. The same paragraph: "intact proviruses were more frequently located in nongenic regions relative to defective proviruses (32/122 intact versus 85/579 defective, p = 0.003)." The methods list "Fisher’s exact tests (two-tailed)" among the tests used for significance comparisons. This is `chk-4`.

Other printed statements were compared with the text and with each other. The 222 stimulated and unstimulated proviruses (97 + 125) reconcile exactly. The 701 identified IS (122 intact + 579 defective) reconcile exactly, and so do the nongenic counts (32 + 85 = 117). The participant table lists seven participants, while the main analysis describes six; the seventh appears only in the stimulation experiment.

## Deterministic Forensic Verification

Four contingency checks were sealed, covering three printed percentages and one printed p value.

- `chk-1`: count 429 with denominator 1,270 and printed 33.8 (one decimal). The exact value is 33.7795, which rounds to 33.8.
- `chk-2`: count 296 with denominator 953 and printed 31.1 (one decimal). The exact value is 31.0598, which rounds to 31.1.
- `chk-3`: count 117 with denominator 701 and printed 17 (no decimals). The exact value is 16.6904, which rounds to 17.
- `chk-4`: the 2 x 2 table [[32, 90], [85, 494]] tested with the two-sided Fisher exact test, which the methods name. The genic column values (90 = 122 minus 32, and 494 = 579 minus 85) are derived by subtraction from printed totals and bound as differences. The two-sided Fisher p is 0.00309, which rounds to the printed 0.003.

Row count: 4 printed rows were run (three percentages and one p value), and 4 were sealed. All four pass. Rows not sealed, with reasons:

- "94% of the 34 proviruses in satellite or microsatellite DNA were transcriptionally silent." This prints a percentage and no count. The only integer count that rounds to 94% of 34 is 32 (32/34 = 94.1%), which is implied, not printed. No kernel check can bind an implied count.
- "79.4% of analyzed HIV-1-infected cells failed to produce detectable HIV-1 RNA despite stimulation." No count or denominator is printed. Of the printed group sizes, an integer count reproduces 79.4% only for 97 (77 of 97 = 79.38%). For 125 and 222 the nearest integer counts (99 and 176) give 79.2% and 79.3%, which do not match. The stated denominator is therefore not determined by the text.
- Figure legend p values from Mann-Whitney U and Fisher tests were not read from the images and are not printed in the text.

Checked by hand, not sealed, because they are count-only reconciliations with no printed percentage to test: 97 + 125 = 222; 122 + 579 = 701; 32 + 85 = 117.

Verdict: REPRODUCED_CLEAN, with 4 substantive checks sealed. No sealed check failed, and no discrepancy was found that fails a kernel check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No check failed, so no counterfactual count is required. The table gives the exact value and the rounding interval for each printed figure, all derived from the printed counts.

| Check | Exact value | Rounding interval | Margin to nearer bound |
| --- | --- | --- | --- |
| chk-1, 429 / 1,270 (%) | 33.7795 | [33.75, 33.85) | 0.0295 points (lower) |
| chk-2, 296 / 953 (%) | 31.0598 | [31.05, 31.15) | 0.0098 points (lower) |
| chk-3, 117 / 701 (%) | 16.6904 | [16.5, 17.5) | 0.19 points (lower) |
| chk-4, Fisher p (two-sided) | 0.003093 | [0.0025, 0.0035) | 0.00041 (upper) |

The narrowest margin is in chk-2. The counts that would reproduce each printed percentage with the same denominator are: for 33.8% of 1,270, counts from 428.7 to 429.9, so only 429 fits; for 31.1% of 953, counts from 295.9 to 296.8, so only 296 fits; and for 17% of 701, counts from 115.7 to 122.7, which contains the printed 117. All printed counts fall in these ranges.

For chk-4, the Fisher p is 0.00309. The Yates-corrected chi-square gives 0.00293, which also rounds to the printed 0.003. The uncorrected chi-square gives 0.00188, which rounds to 0.002 and does not match. The printed value is reproduced by the test the methods name and by its corrected chi-square alternative, but not by the uncorrected chi-square.

## Falsification Checks & Alternative Explanations

- Alternative denominators for the percentages: 429 divided by 953 gives 45.0%, not 33.8%, so the percentage uses 1,270. 296 divided by 1,270 gives 23.3%, not 31.1%, so the percentage uses 953. 117 divided by 584 (the genic total implied by 701 minus 117) gives 20.0%, not 17%, so the percentage uses 701.
- Test choice for chk-4: the methods name Mann-Whitney U tests, Fisher exact tests and G-tests "as appropriate." The Fisher test reproduces the printed value. Because the Fisher test is named and reproduces, it is the test counted. The corrected chi-square also reproduces, and this is recorded above.
- Rounding convention: none of the exact values lies within 0.0001 of a rounding tie, so half-up and half-even rounding give the same printed values.
- Subject set: the participant table lists seven people, while the main analysis describes six. This does not change the checked denominators, because each printed denominator is stated in the same sentence as its count.

## Limitations & Scope of Verdict

The verdict covers the four sealed checks and the count reconciliations listed above. It does not cover the transcription rates in Figures 1 to 7, the Mann-Whitney U and Fisher p values printed only in figure legends, the logistic regression and receiver operating characteristic results, or the cluster-level analyses. The figure images were not read for values. The three supplementary files (including Table S1, Table S2 and Table S3), the three linked code repositories, and the GEO deposits were not retrieved. The 94% and 79.4% statements above cannot be bound to printed counts. A reference screen for retracted citations returned HTTP 429 (too many requests) and was not completed, so 0 references were checked. The Crossref update check for the DOI returned no retraction, correction or expression of concern.
