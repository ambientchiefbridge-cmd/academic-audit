# Audit Report: Geographic variation in spatial accessibility of U.S. healthcare providers.

- Work ID: `nutr-pmc6456202`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0215016`
- PMCID: `PMC6456202`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2019 PLoS One study that estimates spatial accessibility of primary care physicians, specialists, nurse practitioners, and chiropractors across U.S. ZIP code tabulation areas. The canonical source is the PubMed Central JATS XML, `pmc_pmc6456202` (`jats_xml`), SHA-256 `d0e16961ec1ca40bc588bd89607a2231e47cad768d0a0ad80420a0d6eaf4174b`. The methods describe Variable-distance Enhanced 2 step Floating Catchment Area accessibility using 2014 NPPES provider locations and 2010 Census population, followed by generalized linear models. Three tables are in the XML: Table 1 (provider counts and mean provider-to-population ratios), Table 2 (population characteristics by accessibility cluster), and Table 3 (adjusted rate ratios with printed confidence intervals). This audit uses the three tables and the methods sentence on rate ratios. The figures were not used for any value in this report, and no number was read from a figure image. The six supplement files listed by the precheck were not parsed.

## Audited Claims & Verbatim Quotes

The audited claims are the printed rate ratios and confidence intervals in Table 3. The methods state that coefficients were expressed as rate ratios and that robust estimation methods were used to correct standard errors. The verified source locator for that sentence is the methods section `sec007` of the XML. For the boundary entry, the verified table text reads "1.13 (1.10, 1.12)" in the Medium poverty row, Nurse Practitioner column of Table 3. The table cell was checked against the raw XML and the text matches the source exactly.

## Deterministic Forensic Verification

Four checks of type `table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`, were run on printed Table 3 entries, all with two decimals and ratio kind RR:

- chk-1, Presence of professional school, Internal Medicine: printed 1.71 (1.65, 1.77). Derived geometric midpoint of the limits 1.7089. Verdict REPRODUCED_CLEAN, no anomaly.
- chk-2, Small rural, Specialist column: printed 0.56 (0.54, 0.59). Derived geometric midpoint 0.5644, asymmetry statistic 0.3501. Verdict REPRODUCED_CLEAN, no anomaly.
- chk-3, Presence of professional school, Chiropractor column: printed 1.00 (0.95, 1.07). Derived geometric midpoint 1.0082. The interval includes 1.00, consistent with the unstarred cell. Verdict REPRODUCED_CLEAN.
- chk-4, High minority population, Nurse Practitioner column: printed 0.86 (0.83, 0.89). Derived geometric midpoint 0.8595. Verdict REPRODUCED_CLEAN.

Beyond the four kernel checks, I computed the following from the printed values. These are derived by my arithmetic and are not kernel verdicts. All 65 rate-ratio entries in Table 3 were parsed. No entry has a significance asterisk that disagrees with an unambiguous interval, and 8 entries print a bound as 1.00 and were excluded from that comparison. In Table 2, the printed population counts across the Low, Neutral, and High rows sum to 312,962,245 for family medicine, 312,468,142 for internal medicine, 312,786,405 for specialists, 312,887,507 for nurse practitioners, and 313,040,692 for chiropractors. The spread is 572,550, which is 0.183 percent of the smallest total. Each Table 2 race-share row sums to 100.0 except two chiropractor rows that sum to 100.1, which is consistent with four one-decimal values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The consistency test asks whether the printed point estimate lies inside its printed interval once each printed value is allowed a half-unit rounding tolerance. For the Medium poverty row, Nurse Practitioner column, the printed point estimate is 1.13 and the printed upper limit is 1.12. Under half-unit rounding at two decimals, the point estimate lies in [1.125, 1.135) and the upper limit lies in [1.115, 1.125). These ranges meet only at 1.125, and that meeting requires both values to be exactly 1.125 under a mixed rounding convention. The pair is therefore compatible with arithmetic only at the boundary, and the kernel does not flag it. I did not count it as an impossibility.

A second quantity is also printed for this entry. The geometric midpoint of the printed limits is 1.1100, which differs from the printed point estimate 1.13 by 0.0200, or about 1.8 percent of the point estimate. The kernel's asymmetry test, run on this entry at review, did not fire because the 0.0200 difference is below its tolerance of 3 percent of the point estimate (0.0339); the rounding range of the midpoint, 1.105 to 1.115, does not reach the point estimate's range of 1.125 to 1.135. Two counterfactual values would each remove the printed inconsistency under ordinary rounding: a printed upper limit of 1.13 or more, or a printed point estimate of 1.12 or less. The printed table does not indicate which value was intended, so I report the entry without assigning a cause. All other entries in Table 3 place the printed point estimate inside its printed interval under the same half-unit tolerance, as computed in the sweep above.

## Falsification Checks & Alternative Explanations

Each of the four REPRODUCED_CLEAN checks carries the required `methods_quote` field, quoting the methods statement that coefficients were expressed as rate ratios with robust standard errors. The verdict for each check is consistent with a symmetric log-scale interval, which is the expected form under that method.

For the boundary entry, four benign explanations were considered. First, a rounding convention could place both values at exactly 1.125; this is the only arithmetically compatible configuration and is why the entry is not counted. Second, a transcription error could have altered the value during XML extraction; the raw XML contains the same text, so this is excluded for the extraction step but not for the original publication. Third, an asymmetric interval method could explain the offset; the methods do not disclose one, so this is not supported by the text. Fourth, the false discovery rate adjustment described in the methods applies to p-values, and the text does not state that it adjusts the printed intervals.

Two further printed-text observations are noted and not counted. Table 1 prints "0.38 (0.54" with the closing parenthesis missing for the Internal medicine row, which is a typographical issue in the source. The Table 2 population totals differ by provider type. A possible explanation is that some ZIP code tabulation areas were excluded or unclassified for some provider types, but the printed tables do not show the excluded population, so this explanation cannot be tested here.

## Limitations & Scope of Verdict

This verdict covers arithmetic consistency of the printed Table 3 rate-ratio intervals at two-decimal precision, using four kernel checks and a derived sweep of all 65 entries. It does not reproduce the generalized linear models, the robust standard error computation, the accessibility estimates from the floating catchment method, the Getis-Ord analysis, or the underlying NPPES and Census microdata, none of which are in the cached material. The supplement files were not parsed. The rate-ratio kind is taken as RR from the methods wording. The verdict is REPRODUCED_CLEAN at the level of the four verified checks. The boundary entry and the Table 2 population difference are reported with their computed values and are not counted as defects. The verdict makes no statement about the substantive interpretation of the accessibility results.
