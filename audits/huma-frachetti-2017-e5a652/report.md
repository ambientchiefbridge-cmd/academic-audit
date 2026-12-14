# Audit Report: Nomadic ecology shaped the highland geography of Asia’s Silk Roads

- Work ID: `huma-frachetti-2017-e5a652`
- Track: `humanities`
- DOI: `10.1038/nature21696`
- Journal: Nature (2017)

## Target Work & Canonical Source Anchors

This audit covers Frachetti, Smith, Traub and Williams (2017), "Nomadic ecology shaped the highland geography of Asia's Silk Roads," published in Nature (`10.1038/nature21696`). The canonical source is the open-access manuscript hosted by UCL Discovery (eprint 1544288), cached as a 32-page PDF with 8,171 words of extracted text. The cached file hash is recorded in `source_snapshot.json` as `169bd0b23efbfec2cc04e3c9708d67a9f2ba8f50cf0bcf4ade59aa3aadea8f23`.

- `pdf_huma-frachetti-2017-e5a652` (`oa_pdf`): UCL Discovery open-access PDF, page references below are to the PDF page numbers printed in the cached file.

The paper models seasonal herding flows across the Inner Asian highlands and compares the modeled flow network with 258 known highland Silk Road sites. Its quantitative claims in the main text are counts and percentages of sites and randomized points that fall on positive flow-accumulation cells, together with a mean and standard deviation over 200 randomized runs. The supplementary information and source data are referenced by the paper but were not part of the cached source, so this audit reads only the main text.

## Audited Claims & Verbatim Quotes

The audit checked the following printed claims. Each quotation was extracted with `desk.py quote` and is verbatim from the cached PDF.

1. Direct comparison of the 258 Silk Road sites with the aggregated flow map (page 7): "Out of the 258 Silk Road sites distributed within our modeled elevation ROI, we find that 148 (57.36%) fall on flow accumulation values greater than zero."
2. Buffered comparison of the same sites (page 7): "192 (74.42%) highland Silk Roads sites fall on flow values greater than zero."
3. Mean randomized result, direct map (page 8): "a mean number of 73.2 (28.37%) (St. Dev.= 6.92) fall on flow accumulation values greater than zero."
4. Mean randomized result, buffered map (page 8): "rises to 105.5 (40.91%) (St. Dev.=7.53)."
5. Randomized run 7, direct and buffered (page 31): "random run 7 had 77 observations ... or 29.84% direct hits" and "run 7 had 109 observations ... or 42.25% hits on the buffered aggregated flow accumulation raster."
6. Sample design (page 8): "200 iterated cohorts of 258 randomly generated points."

The methods statement that the randomized percentages were computed from the 200 runs (page 31) is quoted once and used as the methods anchor for every check in this bundle.

## Deterministic Forensic Verification

Six checks were run. Chk-1 and chk-2 are contingency checks that compare each printed percentage with its stated count over the printed denominator of 258. Chk-3 and chk-4 apply GRIM to the printed 200-run means. Chk-5 and chk-6 apply GRIMMER to the printed mean and standard deviation pairs.

| Check | Type | Result | Basis |
|---|---|---|---|
| chk-1 | contingency | Consistent | 148/258 = 57.36 percent; 77/258 = 29.84 percent |
| chk-2 | contingency | Consistent | 192/258 = 74.42 percent; 109/258 = 42.25 percent |
| chk-3 | GRIM | Consistent | mean 73.2 over 200 integer counts (14640/200) |
| chk-4 | GRIM | Consistent | mean 105.5 over 200 integer counts (21100/200) |
| chk-5 | GRIMMER | Consistent | mean 73.2 and SD 6.92 over n = 200 |
| chk-6 | GRIMMER | Consistent | mean 105.5 and SD 7.53 over n = 200 |

Values are classified as follows. The counts 148, 192, 77, 109, 73.2, 105.5, 6.92, 7.53 and the denominator 258 are printed in the text. The percentages 57.36, 74.42, 29.84, 42.25, 28.37 and 40.91 are printed. The non-positive complements used in the contingency tables (110, 66, 181 and 149) are derived by subtracting printed counts from 258. Every percentage in the table above was recomputed from the printed count and denominator and then compared with the printed value at its stated decimal place. No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

The percentages on this denominator are sensitive to single-count changes in a predictable way. One count changes the percentage by about 0.39 points (100/258 = 0.3876). The printed 57.36 percent for the direct comparison is produced only by 148 counts out of 258. A count of 193 in the buffered comparison would print as 74.81 percent, so the printed 74.42 percent pins the buffered count to 192. Run 7 is an example of one randomized cohort and is not presented as representative.

The paper's statistical claim that the Silk Road sites are more than 10 standard deviations from the random mean is a function of the printed standard deviations. Using the printed mean of 73.2 and SD of 6.92 for the direct comparison, the z-score is (148 - 73.2)/6.92 = 10.81 (derived). The claim would fail only if the SD were above 7.48, which is about 8 percent above the printed 6.92 (derived). For the buffered comparison the derived z-score is (192 - 105.5)/7.53 = 11.49 (derived). Both values exceed 10 under the printed inputs.

The one-sample t-test reported as p < .001 has a derived statistic of about -152.9 for the direct comparison and -162.5 for the buffered comparison, each with 199 degrees of freedom (derived from the printed SDs and n = 200). These statistics are consistent with the printed bound, but the exact p-value was not printed and is not recomputed here. The t statistic itself uses assumptions about the sampling distribution of the 200 counts that this audit did not test.

## Falsification Checks & Alternative Explanations

Discrepancies seen but not counted, under the bundle rules:

- The buffered mean is printed as 105.5 (40.91 percent). The count 105.5 over 258 gives 40.89 percent, a 0.02-point gap. The printed pair is consistent only if the unrounded mean lies between 105.535 and 105.55 (derived from the 40.905 to 40.915 rounding bound and the one-decimal count rounding), so the gap is under the 0.2-point threshold and is not counted as a finding.
- The Discussion states that the model connects "over 70%" of highland Silk Road sites. The only printed figure above 70 percent is the buffered 74.42 percent (192 of 258). The direct figure is 57.36 percent. This is a reading note about which statistic the sentence uses and is not counted.

Alternative explanations that this audit does not test: the randomized-point percentages depend on how points were drawn within the modeled elevation range and on the 2 km buffer, both described in the Methods and in the supplementary information, which was not available. A different random generation scheme could shift the randomized means without any arithmetic inconsistency in the main text. The GRIM and GRIMMER checks assume that each run contributes an integer count, which follows from the stated counting procedure.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on the arithmetic of the printed main-text statistics only. It does not assess whether the PastPart flow model is valid, whether the 258-point denominator is the right reference set, or whether the randomized-point design supports the p-value claim. The supplementary information, the Source Data file, and Extended Data Figure 5b were not in the cached source and were not used. No value in this report was read off a figure image. Each percentage in the verification table is recomputed from printed counts, and derived quantities are labelled as such in the text above.

![Mechanism and verification summary](diagrams/mechanism.svg)
