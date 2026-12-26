# Audit Report: Social comparison and maladaptive emotion regulation are associated with poorer mental health in social media users.

- Work ID: `psyc-pmc13004860`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-026-40371-3`
- PMCID: `PMC13004860`
- Journal: Scientific Reports

## Target Work & Canonical Source Anchors

The target is a cross-sectional study of 1,707 adults in Spain (abstract) reporting correlations, gender and age-group comparisons, a MANCOVA on platform type and a path model linking social media time, social comparison and maladaptive emotion regulation to anxiety, depression and anger. The canonical source is the PMC JATS XML below, retrieved 2026-12-26. Supplementary material was not present in the cached source, and the PDF was not used for any value.

- `pmc_pmc13004860` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13004860&retmode=xml` (SHA-256: `c1451ce07e565e0fd0d84ba56310086ef950ca1adc20c25bed455a95a65769cb`)

The paper states two sample sizes. The abstract and the Methods sentence "made up of 1,707 participants" are one figure; the Sample section and the Results ("The final sample consisted of 1,700 participants") are the other. The Table 1 gender counts sum to 1,700. Raw survey data and the screen-time screenshots were not retrieved.

## Audited Claims & Verbatim Quotes

Claims checked against the printed tables: the sample description (Table 1), region and platform distributions (Tables 2 and 3), gender t tests (Table 4), age-group n values (Table 5), correlations (Table 6) and path estimates (Table 7).

- Methods: "The sample in this study was made up of 1,707 participants".
- Results: "The final sample consisted of 1,700 participants, with a balanced gender distribution".
- Results: "Concerning employment status, 67.6% were employed, 10.2% unemployed, 5.9% students, 12.8% retired, and 3.5% neither working nor studying."
- Table 1: "Employed 1149 67.63% Unemployed 234 10.20%".
- Table 2: "Andalucia 151 153 305 17.90%".
- Table 3: "Others 14 8 23 1.30%".

## Deterministic Forensic Verification

Percentages. The Results text prints the sample percentages at one decimal, and the tables print the same values with an added zero (49.6 and 49.60). The rows were therefore tested at one decimal against the final sample of 1,700. Both gender rows, all four education rows, three of four age rows, three of five employment rows, six of seven income rows and ten of eleven platform rows reproduce. Five values do not:

| Row | Count | Printed % | Count over 1,700 (derived) |
|---|---:|---:|---:|
| Unemployed | 234 | 10.2 | 13.76 |
| Age 16-30 | 365 | 21.4 | 21.47 |
| Income over 5,000 | 69 | 4.0 | 4.06 |
| Platform Others | 23 | 1.3 | 1.35 |
| Employed (two decimals) | 1,149 | 67.63 | 67.59 |

The employed value is the only table percentage that does not end in a zero, so it is tested at two decimals. Its one-decimal form in the text (67.6) reproduces.

Count sums. Six blocks sum to more than the sample they describe: employment 1,760, age 1,701, education 1,701 and platform 1,702, each against 1,700; the female platform cells, 859 against 857 women; and the age-group n values for depression in Table 5, 1,706 against 1,700. The last four values are printed again for anxiety, maladaptive emotion regulation and social comparison. Two table rows do not add up across gender: Andalucia (151 + 153 = 304 against 305) and platform Others (14 + 8 = 22 against 23).

Age groups. Three groups are larger in Table 5 than in Table 1: 383 against 365 for ages 16-30, 398 against 371 for ages 31-43, and 446 against 433 for ages 44-55. The oldest group is smaller, 479 against 532.

Sample size. The Methods and abstract print 1,707 participants and the Results print a final sample of 1,700. The t tests for depression, anxiety, maladaptive emotion regulation and social comparison print 1,705 df, which is 1,707 - 2 and is above the maximum of 1,698 for 1,700 participants.

Values that reproduce. The p values of the anger and time-use t tests and of the two goodness-of-fit tests (gender and age group) follow from the printed statistics and df. By hand, all six t statistics equal the mean difference over its standard error within rounding, all nine path estimates agree with their printed intervals and z values, and all 21 correlations support their printed stars.

