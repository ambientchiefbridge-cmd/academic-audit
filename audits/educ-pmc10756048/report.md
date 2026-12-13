# Audit Report: "It's More Of A Me-Thing Than An Evolution Thing": Exploring The Validity Of Evolution Acceptance Measures Using Student Interviews

- Work ID: `educ-pmc10756048`
- Track: `education-policy`
- DOI: `10.1187/cbe.23-01-0022`
- PMCID: `PMC10756048`
- OpenAlex ID: `W4387072133`
- Journal: CBE-Life Sciences Education (Winter 2023; published online September 26, 2023; received January 31, 2023; revised July 17, 2023; accepted August 2, 2023; 183-day turnaround)

## Target Work & Canonical Source Anchors

- `pmc_pmc10756048` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10756048&retmode=xml` (SHA-256: `92b0859f03645098bd5f254597fb71193c01ebcc30e25d5688d730a1a20161d4`)

Misheva, Brownell, and Barnes (2023) conducted 60 cognitive interviews with undergraduate students across three rounds (22 using the 24-item I-SEA in Fall 2020 and Spring 2021, 17 using the 13-item GAENE 2.1 in Fall 2020 and Spring 2021, and 21 using 10 items added to the GAENE 3.0 in Fall 2021) to examine response-process validity. XML metadata verify National Science Foundation funding grants `IUSE 1818659` and `RCN-UBE 2018558` and handling Monitoring Editor Erika Offerdahl in `contrib-group[2]` (`contrib-type="editor"`). One minor publisher XML metadata defect appears on corresponding author Sara E. Brownell: the printed superscript dagger matches affiliation `aff1` (Arizona State University, matching her `sbrownel@asu.edu` address), whereas the `<xref>` `rid` attribute points to `aff2` (Middle Tennessee State University).

Priority-profile association links tie this paper to one prior confirmed audit sharing senior author `Brownell SE` (`educ-pmc4152209`, which confirmed `DECISION_P_MISMATCH` and `MINOR_NHST_DRIFT` in two-tailed t-tests) and to multiple prior confirmed findings in *CBE-Life Sciences Education* including `educ-pmc13229122`, `educ-pmc2830162`, `educ-pmc2879378`, `educ-pmc2995763`, `educ-pmc2995770`, `educ-pmc3433299`, `educ-pmc3433302`, `educ-pmc3940455`, and `educ-pmc4152207`. Because `educ-pmc10756048` is a qualitative interview study containing zero inferential t-tests, F-tests, or p-values, the NHST discrepancy documented in `educ-pmc4152209` does not appear. However, demographic percentage and margin conservation discrepancies (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) recurring across the same venue (`educ-pmc13229122`, `educ-pmc2879378`, `educ-pmc3433299`) appear directly in Table 2.

## Audited Claims & Verbatim Quotes

This audit examines Table 1 sample counts, all 44 demographic cells across both arms in Table 2, narrative subgroup percentages in Results, editorial chronology, and cited DOIs and PMIDs:

1. Table 1 interview sample sizes (`.//table-wrap[@id='T1']`): "I-SEA 24 Fall 2020, Spring 2021 22 GAENE 2.1 13 Fall 2020, Spring 2021 17 GAENE 3.0 (new items) 10 Fall 2021 21"
2. Participants demographic denominator statement (`.//sec[title='Participants']/p[1]`): "We interviewed a total of 60 students for this study. Table 2 displays a summary of our participants in terms of gender, race/ethnicity, religious affiliation, academic year, major, and prior-evolution exposure... The 'GAENE' column shows a combined sample of students who interviewed on the GAENE 2.1 and students who interviewed on the new items from the GAENE 3.0. Three participants did not fill out the demographic form."
3. Table 2 Academic Year block (`.//table-wrap[@id='T2']`): "Academic Year Prior Evolution Exposure Lower-level 52.6% 36.3% High 28.9% 36.3% Upper-level 39.5% 76.5% Medium 34.2% 22.7% No answer 5.3% 4.5%"
4. Table 2 Religious Affiliation block (`.//table-wrap[@id='T2']`): "Religious Affiliation ... None 31.6% 22.7% ... Christian 47.4% 50% ... Hindu 2.6% 9.1% ... Muslim 5.3% 9.1% ... Other 5.3% 4.5% ... No answer 7.9% 4.5%"
5. I-SEA Finding 1 subgroup count (`p[5]`): "Namely, of the remaining 18 students who were generally confident in their knowledge about evolution, four students (22%) had knowledge-related process issues on Item 14 and six students (33%) had these process issues on Item 24."

## Deterministic Forensic Verification

Two kernel checks confirm `CONTINGENCY_MARGIN_IMPOSSIBILITY` in Table 2 Academic Year while three control checks reproduce cleanly:

