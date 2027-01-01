# Audit Report: Teaching the Tough Topics: Fostering Ideological Awareness through the Inclusion of Societally Impactful Topics in Introductory Biology

- Work ID: `educ-pmc8715773`
- Track: `education-policy`
- DOI: `10.1187/cbe.21-04-0100`
- PMCID: `PMC8715773`
- Journal: CBE Life Sciences Education (2021)

## Target Work & Canonical Source Anchors

The audited article compares two sections of a non-major introductory biology course at one public university, taught in fall 2020. One section received a three-module "ideological awareness" curriculum and the other received the traditional materials. The article reports that the two sections enrolled 55 (ideological awareness section) and 56 (traditional section) students, and that 51 and 38 students took part in the pre-course survey, the post-course survey or both. Those counts are the group sizes used in the demographic table (Table 2).

The canonical source is the PMC JATS XML for PMC8715773, cached with the digest recorded in `source_snapshot.json`. The article's six figures were not read for this audit, so figure-based percentages are untested. The Supplemental Materials (survey instruments) were not retrieved.

## Audited Claims & Verbatim Quotes

The audited numbers are the 38 printed percentages in Table 2 (22 in the ideological awareness column, with N = 51, and 16 in the traditional column, with N = 38), and four text percentages that state response rates against printed enrollments of 55 and 56. The Methods state: "The response rate on the pre-course survey was an average of 75% between the two sections (traditional curriculum = 65%; IA curriculum = 87%)". The Results and Discussion state that students who took part in the modules named scientists from minoritized backgrounds at a "300% increase" (Abstract), a "3-fold increase, or an increase of approximately 20.4%" (Results) and "three times more likely" (Discussion).

## Deterministic Forensic Verification

Every Table 2 percentage was tested against its printed group size with the grim test (one decimal for most cells; zero decimals for the traditional "Sophomore 50%" and "Non-biology science field 21%" cells). A printed percentage passes when some whole-number count out of the printed n rounds to it at the printed decimal. Where no count at the printed n works, the test was repeated for every smaller base from 1 to n, as the audit rules require, and a failure that survives that test is sealed.

Of the 38 Table 2 percentages, 30 pass and 8 fail. The eight failing values are: ideological awareness column (N = 51), Asian/Pacific Islander 1.9%, Native American or American Indian 1.9%, Senior 1.9%, Prefer not to disclose 1.9%, first-generation Unsure 1.9%, and Non-biology science field 13.8%; traditional column (N = 38), Freshman 5.2% and first-generation Unsure 10.1%. Each of the five 1.9% cells is one student out of 51, which is 1.96% and rounds to 2.0%, and none of the bases from 1 to 51 gives 1.9% within half a unit. The traditional Freshman cell is 2 of 38 (5.26%, printed 5.2%), and the Unsure cell is 4 of 38 (10.53%, printed 10.1%); no base from 1 to 38 gives either printed value.

The Table 2 blocks also reconcile on their own counts. For example, the ideological awareness major block is 3 + 7 + 36 + 5 = 51 with 7 in the Non-biology row, and the printed percentages of that block sum to 100.1 (5.9 + 13.8 + 70.6 + 9.8), which becomes 100.0 with the count-consistent value 13.7. The ideological awareness first-generation block counts 37 + 13 + 1 = 51 and sums to 99.9 as printed; the traditional first-generation block counts 22 + 12 + 4 = 38 and sums to 99.6 as printed, against 100.0 with the count-consistent 10.5.

The text response rates were tested in the same way. The rates of 87% (ideological awareness, pre-course), 93% (ideological awareness, post-course) and 68% (traditional, post-course) each have a whole-number count out of the printed enrollment (48 of 55, 51 of 55 and 38 of 56). The traditional pre-course rate of 65% has no whole-number count out of 56 (36 gives 64.3% and 37 gives 66.1%). It is not sealed, because the article does not state the base of the response rates and nearby bases fit (see the falsification section). The post-course overall rate of 80% was not tested, because the participation counts of 51 and 38 are printed for either survey and not for the post-course survey alone.