Sealed: 31 checks, of which 21 are findings (5 percentages, 6 count sums, 2 table rows, 4 matched counts and 4 df) and 10 reproduce (6 percentage blocks, 2 t tests and 2 chi-square tests).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Some of the mismatches close with one changed count. With 174 unemployed instead of 234, the employment block sums to 1,700 and the percentage is 10.24. With 364 people aged 16-30 instead of 365, the age block sums to 1,700 and the percentage is 21.41. With 22 in the platform row Others, its gender cells add up and the percentage is 1.29. With 304 in Andalucia, its gender cells add up. These are derived values and candidate readings only; the paper does not print corrected counts.

The sample-size findings point to two versions of the data. The goodness-of-fit statistic for age, 13.70, is what the Table 5 group sizes (383, 398, 446 and 479) give against equal expected counts (13.695, derived). The Table 1 group sizes give 42.40 (derived). The analyses therefore appear to use the group sizes of Table 5 and not those of Table 1. The paper does not explain the difference.

None of these changes alters a printed test decision. The path estimates and correlations are printed separately from the sample tables and are consistent within themselves.

## Falsification Checks & Alternative Explanations

- Another denominator. The five failing percentages were tried on 1,700, on their own block sum and on 1,707. The unemployed and employed values fail on all three. The other three values fail on 1,700 and on their block sum. They would round correctly on 1,707, but most other rows of the same blocks do not reproduce on 1,707 (for example ages 44-55, 433 over 1,707 = 25.37 against 25.5, and WhatsApp, 771 over 1,707 = 45.17 against 45.4), and the text states the percentages for the final sample of 1,700. The base of 1,707 is therefore not supported.
- Missing answers. Missing answers make a block smaller than the sample. Every sealed sum is larger than the sample, so missing answers do not explain it.
- Multiple answers. The employment, age, education and platform percentages each total about 100, and the Results describe the platform as the "primary platform", so the blocks are single-choice.
- Invalid questionnaires. Seven responses may have been removed between the 1,707 and 1,700 counts. The paper does not say so, and the printed df show tests run on 1,707 cases.
- Different df rules. Missing data or a correction for unequal variances would lower the df. The printed 1,705 is too high for 1,700 participants, so neither explains it.

Not sealed, with reasons:

- Region percentages. The region gender cells sum to 842 and 855, or 1,697 in total, and nothing in the paper rules out missing regions. All seventeen percentages reproduce on 1,697 when Andalucia is taken as 304. Balearic Islands, Catalonia and Madrid miss on 1,700 by less than 0.03 beyond rounding, and this is explained by the smaller base.
- Region totals (1,698, and 842 men and 855 women) and male platform cells (842 against 843). These are shortfalls that missing answers could produce.
- The anger and time-use df (1,689 and 1,615). They are lower than the sample allows, which missing answers explain. Table 5 n values for these outcomes sum to 1,690 and 1,616, one less than the df imply; a missing age could account for this.
- Path-model RMSEA, printed as 0.108. The printed chi-square of 59.00 on 3 df gives 0.105 at 1,700 participants and 0.108 at 1,616 (derived). The N of the model is not printed.
- Multivariate tests. The models are not fully described.
- "A minimum of 90 interviews per region". Twelve of the seventeen printed region counts are below 90. No check type covers a sampling minimum.

## Limitations & Scope of Verdict

The verdict covers the printed text and tables of the cached JATS XML. The raw survey data and the screen-time screenshots were not retrieved, so the audit cannot show which of two conflicting counts is correct or how a difference arose. Figures were not read.

The verdict is FINDING_CONFIRMED because printed counts, percentages and sample sizes conflict with each other. Most of the differences are one to seven participants. The largest are the unemployed row, with a gap of 60 people, and the age-group sizes. The findings are recorded as not affecting the headline, because the main conclusion rests on the path estimates and correlations, which are consistent with their printed standard errors, intervals and stars. The audit does not confirm the path model itself, which cannot be refitted from printed values.
