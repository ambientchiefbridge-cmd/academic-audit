# Audit Report: Sexuality and Sexual and Reproductive Health Depiction in Social Media: Content Analysis of Kinyarwanda YouTube Channels

- Work ID: `nutr-pmc10568387`
- Track: `nutrition-epi`
- DOI: `10.2196/46488`
- Journal: Journal of Medical Internet Research, 2023

## Target Work & Canonical Source Anchors

The audited article is a content analysis of Kinyarwanda-language YouTube channels that post about sexuality and sexual and reproductive health (SRH). The search ran from July 11, 2021, to January 25, 2022. The paper reports 1,369 channels, 112,348 videos in total, and 21,506 videos on sexuality or SRH topics. Its analysis is descriptive: frequency tables, cross-tabulations of channel focus by narrator sex, and one chi-square comparison of channel focus by opening period, reported as P less than .001 with the result shown in Figure 1.

The canonical source is the PMC JATS XML listed below, from the cache used at audit time. Precheck found eight tables, one figure, one editor listed, no supplement files, no registered trial identifiers, and no linked code repositories.

- `pmc_pmc10568387` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10568387&retmode=xml` (SHA-256 as recorded in the bundle snapshot)

Each value is labelled in the text below as printed (in the paper), derived (computed here from printed counts), or read from a figure. The Figure 1 values were not read from the image and were not used for any check.

## Audited Claims & Verbatim Quotes

Three table and text claims were audited as counted checks. Each is tied to a verified source locator in `proof.json`. A fourth claim was examined and set aside as an uncounted discrepancy.

1. Table 3 cross-tabulation of channel focus by narrator sex, with row and column totals summing to N = 1,369 (check chk-1).
2. Table 2 posting-interval counts and printed percentages, from a denominator of 1,369 (check chk-2).
3. Results paragraph on channels opened during the COVID-19 pandemic: counts 827, 456 and 86 with printed percentages 60.4, 33.3 and 6.3 (check chk-3).
Set aside: the Results sentence on themes, which prints the counts 1,082 (79 percent) and 287 (16 percent), described as videos. This sentence was not counted as a check; see below.

The locator for claim 1 is the first row of Table 3 and the header line of its data block.

## Deterministic Forensic Verification

All three counted checks reproduced, so the verdict is REPRODUCED_CLEAN.

Check chk-1 (contingency, Table 3). The seven focus rows sum to the printed row totals (518, 256, 18, 292, 176, 40, 69), and the four sex columns sum to 118, 784, 465 and 2. Together these total 1,369, which matches the stated N. The check is derived from the printed cells and margins.

Check chk-2 (contingency, Table 2 posting interval). The seven counts sum to 1,369. Each printed percentage (3.3, 0.9, 22.8, 37.6, 17.5, 13.1, 4.9) reproduces at one decimal place from that denominator. The derived values are 3.287, 0.877, 22.790, 37.619, 17.458, 13.075 and 4.894 percent.

Check chk-3 (contingency, opening period). The counts 827, 456 and 86 sum to 1,369, and their derived percentages (60.409, 33.309 and 6.282) reproduce the printed 60.4, 33.3 and 6.3 at one decimal place.

Theme sentence (not counted). The sentence gives 1,082 as 79 percent and 287 as 16 percent. Against a denominator of 1,369, the derived values are 79.04 percent and 20.96 percent, so the printed 16 percent does not match its count. The two counts sum exactly to 1,369 and 79 plus 21 equals 100, so the most plausible explanation is a typing slip in which 21 became 16. Because a benign transcription explanation fits, this is recorded as a discrepancy and not as a finding.

Discrepancies noted but not counted as checks. Several printed percentages differ from the derived value by one tenth of a percentage point, which is outside rounding for the printed decimal. These are the warning row (1,083 printed as 79.2, derived 79.11), the explicit-entertainment intent row (233 printed as 17.1, derived 17.02), the Results text for 292 adult-focus channels (printed as 21.4, derived 21.33; Table 3 prints 21.3 in its label), the Results text for 69 health channels (printed as 5.1, derived 5.04), and the Results text for 95 channels (printed as 6.9, derived 6.94) against Table 7 (printed as 7.0).

Owner and viewer percentages match a different denominator from the one printed. Owner categories (1,333, 17, 3, 3 and 2) sum to 1,358, and the printed percentages reproduce from 1,358: 1,333 gives 98.2 percent and 17 gives 1.3 percent. Viewer categories (1,260 and 98) also sum to 1,358, and 1,260 gives 92.8 percent. Over 1,369, the same counts give 97.4 and 92.0 percent. The paper states N = 1,369 and does not account for 11 channels. This is a denominator inconsistency that the paper does not explain, and it is not counted as a defect.

The paper also contains a text-level discrepancy. It states that 29.7 percent of videos from channels focused only on adult content involved females, but 406 is 29.7 percent of all 1,369 channels, while 406 of the 518 adult-focus channels is 78.4 percent. The Discussion gives 419 channels opened during the pandemic, while the Results give 827 for the same period.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram follows the chain from printed counts and the printed denominator to the printed and recomputed percentages. For the uncounted 287 count over 1,369, the derived percentage is 21.0. A printed value of 16 requires a denominator between 1,740 and 1,851 (values of n for which 287 over n rounds to 16 percent). No number printed in the paper falls in that range. The stated total N of 1,369, the total of 112,348 videos, and the total of 21,506 sexuality or SRH videos are all outside it.

The alternative denominator of 21,506 videos gives 1.3 percent, so a unit change alone does not reproduce 16 percent. The paragraph uses videos as its unit while the 1,369 denominator is channels, and the paper does not state which unit the 287 count refers to.

For the clean checks, the sensitivity to rounding is small. Each derived percentage lies within half a unit in the printed last digit. The owner and viewer denominators above show that a single denominator of 1,358, not 1,369, reproduces those percentages exactly. The three clean checks each use a single denominator (1,369) and therefore do not depend on this question.

## Falsification Checks & Alternative Explanations

For the 16 percent value, three explanations were considered. The first is a transcription error in which 21 was printed as 16 (the printed 79 and 16 do not sum to 100, and 79 plus 21 does). The second is a denominator that is not printed in the paper, which would require a value between 1,740 and 1,851. The third is a unit change between videos and channels, which is not supported by any printed denominator (21,506 videos gives 1.3 percent). None of these can be tested from the cached text.

The table caption for Table 2 states N = 1,369, and no footnote defines a different denominator for the text counts. The paper contains no missing-data statement for the sentence in question. The clean checks were tested against the methods statement that descriptive statistics were computed as frequencies and percentages, which is the only method the three clean checks require.

The paper's chi-square comparison of channel focus by opening period (P less than .001) could not be recomputed. The contingency counts for that test are in Figure 1, which was not read, and the cross-tabulation is not printed in the text. This statement is therefore neither verified nor refuted.

## Limitations & Scope of Verdict

This audit recomputes only values printed in the article: Table 2 counts and percentages, the Table 3 cross-tabulation margins, the Results counts for opening periods, and the theme sentence that contains the 287 count. Tables 4 to 6, which give yes and no counts for specific content themes, and Tables 7 and 8 were not recomputed by a formal check. Their text-level percentages were compared to the table values where noted above.

The Figure 1 values and the chi-square test result were not used. The study content itself, the coding of video intent, and the three-researcher coding procedure cannot be checked from the cached text, and the paper states that intercoder reliability was not computed.

The verdict is REPRODUCED_CLEAN on three descriptive arithmetic checks. The printed 16 percent for the 287 count is most likely a typographical issue that the authors could correct, and it is reported here as an uncounted discrepancy together with the other side discrepancies listed above. The verdict is limited to the internal arithmetic of the printed counts and percentages. It makes no statement about the quality of the videos, the accuracy of the content coding, or the validity of the conclusions.
