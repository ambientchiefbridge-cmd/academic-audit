# Audit Report: appl-pmc13346360

Verdict: FINDING_CONFIRMED (`CONTINGENCY_MARGIN_IMPOSSIBILITY`)

## Target Work & Canonical Source Anchors

This audit examines "Association of the Affordable Care Act With Receipt of Guideline-Concordant Adjuvant Chemotherapy for Colon and Non-Small Cell Lung Cancer" by Sriya Kudaravalli, Nicole Ober, Zhaojun Sun, Manisha Bhattacharya, Bruce L. Jacobs, Jonathan G. Yabes, and Lindsay M. Sabik, published in Cancer Medicine (2026; volume 15, issue 7; ISSN 2045-7634; DOI `10.1002/cam4.72093`; PMCID `PMC13346360`; OpenAlex `W7167793331`). The authors are affiliated with the University of Pittsburgh (ROR `01an3r305`). Five authors have verified ORCID records in JATS XML or OpenAlex: Kudaravalli (`0000-0003-2591-1778`), Sun (`0000-0002-0931-4044`), Jacobs (`0000-0003-1358-0764`), Yabes (`0000-0002-9406-2362`), and corresponding author Sabik (`0000-0002-0613-4929`). No handling editor is listed in the JATS `<contrib-group>` metadata; all seven `<contrib>` entries carry `contrib-type="author"`. The JATS history dates record submission on 2025-08-12, acceptance on 2026-07-01, and electronic publication on 2026-07-08 (323-day turnaround). The Funding section discloses Agency for Healthcare Research and Quality grant `R01HS027396` (FundRef `10.13039/100000133`), matching Europe PMC grant records. The Conflicts of Interest section states that the authors declare no conflicts of interest.

