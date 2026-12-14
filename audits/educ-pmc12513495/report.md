# Audit Report: The Experiences of Students with Concealable Muslim Identities During Peer Interactions in Undergraduate Biology Courses.

- Work ID: `educ-pmc12513495`
- Track: `education-policy`
- DOI: `10.1187/cbe.24-10-0249`
- PMCID: `PMC12513495`
- Journal: CBE—Life Sciences Education

## Target Work & Canonical Source Anchors

- `pmc_pmc12513495` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12513495&retmode=xml` (SHA-256: `7edada767c4dfc082b9c529e55b32ad80ec472d6263a52a996246b14cb832329`)

The target paper, by Edwards and co-authors, reports a qualitative interview study. It was received 2024-10-11, accepted 2025-07-31, and published 2025-12-01. The study interviewed 12 undergraduate students who identify as Muslim and whose Muslim identity is concealable. The canonical source is the JATS XML full text retrieved through the NCBI E-utilities endpoint listed above. The full text contains two tables and one figure. The precheck reports one supplement file and one figure blob. The figure was not read at pixel level, and no value in this report is taken from it. The reference-level citation lookup returned HTTP 429 (Too Many Requests), so no reference was checked against an external registry in this pass.

## Audited Claims & Verbatim Quotes

The Table 2 caption reads "TABLE 2. Aggregated demographics of participants (n = 12)." The sample size is also stated in Methods: "In total, she conducted 12 interviews with students who had concealable Muslim identities." This Methods sentence is the anchor for the denominator used in every check below.

The Results text restates two of the Table 2 proportions. It reads "The majority of students in our sample were women (67%) and in their third or fourth year of their undergraduate program (75%)." It also reads "most said that they fully accepted evolution (58%)." Each figure is a rounding of a Table 2 count over 12. Woman 8 of 12 gives 66.7, which rounds to 67. Third plus fourth year gives 3 plus 6 of 12, or 75.0. Accepts evolution 7 of 12 gives 58.3, which rounds to 58. These text values are derived from the Table 2 counts and were not counted as separate checks.

Printed values used in this audit are the eight Table 2 count groups and their printed percentages, the caption total of n = 12, and the Methods sample size. Values derived by the audit are the group totals, the recomputed percentages, and the absolute differences from the printed values. No value was read off a figure image.

## Deterministic Forensic Verification

Eight `contingency` checks were run, one per Table 2 variable group: Gender, Race/Ethnicity, Parent Education, Muslim Denomination, View of Evolution, Year in school, Politics, and Intended Career. Each check entered the group's printed counts as a single-row table, the printed total of 12 as the row total, and each printed percentage as a count over denominator 12 at one-decimal precision. Every group sums to 12, so the row-total reconciliation passed in all eight groups. The kernel's chi-square and Fisher tests need at least two rows and two columns, so they were not applied. The checks therefore test count-sum reconciliation and percentage reproduction only.

All 24 printed percentages reproduce. The recomputed value for each is 100 times the count divided by 12, rounded half-up to one decimal. The largest absolute difference between a derived value and its printed value is 0.033 percentage points, found in the Gender, Race/Ethnicity, Denomination, Evolution, Politics, and Career groups. In the Parent Education and Year in school groups the derived values are exact (25.0, 75.0, 50.0). Each printed value lies within the rounding interval of its derived value. For example, the printed 33.3 covers the interval 33.25 to 33.35, and the derived 33.333 falls inside it.

The averages on the Table 2 margin, Average Islam-Specific Religiosity 3.68/5 and Average General Religiosity 4.04/5, were not checked. The paper prints no item-level responses, so a mean and its precision cannot be recomputed from the printed material.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity to rounding: the kernel flags a printed percentage only when the derived and printed values differ by more than two times the half-unit of the printed precision. At one decimal the half-unit is 0.05 points, so the flag threshold is 0.10 points. No printed percentage in this paper exceeds the 0.033-point maximum difference, so none comes near the flag threshold.

Sensitivity to denominator: two groups contain a decline-to-answer category. If the denominator were reduced to 11 by dropping that one respondent, the printed Denomination and Politics values would not reproduce. Sunni would be 72.7 against a printed 66.7, and Liberal would be 36.4 against a printed 33.3. Moderate would be 45.5 against 41.7, and Conservative would be 18.2 against 16.7. The printed denominator of 12, which keeps the decline category, is the one that reproduces. This is a derived result, not a printed one.

Sensitivity to a single respondent: at n = 12 one respondent moves a percentage by 8.3 points. For example, reclassifying one Woman as Man would give 58.3 and 41.7 in place of the printed 66.7 and 33.3. The audit reports this only to describe the resolution of the table, not as a discrepancy.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the printed percentages use a different denominator. The denominator-11 test above rules this out for the two groups that contain a decline category. For the six groups with no decline category, the denominator of 12 is the only one consistent with the printed counts.

The second alternative explanation is that the repeated values reflect copied rows. The tuple of count 1 and percentage 8.3 appears four times: White in Race/Ethnicity, Neither and Decline in Muslim Denomination, and Decline in Politics. Likewise the tuple of count 3 and percentage 25.0 appears several times. These are different variables, and each value follows directly from 1 divided by 12 or 3 divided by 12. No whole row is duplicated, so no cloned-tuple concern was recorded.

The third alternative explanation is a wording difference. The Results text says students "fully accepted evolution," while Table 2 labels the category "Accepts evolution." The numbers agree, so this is a label difference and not a numeric discrepancy. It was not counted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the internal arithmetic of the printed Table 2 counts and percentages and the Methods sample-size sentence. It rests on eight substantive count-sum checks. It does not assess the qualitative coding, the thematic findings, the interview protocol, the wording of Table 1, or whether the study's conclusions follow from the data. The paper prints no inferential tests, so no p-value was recomputed. The two printed average religiosity scores were not checked. Figure 1 was not read at pixel level, and the supplement file identified by precheck was not retrieved. Citation-level integrity checks were not completed because the lookup returned HTTP 429. The verdict describes only what was recomputed from the printed material.
