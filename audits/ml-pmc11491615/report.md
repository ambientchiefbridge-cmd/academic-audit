# Audit Report: TrajVis: a visual clinical decision support system to translate artificial intelligence trajectory models in the precision management of chronic kidney disease.

- Work ID: `ml-pmc11491615`
- Track: `ml-compbio`
- DOI: `10.1093/jamia/ocae158`
- PMCID: `PMC11491615`
- Journal: Journal of the American Medical Informatics Association : JAMIA

## Target Work & Canonical Source Anchors

- `pmc_pmc11491615` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11491615&retmode=xml` (SHA-256: `3ebc2326b1ce5a30a61a4579fd9e99773237d45d0a1affff0369317a64066d23`)

The target is a 2024 JAMIA paper describing TrajVis, a web-based visual system that displays chronic kidney disease (CKD) trajectories produced by the DEPOT graph model, together with a case study and a user experience survey. The source used here is the JATS XML of the article as provided by PubMed Central. The article has two tables. Table 1 lists clinical features and contains no counts or percentages. Table 2, captioned "Characteristics of surveyed users.", reports the demographics of 17 survey respondents: sex, age group, healthcare experience and computing experience. The Methods-style passage in the survey section states: "A total of 17 participants were recruited for the survey through convenience sampling." The article's Figure 6 (survey results), its supplementary material (Method S1, Method S2, Box S1, Figure S1 and Figure S5) and its linked code repositories were not retrieved for this audit. Only the article's own text and tables were used; no outside numerical source enters any check.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages of Table 2 and the respondent total stated in the text. The table is reproduced in its flattened form in the source, from which the following passages were extracted for the checks:

- Table 2, Overall row: "Characteristics N % Overall 17 Gender Male 10 59 Female 7 41".
- Table 2, Age and Healthcare experience rows: "Age 18-25 2 12 26-35 9 53 36-45 3 17 46-55 2 12 Over 55 1 6 Healthcare experience No experience 3 17 <5 years 8 47 5-15 years 3 17 16-25 years 2 12 >25 years 1 6".
- Table 2, Computing experience rows: "Computing experience Yes 11 65 No 6 35".
- Text: "A total of 17 participants were recruited for the survey through convenience sampling."

The text also reports that "12 participants are very satisfied (score >= 6)" and that "half are comfortable" for clinicians without a computing background. Both statements refer to Figure 6, and neither is accompanied by a printed count or percentage in the text or tables, so they are described below but not tested.

## Deterministic Forensic Verification

Table 2 contains fourteen count rows with printed percentages. Each of them was recomputed as the count divided by 17, the respondent total printed in the Overall row and stated in the text, and rounded half-up to the printed number of decimals (zero). The results are:

| Row | Count | Exact value (%) | Rounded | Printed | Result |
| --- | ---: | ---: | ---: | ---: | --- |
| Male | 10 | 58.82 | 59 | 59 | reproduces |
| Female | 7 | 41.18 | 41 | 41 | reproduces |
| Age 18-25 | 2 | 11.76 | 12 | 12 | reproduces |
| Age 26-35 | 9 | 52.94 | 53 | 53 | reproduces |
| Age 36-45 | 3 | 17.65 | 18 | 17 | does not reproduce |
| Age 46-55 | 2 | 11.76 | 12 | 12 | reproduces |
| Age over 55 | 1 | 5.88 | 6 | 6 | reproduces |
| Experience, none | 3 | 17.65 | 18 | 17 | does not reproduce |
| Experience, under 5 years | 8 | 47.06 | 47 | 47 | reproduces |
| Experience, 5-15 years | 3 | 17.65 | 18 | 17 | does not reproduce |
| Experience, 16-25 years | 2 | 11.76 | 12 | 12 | reproduces |
| Experience, over 25 years | 1 | 5.88 | 6 | 6 | reproduces |
| Computing, yes | 11 | 64.71 | 65 | 65 | reproduces |
| Computing, no | 6 | 35.29 | 35 | 35 | reproduces |

Fourteen rows were run; eleven reproduce and three do not. The eleven passing rows were sealed as one check (chk-p1-table2-passing-rows, REPRODUCED_CLEAN). Each failing row was sealed as its own check: chk-f1-age-36-45-percent, chk-f2-no-experience-percent and chk-f3-5-15-years-percent, all classified as CONTINGENCY_MARGIN_IMPOSSIBILITY by the contingency kernel with the percentage-mismatch anomaly. The three failing rows differ from their exact values by 0.65 percentage points, which exceeds the half-unit rounding tolerance of 0.5 at zero decimals.

The count blocks reconcile to the printed total. Gender (10 + 7), age (2 + 9 + 3 + 2 + 1), healthcare experience (3 + 8 + 3 + 2 + 1) and computing experience (11 + 6) each sum to 17, which equals the printed N. The printed age percentages sum to 100. The printed healthcare experience percentages (17, 47, 17, 12, 6) sum to 99, while their exact values sum to 100 and their half-up roundings sum to 101.

No statistic was available to test with the nhst kernel. Neither table prints a t, F, chi-square, z, correlation, p value or confidence interval. The Methods mention Welch's t-test and chi-square tests for trajectory-feature associations, but no statistic, degree of freedom or p value for those tests is printed in the text or the tables, so nothing in the article can be recomputed from them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each failing row, the printed percentage was tested against the alternatives that the paper does not rule out. Three were examined.

First, a different denominator. No integer count out of 17 rounds to 17 percent: 2/17 is 11.76 percent and 3/17 is 17.65 percent. Among denominators from 3 to 199, only 18 makes 3 of N round to 17 percent, since 3/18 is 16.67 percent. Denominator 18 is excluded by the printed N of 17 in the Overall row and in the Methods sentence, and by the block sums of 17. With N = 18, only five of the fourteen printed percentages reproduce, so the alternative would contradict the other rows as well.

Second, truncation rather than rounding. Truncating 3/17 gives 17, as printed. Truncation fails eight other printed cells of the same table, including 10/17 (58.82 percent, printed 59) and 2/17 (11.76 percent, printed 12), so it is not the scheme the table uses.

Third, largest-remainder rounding, which forces a set of percentages to total 100. Applied to the age block it reproduces the printed values (12, 53, 17, 12, 6). Applied to the healthcare experience block it gives 18 for one of the two 17 percent cells, whereas the article prints both as 17. The scheme therefore does not reproduce the whole table, and it is not one of the accepted non-findings. The age-block row is retained as a finding for this reason, and its explanation is recorded in the check's counterfactual summary.

No count that reproduces 17 percent on the printed N exists, so the defect is in the printed percentage rather than in the count. The size of the discrepancy is 0.65 percentage points, and it would change none of the printed counts. Under the audit's tier scheme the three rows are classified as tier3_minor_rounding, and the headline impact is recorded as does_not_affect_headline, because the three rows are descriptive respondent demographics and the paper's claims about the tool do not depend on them.

## Falsification Checks & Alternative Explanations

The Table 2 caption is "Characteristics of surveyed users." and Table 2 has no footnote. The table prints no missing-response count, and the Methods sentence states the full sample of 17, so the denominator used for every row is the stated sample. The blocks that sum to 17 are the block totals, which makes a missing-data explanation unnecessary for the rows that reproduce.

The failing rows are siblings of rows that reproduce on the same denominator. The age block has four other rows that reproduce on 17 and the healthcare experience block has three others that do. A denominator that explains the failing rows but not their siblings is therefore excluded, as shown above.

A rounding explanation was tested in two forms, and neither clears the check. Truncation is rejected by eight sibling cells. Largest-remainder rounding is rejected for the healthcare block, which prints two cells of 3 of 17 as 17 and sums to 99. The check is sealed because the kernel tests each printed percentage against the half-up or half-even rounding of its exact value, and the paper states no other method for these percentages.

The text statements about Figure 6 were not tested. The claim that 12 participants are very satisfied is read from a figure image, and no printed number in the article gives the corresponding percentage. The statement that half of clinicians without computing experience are comfortable is likewise given without a count. Neither is a deterministic test, so both are recorded as inconclusive in the examination inventory.

The abstract prints no count or percentage from Table 2, so there is no abstract figure that could be compared with the table. The article states no p value or test result that could be compared with a table statistic.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED is limited to three percentages in Table 2 that do not equal the rounding of their counts over the stated N of 17. The verdict makes no claim about the TrajVis software, the DEPOT model, the case study or the survey ratings. Figure 6 and the supplementary material were not retrieved, so the survey ratings were not tested. The GitHub repositories linked from the article were not examined. The audit used the article's XML text and tables only. Neither the raw survey responses nor the respondent-level data are available in the article, so the counts cannot be checked against the underlying responses. Each finding is a discrepancy between printed percentages and printed counts. It does not establish how the percentages were produced, and it does not establish anything about the respondents beyond the printed table.

Results for the fourteen percentages are summarised as: 14 rows run, 11 passing, 3 failing, 4 checks sealed.