The sole canonical source pinned for this audit is the NCBI PMC E-utilities JATS XML for `PMC13346360` (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13346360&retmode=xml`), retrieved on 2026-12-27T08:25:10Z (194,750 bytes, SHA-256 `c08251ece449eb778e0a35eb5531c083357959e5242797ea879d8bfe90a1f824`). The Data Availability Statement restricts individual-level Pennsylvania Cancer Registry records under license, so raw cohort data are not publicly deposited.

Cross-audit links from `priority_profile.json` connect this article to two prior confirmed audits. First, corresponding author Lindsay M. Sabik is a co-author on `psyc-pmc13615244` (Journal of Patient-Reported Outcomes, 2026; DOI `10.1186/s41687-026-01204-z`), where Table 1 exhibited `CONTINGENCY_MARGIN_IMPOSSIBILITY` in a Race/Ethnicity cell (`Non-Hispanic, White` printed `62 (83.3%)` where `62 / 74 = 83.78%`, summing to `99.5%`) alongside `BOUNDED_DISTRIBUTION_INFEASIBLE` for a comorbidity standard deviation. The same Table 1 Race/Ethnicity percentage discrepancy class recurs in `appl-pmc13346360`. Second, funder `AHRQ HHS` links to `clin-pmc5415660` (JMIR mHealth and uHealth, 2017; DOI `10.2196/mhealth.6837`), which had `REGRESSION_CI_STAT_IMPOSSIBILITY`. That regression-CI defect class does not recur here.

## Audited Claims & Verbatim Quotes

Primary discrepancy anchor (`//table-wrap[@id='cam472093-tbl-0002']`, Table 1b, NSCLC cohort, rows 13 through 17):

> Non-Hispanic White 1569 (85.74) 829 (87.17) 740 (84.19) 0.085
> Non-Hispanic Black 201 (10.98) 97 (10.20) 104 (11.83) 0.052
> Non-Hispanic Other 34 (1.68) 16 (1.68) 18 (2.05) 0.027
> Hispanic 22 (1.20) 7 (0.74) 15 (1.71) 0.088
> Unknown 4 (0.22) 2 (0.21) 2 (0.23) 0.004

In the published JATS XML, hyphens inside `Non‐Hispanic` are Unicode U+2010 (`HYPHEN`), and negative values in Tables 2 through 5 use Unicode U+2212 (`MINUS SIGN`). Exact verbatim strings preserving those code points appear in `proof.json`.

Methods descriptive summary anchor (`//sec[@id='cam472093-sec-0009']/p[1]`):

> We first performed descriptive analyses to characterize the study population overall and to compare patient characteristics between the pre-ACA (2010-2014) and post-ACA (2014-2019) periods. Variables were summarized using counts (percentages) for categorical variables.

Cohort exclusion anchor (`//sec[@id='cam472093-sec-0007']/p[2]`):

> We excluded patients who had a missing or invalid diagnosis; were diagnosed at death or autopsy; had a second diagnosis of cancer within 1 year; lived outside Pennsylvania; were transgender or nonbinary (due to small sample sizes, n = 2 for CRC and n = 0 NSCLC, and potentially unique risk factors and treatment considerations [72, 73, 74, 75]), or had missing information for sex; had missing analytical variables; and were ages 18-25 (Figure 1).

## Deterministic Forensic Verification

All checks ran directly against the SHA-256-verified JATS XML via the repository forensic kernel (`tools/forensics/stat_consistency.py` and `tools/forensics/regression_consistency.py`).

1. Primary defect (`chk_tab1b_race_overall_pct`, `contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In Table 1b (`N = 1,830`), the five Overall Race/Ethnicity counts sum exactly (`1569 + 201 + 34 + 22 + 4 = 1830`). Four percentages match division by 1,830 to two decimal places: `1569 / 1830 = 85.7377%` (`85.74%`), `201 / 1830 = 10.9836%` (`10.98%`), `22 / 1830 = 1.2022%` (`1.20%`), and `4 / 1830 = 0.2186%` (`0.22%`). For `Non-Hispanic Other`, `34 / 1830 = 1.8579%`, which rounds to `1.86%`. The table prints `1.68%`, creating a 0.18 percentage-point error (more than 35 times the two-decimal rounding half-ULP of 0.005%) and reducing the column percentage sum from `100.00%` to `99.82%`.
2. Table 1b row-sum control (`chk_tab1b_race_row_sums_clean`, `REPRODUCED_CLEAN`): Pre-ACA plus Post-ACA counts equal the printed Overall count across all five Race/Ethnicity rows (`829 + 740 = 1569`, `97 + 104 = 201`, `16 + 18 = 34`, `7 + 15 = 22`, `2 + 2 = 4`). Offline division confirms Pre-ACA percentages against `N = 951` sum to `100.00%` (including `16 / 951 = 1.6824%`, matching `1.68%`), and Post-ACA percentages against `N = 879` sum to `100.01%` from rounding.
3. Table 1a controls (`chk_tab1a_race_overall_clean`, `chk_tab1a_race_row_sums_clean`, `REPRODUCED_CLEAN`): Colon cancer Overall Race/Ethnicity counts `[2574, 450, 80, 117, 6]` sum to `3,227`, all five percentages match to two decimals (sum `100.00%`), and Pre-ACA plus Post-ACA counts equal the printed Overall count in every row. All other Table 1a and Table 1b rows also pass count-sum and percentage checks when scanned across the full XML.
4. Regression CI controls (`chk_tab2_overall_reg_clean`, `chk_tab3_overall_reg_clean`, `chk_tab3_rural_reg_clean`, `chk_tab4_overall_reg_clean`, `chk_tab5_overall_reg_clean`, all `REPRODUCED_CLEAN`): All 40 regression tuples in Tables 2 through 5 pass point-estimate containment and CI symmetry (`abs(beta - midpoint) <= 0.00005`). Table 3 overall colon cancer slope change (`0.0074`, 95% CI `[-0.0300, 0.0448]`, `p = 0.6832`) matches the Abstract (`+0.74 pppy, p = 0.68`), and Table 5 overall NSCLC slope change (`-0.0134`, 95% CI `[-0.0394, 0.0127]`, `p = 0.3004`) matches the Abstract (`-1.34 pppy, p = 0.30`).

## Counterfactual Mechanism & Sensitivity Analysis

The exact origin of the `1.68%` discrepancy is visible in the adjacent cell of the same row. In Table 1b row 15, the Pre-ACA count is `16` out of `951`, and `16 / 951 = 1.6824%`, which rounds to `1.68%`. That same string `1.68` appears in the Overall column immediately to the left (`34 (1.68)`). The count itself (`34 = 16 + 18`) is arithmetically exact, indicating a cell-percentage transcription or copy-paste duplication during table formatting rather than a cohort counting discrepancy.

![Table 1b NSCLC Race/Ethnicity Percentage Conservation Diagram](diagrams/mechanism.svg)

No integer numerator divided by `1,830` rounds to `1.68%` (`30 / 1830 = 1.6393%`, `31 / 1830 = 1.6940%`). Conversely, solving for any integer denominator `D` such that `34 / D` rounds to `1.68%` yields `D` in `[2018, 2029]`, at least `188` patients larger than the analyzed NSCLC cohort (`1,830`). The discrepancy does not alter the inferential interrupted time series regression estimates, because those models use the raw individual-level registry records.

Secondary factual observations from the full scan (not kernel defects) warrant documentation. First, the Results text describes variables as balanced based on standardized mean differences below `0.1`, yet Table 1a reports `Hispanic` SMD = `0.101` (recomputed `0.1005`) and Table 1b reports `41-50` SMD = `0.142`, `Private` SMD = `0.104`, and `Medicare` SMD = `0.118`. Second, Results prose states `91.3% > 40` for colon cancer, whereas `(707 + 1527 + 714) / 3227 = 91.354%` (rounding to `91.4%`, or `91.35%` truncated). Third, Methods defines three RUCA categories (`1-3` urban, `4-6` large town, `7-10` rural), whereas Tables 1a and 1b report four categories including `Small town`, which is absent from Tables 2 through 5. Fourth, the Methods sentence labels pre-ACA as `2010-2014` and post-ACA as `2014-2019`, overlapping on calendar year 2014.

## Falsification Checks & Alternative Explanations

Before confirming `CONTINGENCY_MARGIN_IMPOSSIBILITY` for Table 1b row 15, four alternative explanations were tested:

1. Table footnotes and subgroup denominators: Table 1b (`cam472093-tbl-0002`) carries zero `<table-wrap-foot>` elements. No missing-data exclusion modifies the `Non-Hispanic Other` denominator, and the remaining four Race/Ethnicity percentages in the same column match `N = 1,830` exactly.
2. Mixed-effects fractional degrees of freedom in Tables 2 through 5: Initial normal-approximation p-value checks differed on small subgroups such as colon cancer `Non-White` (`Table 2 p = 0.5240` vs `p_z = 0.6320`; `Table 3 p = 0.1596` vs `p_z = 0.2369`). Testing continuous fractional degrees of freedom consistent with Satterthwaite or Kenward-Roger mixed-effects inference reproduced every checked p-value within `0.00007`: Table 2 `Non-White` matches `df = 3.67` (`p = 0.52401`), Table 3 `Non-White` matches `df = 3.43` (`p = 0.15956`), Table 4 `Non-White` matches `df = 4.01` (`p = 0.74444`), Table 5 `Non-White` matches `df = 3.87` (`p = 0.17576`), Table 3 `Rural` matches `df = 17.82` (`p = 0.05310`), Table 3 `Second Quartile` matches `df = 16.23` (`p = 0.06200`), Table 3 `Fourth Quartile` matches `df = 7.55` (`p = 0.23601`), and Table 2 `Fourth Quartile` matches `df = 7.88` (`p = 0.40101`). No regression p-value was flagged.
3. Rounding variants and binary SMD formulas: Both `ROUND_HALF_UP` and `ROUND_HALF_EVEN` were tested for `34 / 1830 = 1.8579%`; both yield `1.86%`. All Table 1a and 1b SMDs match the unweighted pooled binary proportion formula within `0.005`.
4. Editorial or publisher metadata discrepancies: The confirmed Table 1b percentage error occurs inside the body XML table element, not in external API metadata. The `psyc-pmc13615244` comparison documents recurrence of the same Table 1 Race/Ethnicity percentage class across a shared-author pair, without inferring cause or intent.

## Limitations & Scope of Verdict

This verdict covers only deterministic verification of the cached JATS full-text XML (`PMC13346360`) and its six embedded main tables. Individual-level Pennsylvania Cancer Registry records are restricted under license and cannot be re-executed, and the external supplementary file (`cam472093-supitem-0001`, containing Tables S1 through S7 and Figures S1 through S7) lies outside this cached XML audit. Citation integrity, reference accuracy, preprint alignment, textual overlap, figure pixel geometry, and external competing-interest databases beyond Europe PMC and OpenAlex were not audited. The confirmed `CONTINGENCY_MARGIN_IMPOSSIBILITY` verdict establishes a localized table-reporting percentage error (`1.68%` printed where `34 / 1830 = 1.86%`) in Table 1b and does not invalidate the article's interrupted time series regression estimates or policy conclusions.

## License & AI-Assistance Disclosure

Audit records, structured proof metadata (`proof.json`, `source_snapshot.json`), prose (`report.md`), and the self-contained vector diagram (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Verification and repository tooling scripts are licensed under `Apache-2.0`.

This audit was prepared with AI assistance by `antigravity-hourly` operating within the `academic-audit` deterministic workflow. External JATS XML, Europe PMC, and OpenAlex payloads were treated strictly as untrusted data, and every factual figure, verbatim anchor, and verdict code was verified deterministically by the repository Python kernel prior to submission.
