# Audit Report: Childhood Loss and AD/HD: Program Implications for Education Administrators

- Work ID: `educ-ej1055019`
- Track: `education-policy`
- DOI: ``
- PMCID: ``
- Journal: Administrative Issues Journal: Education, Practice, and Research

## Target Work & Canonical Source Anchors

- `pdf_educ-ej1055019` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ1055019.pdf` (SHA-256: `0a1b5c9f7d1d903e2004f7278c0e44252faf4e2614b1dcc5cfa86de3d2c8bc75`)

This is a 2011 article in Administrative Issues Journal, 11 pages, with a two-author byline. The cached open-access PDF is the only source used. It is the canonical anchor for every quotation below. The article reports a parent-completed survey of 1,755 children in Central Texas, with ages reported from 1 to 19, and two analyses: a chi-square test of childhood loss against a parent-reported AD/HD diagnosis, and a binary logistic regression on the number of losses. The paper prints no tables. Every statistic is in running text on pages 4 and 5, so the figures checked here are the printed sentences themselves.

## Audited Claims & Verbatim Quotes

The article makes four quantitative claims that this audit tested with a deterministic kernel check:

1. Prevalence of AD/HD: "One hundred eighty one children (10.2%) were diagnosed with AD/ HD" (page 4), in a sample described as "1755 elementary age children" (page 1).
2. Age-band share: "Of the 131 children with AD/ HD for whom ages were provided, 77.2% of the children were diagnosed between the ages of five and nine" (page 4).
3. Age-band share: "Only 10.8 percent of children diagnosed with AD/HD were older than nine years of age" (page 4), in the same paragraph as the 131 denominator, which the paper restates as "The 131 children in this study who were diagnosed with AD/HD, and whose age at diagnosis was provided" (page 4).
4. Association statistics: "Pearson chi-square significance of .000 (χ2=21.94; p<.05)" and "B (1) =1.259; p=.015" with an odds-ratio interval of 1.05 to 1.52 (page 5).

The cell counts "the actual count was only 55" (page 4) and "the actual count (126)" (page 5) and the expected counts 84.8 and 96.2 are also printed in the running text.

## Deterministic Forensic Verification

Three kernel checks were sealed. All three fail, so the verdict is FINDING_CONFIRMED.

- chk-1, contingency (one-way, prevalence). The count 181 is the printed sum of the two printed actual counts, 55 and 126, and is printed in words in the sentence above. The denominator is the printed sample of 1755. 181 / 1755 = 10.31%, which rounds to 10.3 at one decimal. The printed value is 10.2. The check fails.
- chk-2, GRIM (n = 131, printed 77.2%). The only integer counts near the printed value give 101 / 131 = 77.10% and 102 / 131 = 77.86%. No integer count gives 77.2% at n = 131. The check fails.
- chk-3, GRIM (n = 131, printed 10.8%). 14 / 131 = 10.69%, which rounds to 10.7%. 13 / 131 and 15 / 131 give 9.92% and 11.45%. The check fails.

Rows run: eight. Three were sealed and five were computed by hand and left unsealed: the chi-square statistic, the odds-ratio p-value, the grade percentages, the sex percentages and the loss-count arithmetic. The examination inventory in the bundle lists eleven claims in total, with a status and reason for each.

The chi-square statistic was not sealed. Its one degree of freedom is printed in words ("with one degree of freedom"), and a word cannot be bound to a numeric input. The printed expected counts 84.8 and 96.2, with N = 1755 and 181 children with AD/HD, imply a loss row of 932 or 933 children. The two-by-two cells that follow from that row give chi-square values of 22.08 (row 932) and 21.93 (row 933). Neither matches the printed 21.94 exactly.

The odds-ratio p-value was not sealed. The paper prints an interval of 1.05 to 1.52 and a coefficient of .231 in the text, with no standard error or t statistic. The standard error implied by the interval is 0.0944 and gives a two-sided p of about .014. That standard error is derived, so the check is not substantive.

Grade percentages: 222 (13.3%), 217 (13%) and 204 (12.2%) reproduce on one common denominator between about 1666 and 1675. The paper does not state that denominator and prints 1755 as the sample. Against 1755 the three values are 12.6%, 12.4% and 11.6%. Because the denominator is not stated, these rows are unsealed.

Sex percentages: 49.6% female and 47.4% male are followed by "the remaining four percent missing data". 100 - 49.6 - 47.4 = 3.0 percentage points, and the half-unit rounding bounds (2.9 to 3.1) exclude 4. No counts are printed for sex, and no kernel mode tests a percentage-only partition, so the row is unsealed.

Loss counts: the text reports "Seven hundred thirty five losses" and a mean of 1.84 losses among children with a loss. That implies 399 or 400 children with a loss. The printed expected counts imply 932 or 933 children with a loss. Each child with a loss has at least one loss, so the two statements cannot both be true. The paper does not reconcile them. This is listed as unsealed because the implied count is derived, and no kernel mode compares a derived total with a printed mean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values: 181, 10.2, 1755, 131, 77.2, 10.8, 55, 126, 21.94, 1.05, 1.52, 0.231, 735, 1.84.
Derived values: 181 as 55 + 126; 10.31% as 181 / 1755; 77.10% and 102 / 131 = 77.86%; 10.69% as 14 / 131; 399 to 400 as 735 / 1.84; 932 to 933 from the expected counts.
Read from a figure image: none. The paper contains no figure images.

Rounding bounds. For chk-1 the count of 181 is exact, so the half-unit tolerance of the printed 10.2 is 10.15 to 10.25, and 10.31 lies outside it. For chk-2 and chk-3 the tolerances are 77.15 to 77.25 and 10.75 to 10.85, and neither 77.10 nor 10.69 lies inside. The printed values reproduce only at other denominators. The printed 10.2 reproduces with 179 children out of 1755 (10.20%), or with 181 children out of a denominator between about 1766 and 1783. The denominators nearest to 131 that reproduce the printed 77.2 are 127 and 136; those nearest that reproduce the printed 10.8 are 130 and 139. No single denominator of 131 or below reproduces both values; the smallest that does is 158. None of these denominators is printed in the paper. The printed 10.8 also fails at the other printed AD/HD count of 181, where 19 / 181 = 10.50% and 20 / 181 = 11.05%.

Constant 100. Converting a printed percentage to a proportion for the GRIM check needs the constant 100. The paper prints no 100 anywhere in the cached text. The GRIM parameter reported_mean is therefore not source-bound for chk-2 and chk-3. The printed percentages, the printed n of 131 and the integer-count arithmetic are the only inputs, and n is bound to its printed token.

## Falsification Checks & Alternative Explanations

Each sealed check was rerun under the alternative denominators that the paper does not rule out. For chk-1 the alternatives are 179 children, or a denominator between about 1766 and 1783. For chk-2 the nearest are n = 127 and 136. For chk-3 the nearest are n = 130 and 139, and the printed 181 was also tried. None of these is printed or footnoted, and none is a subgroup denominator explained in the text, so none clears the check.

The paper does disclose missing data, but only for sex ("the remaining four percent missing data"). The age paragraph states its own denominator, the 131 children whose age was provided. That denominator is the one used for chk-2 and chk-3. The paper prints no table or footnote, so the missing-data footnote quoted in the contingency check is the sentence above about sex. It does not describe the AD/HD denominator.

Alternative explanations for the rounding misses are a truncation rather than rounding, a different denominator for the age percentages, or a different count of AD/HD cases. None is stated in the paper, so none is treated as a benign explanation here. The paper also prints that 115 children were age five or older, and 101 + 14 = 115 (derived), which supports 131 as the denominator and 101 and 14 as the counts. Each would change the denominator and would be a new sealed rerun.

The association result (chi-square 21.94 and an odds ratio of about 1.26) is not affected by these three sealed rows, and the paper's conclusion does not rely on the one-decimal percentages. The unsealed loss-count conflict does bear on the description of the sample and is reported here for that reason.

## Limitations & Scope of Verdict

The verdict covers the three sealed rows only. The chi-square, the odds-ratio p-value and the loss-count conflict could not be recomputed exactly: the paper prints no table, the degree of freedom appears in words, and no standard error is printed. The raw survey data were not retrieved, so no reanalysis of the association is attempted. The supplement is not available. The severity tier is tier3_minor_rounding, and the headline impact is does_not_affect_headline, because the sealed rows are one-decimal percentages that the paper's main conclusions do not depend on. The unsealed loss-count conflict between 735 losses and the implied loss group is a text-internal discrepancy; it is not sealed because no kernel mode compares it directly.
