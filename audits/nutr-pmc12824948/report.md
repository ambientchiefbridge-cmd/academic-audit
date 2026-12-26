# Audit Report: Impact of Delayed HIV Diagnosis and Treatment on Dementia Risk in Later Life

- Work ID: `nutr-pmc12824948`
- Track: `nutrition-epi`
- DOI: see `work_meta` in `proof.json`
- PMCID: `PMC12824948`
- Journal: as recorded in `work_meta`

## Target Work & Canonical Source Anchors

- `pmc_pmc12824948` (`jats_xml`): the PubMed Central full-text record for PMC12824948 (SHA-256 as recorded in `source_snapshot.json`)

The article reports a cohort of 21,354 adults with HIV on antiretroviral therapy, drawn from a health plan, followed for incident dementia. The exposure of interest is late diagnosis or late treatment, indicated by low pre-treatment CD4 counts. The cached JATS XML contains one table, Table 1 (characteristics of the study population at baseline), with a single column of counts and percentages against the total N = 21 354. Its footnotes define neighborhood-level education, substance use disorder and the baseline CD4 window. Supplementary tables and the figure image were not retrieved for this audit.

## Audited Claims & Verbatim Quotes

Claims tested:

1. Study size. The Results text states that the study included 21 354 people with HIV. Table 1 prints N = 21 354 in its header.
2. Partition counts. Each category block in Table 1 (year of diagnosis, current CD4, lowest pre-treatment CD4, HIV RNA, and race/ethnicity) is a mutually exclusive partition of the cohort. The counts in each block should sum to N.
3. Printed percentages. Each count is printed with its percentage of N.
4. Text against table. The Results text gives 87 percent men, 46 percent White, 23 percent Black, 21 percent Hispanic, 4 percent Asian, 6 percent other or unknown, 41 percent with a history of smoking, 15 percent with a substance use disorder, and a mean age of 54 years. These were compared with Table 1 at the precision the text uses.

The table rows used as quotations are the partition windows for each block and the N header. Each check in proof.json carries the verbatim window and the header.

## Deterministic Forensic Verification

Rows run: Table 1 has 28 percentage rows across five multi-category blocks (race/ethnicity, year of diagnosis, current CD4, lowest pre-treatment CD4, HIV RNA) plus one binary row (sex) and the single-category rows for education, smoking, substance use, cardiovascular disease, hypertension, diabetes, depression and hepatitis C. The partition-count kernel (denominator conservation) was run on four partitions: year of diagnosis (3 groups), lowest pre-treatment CD4 (3), HIV RNA (4) and current CD4 (4). All four sum exactly to 21,354 and all four are sealed as REPRODUCED_CLEAN.

Every one of the 28 percentages was recomputed against N = 21,354 by hand. Twenty-seven reproduce at the printed one-decimal precision. One does not: the White, non-Hispanic row prints 46.3 percent, while 9,876 of 21,354 is 46.249 percent, which rounds to 46.2. The printed race percentages (46.3, 22.7, 21.1, 4.0, 5.9) sum to 100.0 only with the 46.3 value, which is consistent with rounding adjusted to force a total of 100. This row was not sealed. A percentage check needs the denominator 21,354 as a bound token, and the cached text prints it only as "21 354" with a space, which the gate cannot bind; no two printed counts sum to 21,354, so the sum operation is not available either.

The cardiovascular disease row prints its count as "1.308" (6.1). The count is printed with a decimal point. The printed 6.1 percent matches 1,308 of 21,354 (6.13 percent), so the likely intended count is 1,308, but a decimal count cannot be bound as an integer and it was not sealed.

Text against table. The text percentages agree with Table 1 at integer rounding: 87.0 gives 87 percent men; 46.3 gives 46 percent White; 22.7 gives 23 percent Black; 21.1 gives 21 percent Hispanic; 4.0 gives 4 percent Asian; 5.9 gives 6 percent other or unknown; 40.9 gives 41 percent smoking; 14.9 gives 15 percent substance use disorder; 53.8 gives a mean age of 54. These comparisons were made by hand and are not sealed.

Results percentages. One further sealed check covers three percentages in the Results text: 117 of 618 (18.9), 595 of 618 (96.3) and 6,378 of 6,476 (98.5). All three reproduce.

Count of runs and seals: 4 partition-count runs and 1 percentage check, all 5 sealed as REPRODUCED_CLEAN. 28 percentages recomputed by hand, 27 reproduce at printed precision, 1 does not (listed above). One printed count with a decimal point is listed above. The hand-checked text comparisons are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four partition blocks that were sealed and the two unsealed items. For the race row, the exact value 9,876 / 21,354 = 46.249 percent is the printed value's counterfactual: at 46.2 percent the five race percentages would sum to 99.9 rather than 100.0. That may be why 46.3 is printed, but the paper does not say so. No other counterfactual value is needed, because the sealed partitions reproduce.

For the cardiovascular row, 1,308 / 21,354 = 6.125 percent rounds to 6.1, the printed value. A count of 1.308 cannot be a number of people, so the printed count is treated as an unsealed typographical item.

Partition sums: year of diagnosis 9,324 + 10,209 + 1,821 = 21,354; lowest pre-treatment CD4 5,891 + 8,987 + 6,476 = 21,354; HIV RNA 16,713 + 1,537 + 2,489 + 615 = 21,354; current CD4 11,363 + 6,887 + 2,351 + 753 = 21,354. Race/ethnicity 9,876 + 4,856 + 4,511 + 861 + 1,250 = 21,354 also sums exactly, but its percentage row is open, so it is not sealed.

## Falsification Checks & Alternative Explanations

Alternative denominators. The percentages were tested against N = 21,354 from the Table 1 header. The partition counts sum to that N without any declared missing or excluded group, so no alternative denominator explains the sealed partitions. The Current CD4 partition includes an explicit Unknown category (753), and the HIV RNA partition includes an Unknown category (615), so the partitions are complete without an undeclared missing-data denominator.

Rounding. For the race row, a rounding explanation is the only one tested. It is outside half a unit at one decimal (0.051 against 0.05), so it is not a genuine non-finding under the kernel's tolerance. It was not sealed because the denominator cannot be bound.

Decimal count. If the printed "1.308" were a decimal point in a thousands separator, the count would be 1,308 and the percentage would reproduce. This alternative is the most likely and is recorded as unsealed rather than assumed.

Items not testable. Mean age (53.8, SD 5.6), duration of HIV (12.4, SD 9.0) and prior-year healthcare encounters (8.9, SD 10.5) have no subgroup values in the table, so no weighted-mean conservation check can be run. The dementia hazard ratios and their confidence intervals depend on participant-level data that were not retrieved, so they were not recomputed. By hand, the five hazard ratios in the Results text sit at the log-scale midpoint of their printed intervals within rounding (for example 1.33 with 1.13 to 1.57).

## Limitations & Scope of Verdict

The verdict covers the Table 1 counts and percentages and the text sentences that restate them, all from the cached JATS XML. The five sealed checks cover four partitions and three Results percentages. Two printed items are not sealed: the race percentage for White, non-Hispanic (46.3 printed, 46.249 exact) and the cardiovascular count printed as 1.308. Both are listed above with the reason they could not be bound. The remaining percentages were checked by hand and reproduce at printed precision, but they are not kernel-sealed because the denominator cannot be bound. The dementia risk estimates, the model specification, and the supplementary tables were not tested.
