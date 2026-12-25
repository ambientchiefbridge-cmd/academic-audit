# Audit Report: Efficacy of single-dose HPV vaccination among young African women.

- Work ID: `clin-pmc9172784`
- Track: `clinical-trials`
- DOI: `10.1056/evidoa2100056`
- PMCID: `PMC9172784`
- Journal: NEJM evidence

## Target Work & Canonical Source Anchors

- `pmc_pmc9172784` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9172784&retmode=xml` (SHA-256: `21624efff95abd290336e80db252d5ffe0b67aebcac36590a5b9b68cf34c8fa5`)
- `ctgov_nct03675256` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03675256` (SHA-256: `57e899af2114b2219bead5efe7212e57563fc2aaf35635c16749ccaadcb93b61`)

The article is a three-arm, double-blind randomized trial in Kenya. Women aged 15 to 20 were randomized 1:1:1 to a single dose of nonavalent HPV vaccine (758), bivalent HPV vaccine (760) or meningococcal vaccine as the control (757), for 2,275 participants in total. The primary endpoint is incident persistent vaccine-type HPV detected at two consecutive visits, analysed in a modified intention-to-treat cohort for HPV 16/18 (1,458 participants) and for HPV 16/18/31/33/45/52/58 (615 participants). The CT.gov record for NCT03675256 was retrieved and is listed above; this audit did not compare its registered outcomes with the article. Supplementary Tables S1 to S27 were not retrieved, so every check below uses only the main-text tables and the main-text Results.

## Audited Claims & Verbatim Quotes

Four tables and the Results text were examined. Table 1 gives baseline characteristics for the two modified intention-to-treat cohorts (group sizes 496, 489, 473, 325 and 290). Table 2a and 2b give persistent-infection counts, woman-years of follow-up, incidence per 100 woman-years with exact Poisson intervals, and vaccine efficacy (VE) with 95% intervals from a Cox model. Table 3 gives serious adverse events by arm. The Results text gives the participant flow: "3,090 participants were screened for study eligibility and 2,275 (74%) were enrolled." It also gives the exclusion counts for the HPV 16/18 cohort: "(n=661)", "(n=1)" and "(n=155)" excluded, and "Among the 1,458 participants meeting criteria for the primary HPV 16/18 mITT analysis, 496 were in the nonavalent, 489 in the bivalent, and 473 in the meningococcal group."

The Figure 1 footnote states: "of the 419 people who were ineligible for randomization, 132 (16%) had a positive pregnancy test, 51 (6%) were not willing to follow study procedures or be randomized, 34 (4%) had a positive rapid HIV diagnostic test, and 172 (21%) met other exclusion criteria."

The efficacy result is quoted in the Results as: "Bivalent Vaccine Efficacy (VE) was 97.5% (95% CI 81.7-99.7%, p=<0.0001) and nonavalent VE was 97.5% (95% CI 81.6-99.7%, p=<0.0001)." Table 2a assigns 81.7 to the nonavalent comparison and 81.6 to the bivalent comparison. The Abstract assigns 81.7 to nonavalent and 81.6 to bivalent, which matches Table 2a. The label order in the Results text is reversed; the two bounds differ by 0.1 percentage point (see the unsealed list below).

## Deterministic Forensic Verification

One check records a discrepancy (`chk-fig1-ineligible-reasons`). The Figure 1 footnote gives four reasons with percentages "of the 419 people who were ineligible". On 419, the shares are 31.5, 12.2, 8.1 and 41.1 percent (derived). The paper prints 16, 6, 4 and 21 percent. The Results repeat the same percentages for "those ineligible".

Ten further substantive checks were run and sealed. Eight are `contingency` checks, one per printed block of Table 1 (age, marital status, education, income, current partner, age at first vaginal intercourse, lifetime partners, condom use). Each block is a partition of the arm sizes, and every printed count and percentage at one decimal was tested against its column denominator with half-up rounding. One `contingency` check covers all rows of Table 3 (any serious adverse event, pregnancy-related, infection or inflammation, injury, mental health), with each arm's enrolled n as the denominator; the rows overlap, so no row total was tested. One `supplement_conservation` check (denominator conservation) ties the 2,275 enrolled participants to the 1,458 HPV 16/18 mITT participants and the declared exclusions of 661, 1 and 155.

All ten of these checks reproduce. Column totals of every Table 1 block equal the group sizes 496, 489, 473, 325 and 290. Every printed percentage in Table 1 matches count divided by group size, rounded to one decimal. The Table 3 arm counts sum to the printed "All" column (112, 57, 46, 7 and 5). The participant flow satisfies 2,275 minus 661, 1 and 155 equals 1,458.

