# Audit Report: The emotional impact of urinary tract infections in women: a qualitative analysis.

- Work ID: `appl-pmc9118576`
- Track: `applied-econ`
- DOI: `10.1186/s12905-022-01757-3`
- PMCID: `PMC9118576`
- Journal: BMC women's health

## Target Work & Canonical Source Anchors

The audited article is a qualitative, interview-based study of women with uncomplicated urinary tract infection (uUTI) in the United States and Germany, published in BMC Women's Health in 2022. The canonical source is the PubMed Central JATS XML record for PMC9118576, retrieved from the NCBI efetch endpoint and hashed as listed above. All text and table values were taken from that cached XML.

The only tables with recomputable numbers are Table 1 (participant characteristics, with columns United States n = 40, Germany n = 25 and Total N = 65) and the participant counts printed in the Results text. Table 2 (thematic domains) and Table 3 (participant suggestions) contain no numbers. Figure 1 is a theme diagram with no printed values, and no value was read from it. The structured interview guide (Additional file 1) was not retrieved; it is not needed for any check here because every check concerns printed counts and percentages.

The Methods state that 65 participants completed a telephone interview, recruited between November 26 and December 18, 2019. The Results give the recruitment funnel for each country. The study is qualitative, so no inferential test is reported and no p value was available to recompute.

## Audited Claims & Verbatim Quotes

The Results state: "A total of 65 participants completed the interview, 40 (61.5%) from the US and 25 (38.5%) from Germany." This printed split is checked by the `chk-results-site-split-percent` contingency check.

The Methods list the screening variables: "During the screening call, participants were asked to report their age group, gender, the timing of their most recent uUTI, the number of uUTIs experienced in the past year, the number of antibiotic courses received." This sentence is the methods quote carried by every Table 1 check.

The Table 1 rows tested are age bands, timing of the most recent uUTI, number of uUTIs in the past year, antibiotic courses, and symptoms in the past year. For example, the timing row "Currently have a uUTI" prints "2 (5.0)" for the US, "2 (8.0)" for Germany and "4 (6.2)" for the total.

The Results recruitment paragraph states: "In the US, 631 people expressed interest in the study. Of these, 564 did not meet inclusion criteria, 15 withdrew from the study after being recruited due to personal reasons, and 12 did not attend the scheduled interview." The German funnel reads "90 people were contacted, of whom 45 did not meet inclusion criteria, five did not want to download an app ... and 15 did not meet quota criteria."

The Results also state: "Of the women interviewed, 73.8% were between 18 and 49 years of age." This percentage has no printed count. It is addressed in the section on falsification below.

## Deterministic Forensic Verification

Twelve checks were sealed. Six are `contingency` checks, which recompute each printed percentage as its count divided by the printed column n and round to the printed decimals. The other six are `supplement_conservation` (denominator_conservation) checks, which test whether printed subgroup counts sum to a printed total.

Percentage rows run: 58 printed percentages were recomputed (age bands 15, timing 12, uUTI counts 6, antibiotic courses 6, symptoms 17, and the two Results percentages). All 58 reproduce at the printed precision of one decimal, so 58 passed and none failed. The largest absolute gap between an exact value and its printed value is 0.046 points, inside the 0.05-point half unit at one decimal. Four cells sit close to that boundary: 53.8 (exact 53.846), 46.2 (exact 46.154), 26.2 (exact 26.154) and 6.2 (exact 6.154). All four round to the printed value, but each is within 0.005 points of the half-unit limit.

Count-sum rows run: for the four partition blocks of Table 1 (age bands, timing, uUTI counts, antibiotic courses), the Total-column counts sum to 65, which equals the printed N. Independently, for each row the US count plus the Germany count equals the Total count, and the US and Germany columns sum to 40 and 25. The two recruitment funnels sum exactly: 564 + 15 + 12 + 40 = 631 for the US, and 45 + 5 + 15 + 25 = 90 for Germany. No sum failed.

Symptoms rows were not treated as a partition, because the symptoms are multi-select: the Table 1 footnote states that "some participants experienced more than one of these symptoms." Their percentages were tested individually against the column n.

The verdict counts are taken from the bundle after the final seal: 12 checks, 12 passed, 0 failed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is arithmetic: each printed percentage is a printed count divided by a printed denominator, rounded to one decimal. Where the exact value lies within 0.05 points of the printed value, the rounding rule reproduces it. No printed value lies outside that band, so no alternative denominator or rounding convention was needed to explain any cell.

To check sensitivity, each of the 58 printed percentages was also tested against the other two printed denominators (40, 25 and 65). Only the printed column n reproduces each value at one decimal; no cell matched under a different denominator, which fits percentages computed on the column headers.

The Total-column counts in each partition block reproduce the printed N of 65 exactly, with zero difference, so no missing-data adjustment is implied by the table. The Results text gives no missing-data statement, and none was needed for these blocks.

## Falsification Checks & Alternative Explanations

No check failed, so there is no discrepancy to explain. The following alternatives were considered and each is ruled out by the printed values.

Among the three printed denominators (40, 25 and 65), no alternative reproduces any of the 58 printed percentages, so a different printed denominator cannot explain a cell. The check did not test denominators that are not printed, such as a block-level subtotal that omits unanswered items; none was needed, because every printed percentage fits its full column n.

The Results statement "73.8% were between 18 and 49 years of age" has no printed count. Table 1 gives the three bands 18-29 (12), 30-39 (19) and 40-49 (17), which sum to 48. Then 48 divided by 65 equals 73.85 percent, which rounds to the printed 73.8 at one decimal. This derived value is reported but not sealed, because the 48 is a sum of three printed counts and not a printed count of its own.

The Methods state that the sample was split "to include an equal split of those with 1 or ≥ 2 antibiotics" and "an equal split of those treated for a single or recurrent uUTIs." Table 1 prints 33 participants with one course and 32 with more than one course, which is near-equal. The recurrent split cannot be tested from Table 1, because the table divides uUTI counts at 2 or fewer versus more than 2 in the past year, while the Methods define recurrence as at least two episodes within six months or three within a year. This item is reported as inconclusive.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed counts and percentages in Table 1, the Results recruitment funnel and the Results site split. It does not assess the qualitative analysis, the thematic coding, the interview guide or any conclusion drawn from the themes. The supplementary interview guide was not retrieved, so nothing in it was checked. The study states that its datasets are not publicly available, so no row-level data were available to test.

The sample is purposive and its size is small for percentages; the percentages describe the 65 interviewed participants and are not population estimates. The authors state that participants were drawn from a variety of settings and are not necessarily representative, and that sociodemographic data such as income and education were not collected. The verdict does not extend to those populations.
