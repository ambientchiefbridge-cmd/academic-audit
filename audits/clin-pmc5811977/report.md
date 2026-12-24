# Audit Report: Stereotactic Body Radiotherapy (SBRT) for liver metastasis - clinical outcomes from the international multi-institutional RSSearch® Patient Registry. Radiation oncology (London, England) 2018

- Work ID: `clin-pmc5811977`
- Track: `clinical-trials`
- DOI: `10.1186/s13014-018-0969-2`
- PMCID: `PMC5811977`
- Journal: Radiation oncology (London, England), published 2018-02-13

## Target Work & Canonical Source Anchors

- `pmc_pmc5811977` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5811977&retmode=xml` (SHA-256: `ab65f02831dce692e2cf669430107056fad95cc4e031983a12075ec8dc4d8387`)
- `ctgov_nct01885299` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01885299` (SHA-256: `085246c7d0b824e08c6034eb75d8ecfca38813e8436931fd4d8e83514afecfe8`)

The paper is a retrospective analysis of 427 patients with 568 liver metastases treated with SBRT at 25 centers between March 2005 and January 2017, drawn from the RSSearch registry. It reports median overall survival of 22 months and local control for 430 lesions in 324 patients. The article has two tables and five Kaplan-Meier figures. Table 1 describes the cohort and Table 2 compares published series. Precheck found no supplement files and no linked code repositories. It found one trial identifier, NCT01885299, whose registry record lists a study start of 2012-03 and a first submission of 2013-06-20, a gap of 476 days that precheck flagged as retrospective registration. The registry record also lists an estimated enrollment of 50,000 and overall survival as its primary outcome. Citation checks did not run: the reference lookup returned HTTP 429, so none of the 47 extracted reference DOIs were checked. No prior-scrutiny notice was found. Editorial dates are received 2017-11-28, accepted 2018-02-02, published 2018-02-13.

## Audited Claims & Verbatim Quotes

Table 1 prints the cohort as 427 patients and a lesion count of 581 in its header. The abstract Results sentence says "The study included 427 patients with 568 liver metastases from 25 academic and community-based centers." The Results paragraph 1 repeats this as "427 patients with 568 liver metastases". The two printed lesion counts therefore describe the same cohort in two places.

The abstract gives the follow-up as "At a median follow-up of 14 months (1-91 months)". The Results text gives it as "Median follow up was 14 months (range 3-91 months)". The median matches and the lower limit does not.

The Results text states that "73% of patients received prior chemotherapy" and that "other gastrointestinal (GI) (7%)" tumors were present. The abstract repeats the 73% figure. Table 1 prints chemotherapy as 314 patients at 73.5% and the gastrointestinal row as 33 patients at 7.7%.

The Methods state that "Statistical calculations were conducted using GraphPad Prism (La Jolla, CA) and STATA (StatCorp LP, TX)." No statistic is printed for the percentage checks, so the methods statement is used only to anchor the clean checks.

## Deterministic Forensic Verification

Rows run: 17 percentages in Table 1 (male, female, not reported; seven primary-tumor rows; seven prior-treatment rows) and 9 percentages repeated in the Results text (44%, 12%, 10%, 7%, 6%, 5%, 73%, and two 17% figures). Each was recomputed as count divided by 427 patients and compared at the printed precision using the contingency kernel. Of the 26 rows, 13 Table 1 percentages and 7 text percentages reproduce at the printed precision. Four Table 1 rows and two text rows do not reproduce.

Rows sealed: 19 of the 26 percentage rows appear in the 10 sealed checks, and two claim comparisons were sealed separately. The seven remaining text rows reproduce and are recorded as explained in the inventory rather than sealed. The sealed set has 10 checks: 7 FINDING_CONFIRMED and 3 REPRODUCED_CLEAN. The three clean checks cover the male and female shares, five primary-tumor shares (colorectal, lung, breast, gastrointestinal, other) and six prior-treatment shares.

Count-only identities: the seven primary-tumor counts sum to 427 (189, 52, 42, 33, 26, 20, 65), and the male, female and not-reported counts sum to 427 (207, 218, 2). The prior-treatment rows are a multi-select list that sums to 480 and is not treated as a partition. Count-only sums are not substantive checks and were not counted as clean results.

Seven findings were sealed. Gynecological 26 and pancreas 20 in Table 1 do not reproduce their printed shares (5.9% and 4.9%) against 427. Radiation therapy 8 prints 1.8%, which 427 gives as 1.87%. Not-reported 2 prints 1%, which 427 gives as 0.47%. The text's 73% chemotherapy share gives 73.54% and the text's 7% gastrointestinal share gives 7.73%. The 581 versus 568 lesion counts and the 1 versus 3 month follow-up lower limit are sealed as claim-consistency mismatches.