1. `chk_t2_isea_academic_year` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`): In the `I-SEA` column (`n = 22`), Table 2 reports Academic Year as `Lower-level = 36.3%`, `Upper-level = 76.5%`, and `No answer = 4.5%`. These values sum to `117.3%`, exceeding `100%` by `+17.3` percentage points (`8 + 17 + 1 = 26` implied participants out of `22`). Under denominator `n = 22`, NO integer numerator yields `76.5%` under standard rounding or decimal truncation (`16/22 = 72.727%`, `17/22 = 77.273%`, minimum deviation `0.77` percentage points). By contrast, all five other demographic blocks in `I-SEA` sum to `99.8%-99.9%` (`22/22` respondents, including `1/22 = 4.5%` missing demographic forms in four blocks and `3/22 = 13.6%` missing Race/Ethnicity).
2. `chk_t2_gaene_academic_year` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`): In the `GAENE 2.1 + 3.0` column (`n = 17 + 21 = 38`), Table 2 reports Academic Year as `Lower-level = 52.6%` (`20/38 = 52.63%`), `Upper-level = 39.5%` (`15/38 = 39.47%`), and `No answer = 5.3%` (`2/38 = 5.26%`). These counts sum to `20 + 15 + 2 = 37` out of `38` (`97.4%`), omitting one participant (`2.6%`) even though the `No answer` row explicitly tracks the `2` missing forms. All five other demographic blocks in `GAENE 2.1 + 3.0` sum to `100.0%-100.1%` (`38/38` respondents).
3. `chk_t2_religion_clean` (`REPRODUCED_CLEAN`): Across `Religious Affiliation` in both arms (`GAENE`: `12, 18, 1, 2, 2, 3`; `I-SEA`: `5, 11, 2, 2, 1, 1`), every percentage matches integer counts dividing by `38` and `22` with `chi2 = 2.123` and grand total `N = 60`.
4. `chk_isea_item14_subgroup_clean` (`REPRODUCED_CLEAN`): `4` of `18` students yields `22.22%`, matching `22%` (`6/18 = 33.33% -> 33%`; `4/22 = 18.18% -> 18%`; `20/22 = 90.91% -> 91%`). Similarly, GAENE 3.0 prose percentages (`7/21 = 33%`, and among `16` full-acceptance students `10/16 = 63%`, `3/16 = 19%`, `7/16 = 44%`, `9/16 = 56%`) divide cleanly.
5. `chk_editorial_timeline` (`REPRODUCED_CLEAN`): JATS review dates advance monotonically over `183` days, and reference checks across `51` resolving Crossref DOIs (two malformed/unminted DOIs `B16` and `B24` returned 404) plus `12` PubMed PMIDs found `0` retractions or correction notices.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 2 `I-SEA` (`n = 22`), `8` Lower-level students (`36.36%`, truncated to `36.3%`) plus `1` No-answer student (`4.55%`, truncated to `4.5%`) leaves `22 - 8 - 1 = 13` Upper-level students. Divided correctly by `n = 22`, `13` students equals `59.09%` (`59.1%`), bringing the column total to `36.3% + 59.1% + 4.5% = 99.9%`. Exhaustive search over denominators `1..60` shows the smallest integer fraction equal to `76.5%` is `13 / 17 = 76.4706%`, where `17` equals the `GAENE 2.1` sample size listed immediately below `22` in Table 1. Dividing the remaining `13` I-SEA students by `17` instead of `22` yields `76.5%` directly, whereas no integer numerator divided by `22` (or `21`) comes closer than `0.77` percentage points (`17/22 = 77.273%`) or `0.31` percentage points (`16/21 = 76.190%`). In the `GAENE 2.1 + 3.0` column (`n = 38`), reproducing `100.0%` requires either `21` Lower-level (`55.3%`), `16` Upper-level (`42.1%`), or `3` No-answer (`7.9%`) students.

## Falsification Checks & Alternative Explanations

We tested four alternative hypotheses against the Table 2 anomalies:
- Decimal truncation vs. half-up rounding: `I-SEA` truncates exact fractions in several clean cells (`8/22 = 36.364% -> 36.3%`, `1/22 = 4.545% -> 4.5%`, `10/22 = 45.455% -> 45.4%`). Because truncation never converts `72.727%` (`16/22`) or `77.273%` (`17/22`) into `76.5%`, truncation cannot explain `76.5%` or the `117.3%` column total. Our kernel specification passes only the impossible `76.5%` cell in `reported_percentages` so truncated valid cells are not penalized.
- Non-respondent denominator exclusion (`n = 21` instead of `22`, or `n = 37` instead of `38`): The explicit `"No answer"` rows (`4.5% = 1/22` in `I-SEA` and `5.3% = 2/38` in `GAENE`) sum with `"Three participants did not fill out the demographic form"` (`1 + 2 = 3`). Furthermore, excluding No-answer from `n = 38` leaves `n = 37`, where `20/37 = 54.05%`, `15/37 = 40.54%`, and `2/37 = 5.41%` match none of the printed `52.6%`, `39.5%`, and `5.3%` cells. Similarly, out of `n = 21`, `16/21 = 76.19%` and `17/21 = 80.95%` still miss `76.5%`.
- Non-exclusive / multi-select responses: Every other demographic variable in Table 2 (including Race/Ethnicity with an explicit `"More than one"` row) sums strictly to `22` and `38`, and even non-exclusive counts cannot yield `76.5%` for any integer out of `22`.
- Inferential impact check: Because the study draws qualitative response-process conclusions from student interviews and conducts no statistical tests on academic-year subgroups, these Table 2 demographic errors affect sample characterization only and leave the primary qualitative findings intact.

## Limitations & Scope of Verdict

This audit inspected canonical JATS XML metadata, OpenAlex/Crossref bibliographic records, Table 1, all 44 Table 2 percentage cells, prose subgroup proportions, and 51 resolving DOIs plus 12 PMIDs. The supplementary PDF (`cbe-22-ar41-s001.pdf`) returned HTTP 403/404 from public PMC and publisher endpoints, leaving interview transcripts and the raw demographic survey file outside direct inspection. Author Misheva's cognitive interview transcripts and student-level Likert sheets are not publicly deposited. The `consigliere` MCP governance server was inactive in this session, so `get_life_context`, `check_authority`, and `log_evidence` could not run.

## License & AI-Assistance Disclosure

This audit report, structured metadata (`proof.json`, `manifest.json`), and SVG mechanism diagram (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Accompanying reproducible verification software in `academic-audit` is licensed under `Apache-2.0`. An automated agent (`antigravity-hourly`) prepared the source extractions, deterministic contingency checks, diagram, and prose report, with every figure verified by the base-branch forensic kernel before submission.
