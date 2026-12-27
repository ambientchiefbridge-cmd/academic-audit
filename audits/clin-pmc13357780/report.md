# Audit Report: Discrimination experiences are associated with same-day and next-day smoking among adults with low socio-economic status trying to quit: A secondary analysis of data from a randomized clinical trial.

- Work ID: `clin-pmc13357780`
- Track: `clinical-trials`
- DOI: `10.1111/add.70419`
- PMCID: `PMC13357780`
- Journal: Addiction (Abingdon, England)

## Target Work & Canonical Source Anchors

The target is a secondary analysis of a smoking-cessation trial conducted in a tobacco treatment clinic in Oklahoma City between 2017 and 2022. It examines whether discrimination reported during a 28-day smartphone assessment period is associated with same-day and next-day abstinence and with biochemically verified abstinence at follow-up. The analytic sample is N = 256 participants. Table 1 compares characteristics between participants with and without any discrimination (n = 190 and n = 61), and Table 2 counts the perceived reasons for discrimination (n = 211 instances).

- `pmc_pmc13357780` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13357780&retmode=xml` (SHA-256: `9addf889b275b4aedb372e0c0e31374e8d2ce305f72fdebe80c52116f67f9db1`)
- `ctgov_nct02737566` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02737566` (SHA-256: `02ffe66c0b439d90fafa16e994a6ebde931f0b489417e018be799cedef8acf86`)

## Audited Claims & Verbatim Quotes

Six kernel checks were built from printed content. The Table 2 check covers the heterosexual and cisgender column (header "n = 169") and the sexual and/or gender minoritized column (header "n = 42") for all ten reason rows, twenty printed percentages in total. Table 2's footnote states "The figures in parentheses represent percentages."

Two checks cover the share of participants reporting discrimination. The Abstract states "62 participants (22.4%) reported 212 instances of discrimination over the SAP", and the text states "approximately one-fifth (22.4%, n = 61) of participants reported any discrimination". The Methods define the base as "The overall analytic sample (N = 256)".

Three checks cover Table 1 p values. The footnote "Used Fisher's exact test" is marked with the letter a, and that marker appears on the heaviness of smoking, Hispanic ethnicity, race and employment rows only. The three two-by-two rows with the marker were tested as Fisher exact tests. Each numeric token was bound to a locator returned by the verified quote tool.

## Deterministic Forensic Verification

The Table 2 check (`chk-t2-het-sgm-pct`) tests each printed percentage as the count divided by the column header n. The reason counts in each of the two columns sum to the header (169 and 42), so the counts are internally consistent. The printed percentages do not follow from those headers. For example, 40 of 169 is 23.7%, while the table prints 17.9%. The verdict is CONTINGENCY_MARGIN_IMPOSSIBILITY, classified as tier 2.

The two participant-share checks (`chk-abstract-62-pct` and `chk-discussion-61-pct`) divide the printed counts by the printed analytic sample. Sixty-two of 256 is 24.2% and 61 of 256 is 23.8% (derived), against 22.4% printed for both. Each has the verdict CONTINGENCY_MARGIN_IMPOSSIBILITY, classified as tier 2.

The Table 1 checks test the marked rows with a two-sided Fisher exact test on the printed counts. All three reproduce: heaviness of smoking (0.179, printed 0.18), Hispanic ethnicity (0.198, printed 0.20), and employment (0.0570, printed 0.057).

Seven other two-by-two rows in Table 1 have no Fisher marker, and the paper does not name the test used for them. They were worked by hand and are not sealed. A Yates-corrected chi-square reproduces sex (0.134, printed 0.13), minoritized sexual orientation or gender identity (0.924, printed 0.92), COVID-19 participation (0.427, printed 0.43) and smartphone overlap (0.353, printed 0.35). A chi-square test that keeps the single missing value as its own level reproduces education (0.764, printed 0.76) and insurance (0.671, printed 0.67). Income gives 0.553 or 0.555 against a printed 0.56, and stays open because its test is not stated.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The Table 2 mismatch is consistent with one mechanism: the two columns were divided by total group sizes from Table 1 (224 heterosexual and cisgender participants and 32 sexual and/or gender minoritized participants) rather than by the discriminated-subgroup sizes in the headers. With denominators 224 and 32, all twenty printed percentages reproduce (derived). The other five columns (overall, non-Hispanic White, racially or ethnically minoritized, male and female) reproduce with their own headers. The mismatch is therefore limited to the two columns that sit under the sexual orientation and gender identity heading. These gaps are not rounding bounds: the heterosexual smoking cell would be 23.7% against the printed 17.9%, and the SGM smoking cell 42.9% against the printed 56.3%.

For the participant share, a base of 272 would be needed to print 22.4% for 61 people and a base of 277 for 62 (derived), and the paper prints neither number. The printed sample sizes of 248, 249, 251, 256, 297 and 320 were each tried and none gives 22.4%. No single base gives 22.4% for both counts. The size of the gap is one to two percentage points, and the models do not use this percentage.

## Falsification Checks & Alternative Explanations

Alternative explanations were tested against the printed content. First, the Table 2 percentages could reflect a denominator the paper chose to report, expressing prevalence among all group members. This explanation does not fit the table as printed, because the headers state the discriminated subgroup sizes, the counts sum to those sizes, and the other five columns use their own headers. Second, the 22.4% could use a base that leaves out participants with missing data. The footnote gives five missing discrimination values, and 251 gives 24.7% for 62 and 24.3% for 61 (derived), so missing data widens the gap. Third, the two counts could follow different definitions. Table 1 is based on discrimination on the day of assessment (n = 61), and the Table 2 footnote counts individuals over the whole assessment period (n = 62). That may explain the two counts, but not one percentage shared by both.

Fourth, the unmarked Table 1 p values were first compared with Fisher exact tests, and seven did not match. That comparison was withdrawn, because the footnote marker does not cover those rows and six of the seven match an ordinary chi-square variant.

The Table 3 intercept RR 0.80 (0.53 to 0.94) and Score >4 RR 0.76 (0.48 to 1.03) are not centred on the log scale, as a Wald interval would be; the midpoints are about 0.71 and 0.70 (derived). A profile or bootstrap interval would explain this, but the printed methods do not state which interval was used, so the case is left for reviewer judgment.

## Limitations & Scope of Verdict

This audit covers the printed text, Tables 1 to 4, and the ClinicalTrials.gov record. The supplementary material, including Table S1, was not retrieved, and individual-level trial data were not available. The generalized mixed models in Tables 3 and 4 were not recomputed; the interval centring observation is the only check on them. No values were read from figures. The verdict is limited to the arithmetic and reproducibility of printed counts, percentages and p values. It does not evaluate the study design, the choice of covariates, or the primary inference about discrimination and abstinence, and it does not show that any reported conclusion is wrong.

Hand-checked values that were not sealed are listed here. All fifty printed percentages in the overall, non-Hispanic White, racially or ethnically minoritized, male and female columns of Table 2 reproduce with their headers (derived). The race and non-Hispanic White p values are below 0.01 under Fisher's exact test (derived 0.008 and 0.007). The Results race counts (28/154, 33/97, 26/66 and 35/185) reproduce to the printed percentages (derived). The continuous-variable p values in Table 1 agree with the printed two-decimal values under a Student t-test, but the test is not named in the methods, so they were not sealed.