Counts of run and passed rows, counted by script after the final edit: Table 2 percentages, 38 run, 30 passed, 8 sealed as failures; text response rates, 4 run (65%, 68%, 87%, 93%), 3 fit the printed enrollments and 1 (65%) does not and is unsealed. Eight grim checks are sealed. The unsealed text statements are listed below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a rounding and denominator rule: a printed percentage must equal some count divided by the printed group size, rounded to the printed decimal. If the true count in each failing cell were the nearest count the group size allows, the printed value would be the one the table prints, so each failing value has a concrete counterfactual. The distance from each printed value to the nearest value the printed group size allows is 0.061 points for 1.9% (1/51 = 1.961%), 0.075 for 13.8% (7/51 = 13.725%), 0.063 for 5.2% (2/38 = 5.263%) and 0.426 for 10.1% (4/38 = 10.526%). Across the eight sealed findings the distance runs from 0.06 to 0.43 points.

The sensitivity analysis changes the denominator. For each failing value, every base from 1 to the printed n was tested. The five 1.9% cells, the 5.2% cell and the 10.1% cell fail at every base up to their printed n, so a smaller denominator cannot explain them. The 13.8% cell passes at a base of 29 (4/29 = 13.79%), but at base 29 the Undecided value in the same block (9.8%) has no count, so that base is rejected. The 65% response rate is different: many bases below 56 give it, including 55 (36/55 = 65.5%), 54 and 52.

## Falsification Checks & Alternative Explanations

The first alternative is that the printed percentages are truncated rather than rounded. Truncation explains 1.96% printed as 1.9% and 5.26% printed as 5.2%, but it does not explain 13.725% printed as 13.8%, or 10.526% printed as 10.1%. The same column also rounds up elsewhere: 11/51 = 21.57% is printed 21.6, and 14/51 = 27.45% is printed 27.5. The traditional column prints 2 of 38 as 5.2% for Freshman and 5.3% for Senior. The second alternative is a different denominator because some respondents left an item blank. That explanation is tested above and fails for every sealed cell, except for the one rejected smaller base (29); the article does not describe missing demographic answers, and the block sums match the printed group sizes. The third alternative is a different group size for the table. The article states the sizes of 51 and 38 in the Table 2 heading and in the Methods, so no alternative size is printed. No claim of intent is made; the findings are arithmetic.

The following statements were checked and are not sealed. The 65% pre-course response rate does not fit the printed enrollment of 56. The survey opened at the end of the second week, and the article does not say which enrollment count the rate uses. A base of 55 (36/55 = 65.5%) or 57 (37/57 = 64.9%) gives 65%, so a change of one enrolled student would explain it. The pre-course response rate is described as "an average of 75%" across the two sections, with components of 65% and 87%. The simple average of those components is 76%, and the average weighted by enrollment (56 and 55) is 75.9%. The averaging method is not stated and neither reading gives 75%, but no kernel mode tests an average of two printed rates, so this is listed as unresolved. The ideological awareness endpoint is described as a "300% increase" in the Abstract, a "3-fold increase, or an increase of approximately 20.4%" in the Results, and "three times more likely" in the Discussion. A percent increase and a fold change are different scales, so these statements cannot be matched under one definition and are listed as unresolved. The Results percentages read from figures (for example 43%, 48% and 50% unaware, and the approval shares by module and by PEER status) have no printed denominator in the text, and figure images were not read.

The mixed-model results for science identity, engagement and community values (p = 0.07, 0.32 and 0.89) print no degrees of freedom or per-student data, so they cannot be recomputed.

## Limitations & Scope of Verdict

This audit tests the printed percentages in Table 2 and the text response rates. It does not test the figures, the Table 4 percent-agreement and percent-exclusion values (coder counts are not printed), the mixed-model inference, or the supplementary survey instruments, which were not retrieved. The verdict FINDING_CONFIRMED rests on eight arithmetic failures of printed percentages against printed group sizes. All eight are small in size (0.06 to 0.43 points). None is used in the article's abstract, so the headline finding of the article is not affected by these failures. The unresolved statements above may change the scope of the verdict if they are clarified by the authors.
