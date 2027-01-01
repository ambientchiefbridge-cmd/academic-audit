# Audit Report: A study of generative large language model for medical research and healthcare.

- Work ID: `ml-pmc10654385`
- Track: `ml-compbio`
- DOI: `10.1038/s41746-023-00958-w`
- PMCID: `PMC10654385`
- Journal: NPJ digital medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc10654385` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10654385&retmode=xml` (SHA-256: `1418f4922ad97cb3612fe506ae70e9024e4d0223f43727ffcdcd4ca40a08593c`)

The study develops GatorTronGPT, a generative clinical language model with up to 20 billion parameters, and reports six benchmark evaluations (Tables 2 to 4) and a Turing-style test (Table 5). In the Turing test, two internal medicine physicians each labeled 60 clinical paragraphs, 30 written by the model and 30 written by UF Health physicians, as either AI or human. The audit used the cached JATS XML full text. Supplementary Tables S1 to S3 were not retrieved, so any value that appears only there is outside this audit. Five tables and three figures were present in the cached XML; the figures were not used for any numeric value.

## Audited Claims & Verbatim Quotes

The results text states: "Among the 30 synthetic notes written by GatorTronGPT, 9 (30.0%) and 13 (43.4%) were correctly labeled as ‘AI’ by the two physicians, respectively." Table 5a prints the same quantity for the same physician as "Physician 2 13 (43.3%) 20 (66.7%) 33 (55%)", with the column header "AI (n = 30)".

The Table 5a footnote states: "Number and percentage of correctly identified notes; p -values were calculated using Chi-squared test." The Methods state: "We randomly sampled 30 narrative sections" for the human notes and that the study evaluated "60 clinical paragraphs including 30 paragraphs written by GatorTronGPT randomly mixed with 30 real-world paragraphs written by UF Health physicians."

## Deterministic Forensic Verification

Two `contingency` checks were run and sealed. `chk-1` covers the six printed cells of Table 5a (two physician rows, the AI and Human columns and the Total column) in one check, with the printed row totals 26 and 33. All six percentages reproduce at their printed decimals, and the row totals equal the sums of the printed counts. `chk-2` tests the sentence in the results text, 13 (43.4%), against the exact value 13 / 30 = 43.333 at one decimal; the percentage fails. Across both checks the kernel ran 7 percentage cells: 1 check was sealed as REPRODUCED_CLEAN and 1 check was sealed as a finding. The printed values are the counts, denominators and percentages; the derived values are the exact quotients and the rounding bands.

The Overall row of Table 5a was checked by hand. Each printed overall count equals the mean of the two physician rows (9 and 13 give 11; 17 and 20 give 18.5; 26 and 33 give 29.5), and the printed percentages 36.7, 61.7 and 49.2 reproduce from 11/30, 18.5/30 and 29.5/60 at one decimal. Fractional counts cannot enter the integer-only kernel, so this row is not a sealed check.

The t-test p-values in Table 5b were checked by hand from the printed means and standard deviations with n = 30 per group. The readability difference (6.93 minus 6.57) gives a Student and a Welch t near 1.205 and a two-sided p of 0.233; across the rounding bounds of the four printed means and SDs the p lies between 0.2185 and 0.2481, so the printed 0.22 is inside the rounding tolerance. The clinical relevance difference (6.97 minus 7.00) gives t near -0.101 and p of 0.920; across its bounds the p lies between 0.8931 and 0.9469, so the printed 0.91 is inside. No t statistic is printed, so neither comparison was sealed as an `nhst` check.

The Table 5a p-values (the printed values are below 0.001, 0.104 and below 0.001) were tested against the Pearson, Yates and Fisher forms of several candidate 2x2 layouts built from the printed counts (physician by label, and ground truth by label, for each physician and pooled). The candidate Pearson p-values were 0.28, 0.43 and 0.20 for the three column-level layouts, and 0.037 (physician 1), 0.069 (physician 2) and 0.006 (pooled) for the ground-truth layouts, with Yates and Fisher forms between 0.010 and 0.12; none reproduces the printed values. The paper names a chi-squared test but not the layout, so the p-value row is not sealed.

The F1 values in Table 2a were compared with the harmonic mean of the printed precision and recall. Most rows differ from it, by up to 0.027 (for example, BioGPT on DDI prints 0.408 where the harmonic mean is 0.432, and GatorTronGPT-5B on BC5CDR prints 0.472 where it is 0.499). The paper does not state how F1 was aggregated, so these rows are not sealed. The six 2018 n2c2 rows of Table 3 agree with the harmonic mean within rounding, and the de-identification F1 of 97.98 (precision 96.27, recall 99.76) reproduces within rounding, with bounds of 97.979 to 97.989.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed finding concerns one printed percentage. The count 13 is printed in both the text and Table 5a and matches the number of synthetic notes that physician 2 labeled AI. The printed 43.4 would require a denominator d with 13 / d between 43.35 and 43.45 percent. Scanning every whole denominator from 13 to 60 finds none, so no denominator explains the printed value. The percentage implied by 43.4% of 30 is 13.02, which is not a whole count. No whole count out of 30 gives 43.4, since 13 gives 43.3 and 14 gives 46.7. Truncation and half-even rounding both give 43.3 as well. The quantity that fails is therefore the printed percentage in the text, not the count. The Turing-test decision that the text draws (more than 30% of synthetic notes labeled human) does not depend on this percentage, since it rests on the counts, which are unchanged; the impact is therefore recorded as not affecting the headline.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the text and the table describe different physicians or different subsets. The text sentence lists the two physicians in the same order as Table 5a, and both place the count 13 with the AI column for physician 2, so the two locations describe the same quantity. Alternative explanation two: a different denominator. No integer denominator from 13 to 60 gives 43.4, as computed above. Alternative explanation three: a different rounding convention. Half-up, half-even and truncation all give 43.3. The missing-data footnote requirement is answered by the Methods sentence stating that the evaluation used exactly 30 and 30 paragraphs, which sum to the 60 evaluated, and by the absence of any stated exclusion.

Rows that do not reach a verdict are listed here with their reasons. Table 5a p-values: the chi-squared layout is not stated, so they are unsealed. Table 2a F1 values: the aggregation is not stated and the printed values differ from the harmonic mean by up to 0.027, so they are unsealed. Table 5b p-values: they reproduce within rounding bounds, so they are not findings. Table 2b, Table 4 and the accuracy and correlation values in Table 3 are printed without the counts or tied inputs needed for recomputation, so they are unavailable to this audit.

## Limitations & Scope of Verdict

The verdict covers the printed values of the cached full text, the five tables and the sentences quoted above. Supplementary Tables S1 to S3 and the source data were not retrieved. Table 5b prints only means and standard deviations, so its t-test p-values were checked only from those printed values; the Student and Welch forms agree to three decimals for these groups. The finding is a single percentage, rounded at one decimal, with no effect on the counts or on the Turing-test decision, and it is scoped to this text.
