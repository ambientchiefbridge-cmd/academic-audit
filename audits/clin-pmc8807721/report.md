# Audit Report: Self-reported COVID-19 vaccine hesitancy and uptake among participants from different racial and ethnic groups in the United States and United Kingdom.

- Work ID: `clin-pmc8807721`
- Track: `clinical`
- DOI: `10.1038/s41467-022-28200-3`
- PMCID: `PMC8807721`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The target paper (2022, Nature Communications) reports a large self-reported survey of COVID-19 vaccine hesitancy and uptake, drawn from a community-based smartphone cohort in the United States and the United Kingdom. Enrollment ran from 24 March 2020 to 1 February 2021. The paper enrolled 4,797,306 individuals (370,282 U.S. and 4,427,024 U.K.), and a final analytic cohort of 1,341,682 remained after exclusions. Of those, 1,228,638 answered the vaccine willingness question (Methods and Results). The main results are odds ratios by racial and ethnic group in Tables 1 to 6.

The canonical source is the PMC JATS XML, anchored in `source_snapshot.json`:

- `pmc_pmc8807721` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8807721&retmode=xml` (SHA-256 recorded in the source snapshot)

Precheck found six tables, one figure, three supplement files, one trial registration identifier (NCT04331509), one GitHub repository link and one related preprint DOI. Precheck also reported a crossref correction record (DOI 10.1038/s41467-022-29100-2) that was not examined. The reference-integrity lookup returned HTTP 400, so the retraction status of the cited references was not checked. The figure image, supplementary tables and repository were not used for any check.

## Audited Claims & Verbatim Quotes

Claim 1 is the age-adjusted odds ratio for vaccine hesitancy among U.S. Black participants relative to White participants, which Table 1 prints as 3.84 with a 95% CI of 3.51 to 4.21:

> "In the U.S., compared to white participants, the age-adjusted ORs for vaccine hesitancy were 3.84 (95% CI: 3.51-4.21) for Black participants, 1.69 (95% CI: 1.53-1.86) for Hispanic participants,"

Claim 2 is the vaccine willingness denominator and the willing shares, which the Results report as 1,228,638 respondents, with 91% of U.S. and 95% of U.K. participants willing:

> "Among 1,228,638 individuals who answered the question on vaccine willingness, 91% of U.S. participants and 95% of U.K. study participants were willing to accept a COVID-19"

Claim 3 is the Table 1 hesitant-or-unsure row for the U.S., which gives counts over group totals:

> "according to country of enrollment. United States White Black Hispanic Asian More than one/other Number hesitant or unsure/total 4715/64,144 611/2179 505/3235 309/3089 166/1003 Age-adjusted OR (95% CI) a 1.0 (ref.) 3.84"

Claim 4 is the U.K. hesitant-or-unsure row in Table 1:

> "Black South Asian Middle East/East Asian More than one/other Number hesitant or unsure/total 56,734/1,110,544 1616/8787 1487/15,199 771/6946 1270/13,512 Age-adjusted OR (95% CI) a 1.0 (ref.) 3.00 (2.86-3.16)"

Claim 5 is the Table 4 frontline and general-community denominators for U.S. vaccine uptake, and claim 6 gives the study design sentence on stratified analyses:

> "827/1906 28/112 41/136 41/89 18/44 Age-adjusted OR (95% CI) a 1.0 (ref.) 0.59 (0.38-0.92) 0.85 (0.57-1.27)"

> "We performed stratified analyses among frontline HCWs and the general community, and both lower and higher community-level educational attainment and financial deprivation,"

The Table 4 U.K. row used in claim 5 is "14,955/25,449 158/373 313/579 106/204 152/320".

## Deterministic Forensic Verification

Five checks were run, and all five return REPRODUCED_CLEAN.

Check c1 (`table_ratio_and_subgroup`, log-ratio CI midpoint) tests the printed OR 3.84 with CI 3.51 to 4.21 at two decimals, OR scale, 95% level. The kernel returns an implied log-scale midpoint of 3.8441 (derived, sqrt(3.51 x 4.21)), an asymmetry z of 0.023, and no anomaly.

Checks c2 and c3 (`contingency`) test whether the hesitant counts from Table 1 and the willing denominators from Table 3 add back to the printed group totals of Table 1, separately for the U.S. and U.K. In each country, all five column totals are reproduced exactly. The derived grand totals are 73,650 (U.S.) and 1,154,988 (U.K.), which sum to 1,228,638, the printed willingness N (derived).

Checks c4 and c5 (`contingency`) test whether the frontline-worker and general-community denominators in Table 4 add back to the printed group totals of Tables 1 and 2. All five columns reproduce exactly in both countries (derived: U.S. 2,287 + 71,363 = 73,650; U.K. 26,925 + 1,128,063 = 1,154,988).

Arithmetic on printed percentages was also recomputed outside the check list. The derived U.S. willing share is 67,344 / 73,650 = 91.44% (printed 91%), and the derived U.K. willing share is 1,093,110 / 1,154,988 = 94.64% (printed 95%). The derived U.S. hesitant share is 6,306 / 73,650 = 8.56%. These are not counted as separate checks because the kernel has no check type for simple proportions.

As a wider scan, all 216 odds ratios with 95% CIs printed in Tables 1 to 6 were run through the log-ratio kernel at their printed decimals. None was flagged. The largest asymmetry was the U.S. Asian age-adjusted OR 1.22 (1.03 to 1.38), with z = 0.31 against a threshold of 0.35. The kernel does not check P values here because no P values are printed alongside the tables.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For c1, the printed OR is 3.84 and the CI endpoints are 3.51 and 4.21. The log-scale midpoint is 3.8441 (derived). Allowing each printed value its rounding half-width (0.005 for the ratio and bounds to two decimals), the midpoint ranges from 3.8391 to 3.8491 (derived), and the ratio rounding band [3.835, 3.845) contains it. A symmetric interval is therefore consistent with the printed values. The kernel was run with its asymmetric-method flag unset, so a non-symmetric interval would have been reported as an anomaly; none was reported.

For c2 and c3, the sensitivity is exact rather than statistical. The Table 1 hesitant counts plus the Table 3 willing denominators reproduce every printed group total. A one-unit change in any hesitant or willing cell would break at least one column total, so the reconstruction is sensitive to transcription at that resolution. The check does not establish that the individual counts are correct, only that the printed tables are mutually consistent.

For c4 and c5, the same holds. The frontline and general-community denominators add back to the Table 2 and Table 1 totals. Derived vaccinated splits also reconcile: U.S. frontline 955 plus general 16,185 gives 17,140, the printed Table 2 U.S. vaccinated total, and U.K. frontline 15,684 plus general 161,558 gives 177,242, the printed U.K. vaccinated total (derived).

## Falsification Checks & Alternative Explanations

The main alternative explanation for a reconstruction match is that the tables were built from the same source with a common error, so a match does not rule out a shared upstream mistake. The check tests internal consistency between tables, not agreement with the raw cohort data, which is not in the cache.

Several items were seen and not counted. First, the U.S. Asian age-adjusted OR 1.22 (1.03 to 1.38) has a log-scale midpoint of 1.192 (derived), and its asymmetry z of 0.31 sits just below the kernel's flag threshold of 0.35. This may reflect an asymmetric CI method, and the paper does not state the method in the main text. Second, the paper states that the study was "later adapted to collect data on additional unregistered outcomes, including vaccine hesitancy and vaccine uptake" under registration NCT04331509. The cached registry record was not compared with the reported outcomes, because the paper itself describes these outcomes as unregistered, so no registered-outcome comparison was run. Third, the GitHub repository link was not analysed, and the three supplementary files (including the inverse-probability-weighted analyses cited in the text) were not retrieved. Fourth, the Crossref record lists a correction (DOI 10.1038/s41467-022-29100-2) and a related preprint (DOI 10.1101/2021.02.25.21252402). Neither was compared with this version of the paper.

## Limitations & Scope of Verdict

The overall verdict REPRODUCED_CLEAN covers five checks: one log-scale odds-ratio interval (c1), two totals reconciliations of the hesitancy partition (c2, c3), and two totals reconciliations of the frontline and general-community denominators (c4, c5). It also covers the 216-CI kernel scan, in which no row was flagged. It does not cover the regression models, the inverse-probability-weighted results, the regional and occupational analyses in the supplement, the Figure 1 subgroup contrasts or the P-value heterogeneity test, because the underlying model output and the supplement were not in the cache.

The reconstruction checks test internal consistency of printed counts and do not test whether the survey sample or the self-reports are representative. The paper states that its sample was enriched for individuals more accepting of vaccination and that the survey used self-reported data. Those are design limitations of the source, not findings of this audit.

The verdict does not decide whether the near-threshold asymmetry for the U.S. Asian OR, the registration-to-publication outcome shift, or the Crossref correction matters for the paper's conclusions. Those items are listed above for the reviewing process.