Not sealed, with reasons: the Results paragraph 4 median local control of 51 months against 52 months in Table 2 and the Discussion. The one-month difference is inside the kernel's integer tolerance of 1.0 month, so it is not a finding. The Results and abstract tumor volume range of 1.6 to 877 cm3 against Table 1's lesion volume range of 1 to 2116 cc was not sealed, because the paper does not state that these describe the same set. No chi-square, regression or other test statistic is printed in this paper, so no test recalculation was possible.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The main mechanism is rounding and transcription at the level of the printed table and text. Each discrepancy is small in size but deterministic. Radiation therapy 8 out of 427 gives 1.87%, which rounds to 1.9%. Changing the printed last digit from 8 to 9 (1.8% to 1.9%) closes the gap. Gynecological 26 and pancreas 20 in Table 1 are consistent with 25 and 21 patients: 25/427 = 5.85% (printed 5.9%) and 21/427 = 4.92% (printed 4.9%). The four counts still sum to 427, so the printed shares are consistent with one patient moved between the two counts. The text's 73% share gives 73.54%, which rounds to 74%, and its 7% share gives 7.73%, which rounds to 8%.

Denominator reruns. For gynecological 26 at 5.9%, denominators from 437 to 444 reproduce the printed share. For pancreas 20 at 4.9%, denominators from 405 to 412 reproduce it. No single denominator reproduces both. For radiation therapy 8 at 1.8%, denominators from 433 to 457 reproduce it, but the other prior-treatment rows of Table 1 reproduce only with 427. For chemotherapy 314 at 73%, denominators from 428 to 433 reproduce the text figure, but Table 1 prints the same row as 73.5% on 427. For gastrointestinal 33 at 7%, denominators from 441 to 507 reproduce the text figure, but Table 1 prints 7.7% on 427. For not-reported 2 at 1%, a denominator from 134 to 400 is needed, which conflicts with 427.

Rounding alternatives. A forced-to-100 integer rounding would make the 1% not-reported share consistent with the printed integers 48, 51 and 1. The paper does not state such a procedure, and it is not among the listed non-findings, so the check stays sealed. Truncation instead of rounding would give 73% and 7% from the text figures; the paper does not state truncation.

Lesion counts. The mismatch is 13 lesions (13/568 = 2.29%). It is outside the integer tolerance of 1.0 lesion. No single-digit change closes it, since 581 and 568 differ in two digit positions. The follow-up lower limit differs by 2 months, which is outside the tolerance of 1.0 month.

Headline effect. Each finding is recorded with headline impact "does_not_affect_headline". The survival and local-control values are not rechecked by any kernel mode, and the discrepancies sit in descriptive counts and percentages. None of the sealed discrepancies is shown to change the paper's main conclusions about survival and tumor control.

Rows that miss or sit near a threshold: the seven sealed discrepancies listed above. Near the threshold, outside tolerance: radiation therapy at 1.8% versus 1.87% is a 0.07-point gap against a 0.05-point half-unit. The median local control of 51 versus 52 months is inside tolerance. Not-reported at 1% versus 0.47% is a 0.53-point gap against a 0.5-point half-unit, also outside by a small margin.

## Falsification Checks & Alternative Explanations

Each sealed finding was rerun under the alternatives the paper does not rule out. Denominator alternatives are listed above. A denominator that reproduces one printed share never reproduces the other printed shares in the same table, so the alternatives were not treated as cleared.

Benign alternative for the lesion counts: a lesion exclusion or a different counting unit could explain 581 versus 568. The paper states neither, and the 381 evaluable lesions in Results paragraph 1 do not reach either total. The alternative is recorded but not treated as cleared.

Benign alternative for the follow-up range: a different definition of the minimum follow-up could explain 1 versus 3 months. The paper states no definition. The median of 14 months agrees in both places.

Table 1 medians and ranges: age 67 (31-91), dose 45 (12-60), BED 100 (16.8-180) and fractions 3 (1-5) agree with the Results text. These are not percentage checks and were not sealed.

Figures: five Kaplan-Meier figures are referenced. Their values were not read, and no figure-based value is used in this bundle.

Registration: precheck flagged a 476-day gap between the registry's recorded start (2012-03) and its first submission (2013-06-20). The paper describes a registry analysis and states no protocol-level target. No registry_diff check was run, because the registry's estimated enrollment of 50,000 is not an analyzed-n target the paper claims.

## Limitations & Scope of Verdict

The audit used the printed tables, abstract, body text and the registry record only. Patient-level registry data were not available, so no survival or local-control estimate was recomputed. The Kaplan-Meier values and the figures were not checked. Percentages were checked only at the printed precision. The paper prints no survey weights, so each percentage was treated as a count over 427 patients.

Reference checks did not run because the citation lookup returned HTTP 429, so the 47 reference DOIs were not checked for retraction or correction status.

The overall verdict, FINDING_CONFIRMED, is provisional under the audit procedure. It rests on seven discrepancies, each recorded with a severity tier and a headline impact of none. The clean checks are limited to Table 1 shares that reproduce. The items listed above are outside what a kernel check can test and are reported without being sealed.
