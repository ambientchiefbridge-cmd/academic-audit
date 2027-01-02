# Pilot reports of spatial disorientation differ by one across two tables

## Target Work & Canonical Source Anchors

The [original paper](https://doi.org/10.3389/fphys.2025.1620737) examines how pilots experience spatial disorientation and what they say helps them recognize and manage it. This audit examines one question about the survey that preceded the interviews. Do the authors count the same number of pilot–illusion pairs when they organize the responses in two different ways?

The source is the [archived article](https://pmc.ncbi.nlm.nih.gov/articles/PMC12929113/) identified by the digest in source_snapshot.json. The relevant XML elements are tables T1 and T2 and the survey results in section 3.1.1. Section 2.3 distinguishes the 14 survey respondents from the 13 who joined the interviews. Both published tables cover 13 pilots.

## Audited Claims & Verbatim Quotes

Table 1 gives each pilot's “total number of illusion types” across aircraft. Table 2 gives the number of pilots reporting each illusion. Its caption specifies “N = 13”. The authors say that “eight illusions were reported by more than 50% of participants”. They classify four of those eight as visual.

A pilot who encountered the same illusion in two aircraft contributes one pair. Section 3.1.1 explains how the authors chose the frequency category in such cases. They retained the higher frequency. A pilot who experienced two different illusions contributes two pairs regardless of the number of individual episodes.

## Deterministic Forensic Verification

Imagine a grid with one row per pilot and one column per illusion. Each occupied cell contributes once to its row total and once to its column total. Adding either set of totals must give the same answer.

Table 1 column 8 gives the following counts in printed order.

    8  13  7  20  14  5  10  11  27  22  16  9  5

These add to 167. In Table 2, summing columns 5 through 7 down the 33 rows gives 11 occasional, 42 seldom and 115 rare reports. Together they give 168. Neither table prints a grand total. The proof uses the derived Table 1 total as the expected margin and compares it with the 33 counts derived from Table 2. The choice of reference does not establish which table needs correction.

A second check divides each Table 2 row sum by 13 and converts it to a percentage. All 33 results match the published values to one decimal place. For example, the false-horizon row contains zero occasional, one seldom and six rare reports. Seven of 13 gives 53.8%.

![Two totals differ by one. A hypothetical change from seven to six crosses the majority threshold.](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Hold the cohort fixed and assume a single count needs correction. Increasing any one of the 13 pilot totals leaves the percentages unchanged. Alternatively, reduce one of the 32 positive illusion totals by one and update the corresponding percentage. The last illusion already has zero reports.

Only false horizon has exactly seven reports. Reducing that count to six gives 46.2%, bringing the number of majority categories from eight to seven and the visual subset from four to three. The other seven majority categories each have at least eight reports. No evidence singles out false horizon as the source of the difference.

All 45 alternatives satisfy the Gale–Ryser conditions for a binary grid. For each alternative, sort the pilot totals in descending order. For each k from 1 to 13, the first k totals sum to at most the sum over illusions of the smaller of k and the illusion count. The two grand totals also agree after each correction. This establishes feasibility for the margins alone. The alternatives carry no probability weights.

## Falsification Checks & Alternative Explanations

The publisher and archived article give the same counts. The captions and survey methods disclose no different exclusion rule for the two tables. The authors report no responses in the highest frequency category. Rounding cannot explain a difference between integer sums. Table 3 counts separately by aircraft, so its totals cannot resolve this comparison. The supplementary survey materials do not supply the individual response grid.

Five illusions tie at six reports across ranks nine through thirteen. The exact membership of a top ten therefore depends on how ties are handled. This audit draws no conclusion about the numerical overlap with earlier surveys.

## Limitations & Scope of Verdict

The finding concerns the arithmetic of the two published summaries. A difference of one could also reflect several changes that offset each other. The article describes privacy restrictions on access to the underlying records. Resolving the difference would require the original counts or clarification from the authors.

Every pilot still has at least five reported illusion types under each single-count alternative. The authors used interviews to investigate training, recovery and countermeasures. The discrepancy supplies no basis for changing those interview themes. This audit did not independently reproduce the interview coding.
