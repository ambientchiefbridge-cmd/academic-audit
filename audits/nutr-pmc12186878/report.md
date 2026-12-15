# Audit Report: Adolescent awareness and experience of the pubertal changes: A qualitative study from Rwanda

- Work ID: `nutr-pmc12186878`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0325502`
- PMCID: `PMC12186878`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

- `pmc_pmc12186878` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12186878&retmode=xml` (SHA-256: `9d70a2e9604d795ea3bea11f548c26a21c94128700d56b0710f52f8eceda5069`)

The paper is a qualitative study of school-going adolescents in the Eastern province of Rwanda. The Methods state that the study "was conducted with 120 school-going adolescent girls and boys" and that 12 focus group discussions were held in six secondary schools, with data analysed by deductive thematic analysis in Dedoose. The only numeric content is Table 1 (participant demographic counts and percentages, six blocks, each printed with a total of 118) and Table 2 (themes and subthemes, which are not numeric). Table 1 was the only object recomputed. No figure images and no supplementary tables were used for any value in this report.

## Audited Claims & Verbatim Quotes

The audit tested whether each Table 1 block's counts sum to its printed total and whether the printed percentages reproduce from those counts. Verbatim Table 1 text used for the age block: "Age in years 13.00 5 4.2 14.00 19 16.1 15.00 14 11.9 16.00 30 25.4 17.00 26 22.0 18.00 24 20.3 Total 118 100.0". Verbatim Table 1 text used for the year-of-study block: "Year of study 1.00 39 33.1 2.00 33 28.0 3.00 19 16.1 4.00 9 7.6 5.00 13 11.0 6.00 5 4.2 Total 118 100.0". The residence, caregiver, and religion blocks were tested the same way.

The Methods sentence that fixes the analysed sample is: "This resulted in 120 participants from three districts selected for this study." Table 1 uses 118 as the total in every block. This difference is discussed under the falsification checks.

## Deterministic Forensic Verification

Six checks were run, one per Table 1 block, and each returned REPRODUCED_CLEAN.

- chk-1 (age in years, six categories): counts 5, 19, 14, 30, 26, and 24 sum to 118. The six printed percentages (4.2, 16.1, 11.9, 25.4, 22.0, 20.3) each reproduce on a denominator of 118. Their printed sum is 99.9 (derived), against a printed total of 100.0; the unrounded shares sum to 100.0 (derived), so the gap is rounding.
- chk-2 (year of study, six categories): counts 39, 33, 19, 9, 13, and 5 sum to 118. All six printed percentages reproduce, and they sum to 100.0.
- chk-3 (residence during the class period, two categories): counts 68 and 50 sum to 118. Printed percentages 57.6 and 42.4 reproduce and sum to 100.0.
- chk-4 (residence during holidays, two categories): counts 72 and 46 sum to 118. Printed percentages 61.0 and 39.0 reproduce and sum to 100.0.
- chk-5 (caregiver profile, four categories): counts 67, 46, 2, and 3 sum to 118. Printed percentages 56.8, 39.0, 1.7, and 2.5 reproduce and sum to 100.0.
- chk-6 (religion, two categories): counts 102 and 16 sum to 118. Printed percentages 86.4 and 13.6 reproduce and sum to 100.0.

Across the 22 printed percentages, the largest absolute difference between the derived share on 118 and the printed value is 0.049 percentage points (derived). Each check was run as a single-row count table with the printed total as the row total, so the check tests the count sum and each percentage. No inferential test is printed in Table 1, so no p-value was recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path the audit followed: the printed counts in each Table 1 block, the single denominator of 118 that the percentages use, and the comparison against the 120 stated in the Methods. No printed count or percentage failed, so no counterfactual value was needed to reproduce a reported figure.

Sensitivity thresholds were derived from the kernel tolerance. A one-decimal percentage has a half-unit of 0.05 points, and a row flags only when the derived and printed values differ by more than 2 x half-unit, which is 0.10 points. The largest observed difference on 118 is 0.049, so no row approaches the threshold. If the denominator were 120, the Methods figure, then 17 of the 22 printed percentages would differ from the derived share by more than 0.10 points (derived). For example, 39 of 120 is 32.5 percent (derived), against the printed 33.1 percent. The printed percentages therefore reproduce on 118 and not on 120.

## Falsification Checks & Alternative Explanations

Each check cites the Methods sentence that fixes the sample: "This resulted in 120 participants from three districts selected for this study." The Table 1 blocks are descriptive counts, so no test of association is involved and no test-based methods quote was needed beyond the sample statement.

Alternative explanations for the 120 versus 118 difference were considered. The first is that two participants had demographic information that was not recorded and so do not appear in any Table 1 block. The second is that two participants were excluded after recruitment. The third is a reporting error in either the text or the table. The table is internally consistent on 118 in all six blocks, and the text gives 120 in the abstract and Methods. The paper does not state which explanation applies. Because the gap disappears under an undisclosed exclusion of two participants, it is recorded here as a discrepancy and is not counted as a finding.

Two further observations are recorded and not counted. The abstract states that the sample included "girls and boys," but Table 1 has no sex variable, so the sex composition cannot be checked from the printed tables. The age-block percentages sum to 99.9 because of rounding; the unrounded sum is 100.0 (derived).

## Limitations & Scope of Verdict

The verdict of REPRODUCED_CLEAN covers only the six Table 1 count-sum checks described above. It does not cover the qualitative analysis, the themes in Table 2, or the abstract's descriptive claims about awareness and experience, which cannot be recomputed from the printed material. The supplementary files reported by the precheck were not read. The audit did not check whether the 120 figure refers to participants or to focus-group attendance, because the paper does not define the unit. No cross-tabulation between blocks is printed, so no joint distribution was tested. The verdict makes no statement about whether the thematic analysis is accurate, complete, or representative of the schools that took part.