The following values were computed by hand and are not sealed as checks, because no kernel mode tests a single-rate or Cox estimate. Incidence per 100 woman-years is derived from the printed counts and woman-years: 1/596.27 gives 0.17, 1/589.38 gives 0.17, 36/527.35 gives 6.83, 4/389.18 gives 1.03 and 29/307.81 gives 9.42. All five printed exact Poisson 95% intervals reproduce from the chi-square quantiles: 0.00 to 0.93, 0.00 to 0.95, 4.78 to 9.45, 0.28 to 2.63 and 6.31 to 13.53. The crude ratio of rates gives 97.54% (nonavalent) and 97.51% (bivalent) against the printed 97.5%, and 89.09% for the nonavalent comparison in HPV 16/18/31/33/45/52/58 against the printed 88.9%. The Cox hazard ratio that the paper uses cannot be rebuilt from aggregate counts, so the printed VE values were not tested against it.

Event sums in the extended sensitivity analysis agree with the Results text: 0 + 0 + 16 = 16 events for HPV 16/18, and 1 + 14 = 15 events for HPV 16/18/31/33/45/52/58. Table 2a and 2b event totals agree with the text (1 + 1 + 36 = 38; 4 + 29 = 33). The Table 3 "All" column equals the sum of the three arms in every row. The SAE percentage in the Abstract (4.5 to 5.2%) matches Table 3.

Rows run: 11 substantive checks (8 Table 1 blocks, 1 Table 3 block, 1 participant-flow conservation, 1 set of screening percentages), plus the hand checks listed above. Rows sealed: 11. Checks that reproduce: 10. Checks that miss: 1.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The four screening percentages reproduce on 815, the number screened but not enrolled (3,090 minus 2,275, derived): 16.2, 6.3, 4.2 and 21.1 percent. The footnote would be consistent if it gave the percentages of all 815 people not enrolled, or if it printed 32, 12, 8 and 41 percent of the 419.

Table 1 percentages reproduce at one decimal with no slack: every printed value equals the half-up rounding of count divided by group size, so no rounding bound was needed. The participant flow is exact, with no half-unit tolerance used.

Two items sit near a threshold and are listed for the reader rather than sealed. The Cox-based nonavalent VE for HPV 16/18/31/33/45/52/58 is 88.9% in the table, while the crude rate ratio from the printed counts gives 89.09%. The difference is 0.2 percentage points and cannot be attributed to rounding, because the paper uses stratified Cox models whose inputs are not printed. The bivalent and nonavalent lower bounds of 81.7 and 81.6 are swapped between Table 2a and the Results text; by hand, a gap of 0.1 point equals the sum of the two half-units at the printed precision, so the pair is inside the tolerance and was not sealed.

## Falsification Checks & Alternative Explanations

The Table 1 percentages were tested against the mITT group sizes (496, 489, 473, 325 and 290), which reproduce every printed value. The enrolled group sizes (758, 760 and 757) were not the denominators: the printed percentages do not reproduce on them, so the denominator choice is identified by the printed values rather than assumed.

The screening percentages were tested on another base. The value 815 fits all four, so the percentages were probably computed on everyone not enrolled. The paper does not say this, and it names 419 as the base. The four counts sum to 389, which is 30 below 419. The paper does not say whether the reasons are exhaustive, so that gap is reported and not scored.

The participant flow was tested under the stated exclusion rule. The 2,275 enrolled participants less 661 HPV-positive, 1 missing antibody result and 155 missing month-three swabs gives 1,458, the printed mITT total. An alternative denominator for the HPV 16/18 cohort would have to explain why the printed exclusions and the printed mITT group sizes sum exactly, and no alternative was needed.

The 16/18/31/33/45/52/58 cohort was also tested arithmetically. The text states that the bivalent group was excluded from that analysis, and 615 equals 758 plus 757, minus 792, 1 and 106, minus one meningococcal participant without a post-month-three endpoint swab. The base of 1,515 is not printed in the article, so this was not sealed as a check.

Not sealed, with reasons. (1) Post-hoc Kaplan-Meier absolute differences and intervals (for example minus 7.7% with interval minus 10.4 to minus 5.0): the curves come from figures, which were not extracted, and no individual-level data are available. (2) Extended sensitivity VE values (100%, 95.0% with interval 62.1 to 99.4, and the post-hoc 97.3% and 91.4%): the woman-years for these analyses are in Tables S9 to S12, which were not retrieved. (3) The VE 81.7 and 81.6 label swap described above.

## Limitations & Scope of Verdict

The verdict covers the main-text tables, the Abstract and the Results text as cached. The supplementary tables (S1 to S27), the Kaplan-Meier figures and the forest-plot images were not retrieved and were not used. The Cox models for VE cannot be rebuilt from the printed aggregates, and the verdict does not rest on them. The absolute-risk intervals depend on individual data that are not printed. The Abstract's stated retention of 98% and the Results' 98% for two swabs and 94% for three swabs describe different denominators and were not reconciled.

Values are labelled as follows. Printed values are every Table 1, Table 2 and Table 3 entry and every number in the Results and Abstract. Derived values are the percentages recomputed for checking, the incidence rates, the exact Poisson intervals (computed from the chi-square distribution), and the crude rate ratios. No value was read off a figure image. The verdict FINDING_CONFIRMED rests only on the four screening percentages. These people were not randomized, so the finding does not affect the efficacy or safety results. The verdict concerns the arithmetic consistency of the printed counts and percentages; it does not assess the efficacy estimates, the randomization, or the adverse-event classification.
