# Audit Report: A pilot study of mindfulness on the mental health of Brazilian medical students.

- Work ID: `psyc-pmc12315393`
- Track: `psych-behavior`
- Stratum: `stratified_random`
- DOI: `10.1186/s12909-025-07726-2`
- PMCID: `PMC12315393`
- OpenAlex ID: `W4412846050`
- Journal: BMC medical education (`1472-6920`)
- Audited at: `2026-12-16 09:01:34 CST` (`America/Chicago`)
- Model: `antigravity-hourly`
- Licensing: `CC0-1.0` (audit report and data), `Apache-2.0` (verification code)

## Target Work & Canonical Source Anchors

This audit issues `FINDING_CONFIRMED` with code `UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY` (`tier1_headline_structural`, `headline_finding_impact: does_not_affect_headline`). Background paragraph 4 relies substantively on Reference 20 (`Panagioti et al., 2018`, `DOI: 10.1001/jamainternmed.2018.3713`), which was retracted on `2020-05-18` (`DOI: 10.1001/jamainternmed.2020.1755`) nearly five years before manuscript submission (`2025-03-18`) and publication (`2025-08-01`), without disclosing the retraction in either text or bibliography. All `21` deterministic sibling checks on the trial's own pilot data (`N = 13` participants, `9` Wilcoxon `Z`-to-`p` pairs across Tables 2 and 3, focal `7`-test `p`-curve, `125`-day peer-review chronology, competing interests, preprint author roster, and prompt-residue screen) return `REPRODUCED_CLEAN`, leaving the primary clinical pilot findings intact.

Neves et al. (`6` contributors, all marked `contrib-type="author"`, `0` handling editors listed in JATS XML) conducted a single-arm Mindfulness-Based Health Promotion (MBHP) pilot study in `13` medical students at UNIGRANRIO during September and October `2018`, retrospectively registered on `ReBEC` (`RBR-44cvfnq`, registered `2025-02-26`, last approval `2025-03-13`). Crossref metadata links the Research Square preprint (`10.21203/rs.3.rs-6255794/v1`, posted `2025-04-25`). PubPeer returned zero post-publication entries, and `priority_profile.json` lists `confirmed_links = 0` (`4` clean Brown University audits and `2` clean BMC Medical Education audits).

Canonical source anchors recorded in `source_snapshot.json` cover `9` live-fetchable resources:

- `pmc_pmc12315393` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12315393&retmode=xml` (`SHA-256: b6d2ffb8971238f4afde38c9e3d0bd84ce3f7585648769162ff484f48b76370d`)
- `pmc_pmc6233757_ret` (`jats_xml`): PMC record for Reference 20 carrying `related-article-type="retraction-forward"` (`18 5 2020`, `PMID: 32421149`)
- `openalex_ref20_ret` and `openalex_ref20`: OpenAlex retraction (`is_retracted: true`) and canonical snapshots for `10.1001/jamainternmed.2018.3713`
- `openalex_ref18` (`10.1097/SLA.0b013e3181bfdab3`), `openalex_ref19` (`10.1016/j.amjsurg.2021.12.027`), and `openalex_ref19_ret`: OpenAlex snapshots for co-cited burnout references `18` and `19` (`is_retracted: false`)
- `rs_preprint` (`oa_pdf`): `https://assets-eu.researchsquare.com/files/rs-6255794/v1_covered.pdf` (`SHA-256: fa9495dc46a8c9b0e2093c43a1df637cd9e748451167ec11d446d4d2e150a975`)

![Forensic audit summary for psyc-pmc12315393](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Every sealed kernel check in `proof.json` binds to verbatim canonical text verified with `verify_quote_anchor`:

1. Background retracted citation claim (`/pmc-articleset/article/body/sec[1]/p[4]`): "Burnout is significantly associated with poorer patient care, increased medical errors [ 18 ], reduced patient safety, and a higher risk of malpractice claims [ 19 , 20 ]."
2. Bibliography entry 20 (`/pmc-articleset/article/back/ref-list/ref[20]`): "20. Panagioti M Geraghty K Johnson J Zhou A Panagopoulou E Chew-Graham C Association between physician burnout and patient safety, professionalism, and patient satisfaction: a systematic review and meta-analysis JAMA Intern Med 2018 178 10 1317 31 30193239 10.1001/jamainternmed.2018.3713 PMC6233757"
3. Target retraction notice on `PMC6233757` (`/pmc-articleset/article/front/article-meta/related-article[7]`): "Notice of Retraction: Panagioti et al. Association Between Physician Burnout and Patient Safety, Professionalism, and Patient Satisfaction: A Systematic Review and Meta-analysis."
4. Statistical analysis rules (`/pmc-articleset/article/body/sec[2]/sec[4]/p[3]` and `p[4]`): "Consequently, paired Wilcoxon signed-rank tests were performed to compare median outcome differences pre- and post-intervention." and "The test statistic ( Z ) and its p -value were reported alongside the effect size ( r ), calculated using the formula Z / √N." and "A p -value < 0.05 was considered statistically significant. All participants completed the questionnaires in full, resulting in no missing data, and analyses were conducted as complete cases."
5. Table 1 baseline cohort (`/pmc-articleset/article/body/sec[3]/p[4]/table-wrap`): "Baseline sociodemographic characteristics ( N = 13) Mean Age (SD) 23.6 (5.23)" and "Female 10 (76.9) Male 3 (23.1)" and "1st e 2nd 8 (61.5) 3rd e 4th 1 (7.7) 5th e 6th 4 (30.8)"
6. Tables 2 and 3 Wilcoxon outcomes (`/pmc-articleset/article/body/sec[3]/p[7]/table-wrap` and `/pmc-articleset/article/body/sec[3]/p[9]/table-wrap`): Depression PHQ-9 (`13` to `4`, `Z = 3.18`, `p = 0.001`, `r = 0.62`), Anxiety GAD-7 (`16` to `6`, `Z = 2.45`, `p = 0.014`, `r = 0.41`), Perceived Stress PSS-10 (`39` to `31`, `Z = 1.89`, `p = 0.059`, `r = 0.37`), Mindfulness FFMQ (`95` to `129`, `Z = 3.18`, `p = 0.001`, `r = 0.62`), plus five FFMQ facets (`Observing` `Z = 2.51, p = 0.012`, `Acting with Awareness` `Z = 2.62, p = 0.009`, `Nonjudging` `Z = 1.99, p = 0.046`, `Describing` `Z = 1.19, p = 0.233`, `Nonreacting` `Z = 2.70, p = 0.007`).
7. Competing interests and peer-review dates (`/pmc-articleset/article/back/notes[4]/notes[3]/p` and `/pmc-articleset/article/front/article-meta/history`): "The authors declare no competing interests." and "18 3 2025 21 7 2025".

## Deterministic Forensic Verification

Twenty-two deterministic kernel checks ran across six forensic layers (`jats_xml`, `oa_pdf`, `statistical_tables`, `version_alignment`, `citation_and_references`, `funding_and_coi`). One check confirmed `UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY` and `21` checks returned `REPRODUCED_CLEAN`.

| Forensic Domain | Kernel Check Type | Sealed Checks | Outcome |
| --- | --- | --- | --- |
| Retracted Citation Screen | `citation_claim_integrity` | 1 (`ref20_retracted_citation_dependency`) | `UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY` |
| Wilcoxon Z-to-p NHST | `nhst` | 9 (all Table 2 and Table 3 outcomes) | `REPRODUCED_CLEAN` |
| Evidential Distribution | `evidential_fragility` | 1 (`evidential_fragility_focal_pcurve`) | `REPRODUCED_CLEAN` |
| Baseline Mean and Flows | `grim`, `claim_consistency` | 4 (`grim_table1_age`, `gender_flow`, `year_flow`, `phq9_matched`) | `REPRODUCED_CLEAN` |
| Bibliography Verification | `citation_forensics`, `citation_claim_integrity` | 3 (`ref18`, `ref19`, `ref19_nonretracted_status`) | `REPRODUCED_CLEAN` |
| Preprint Author Roster | `version_diff` | 1 (`version_diff_preprint_author_roster`) | `REPRODUCED_CLEAN` |
| Editorial, COI, LLM Screen | `editorial_and_cartel_forensics`, `funding_coi`, `llm_and_reference_forensics` | 3 (`review_timeline_chronology`, `coi_fundref_consistency`, `llm_prompt_residue_screen`) | `REPRODUCED_CLEAN` |

Why automated precheck missed Reference 20: BMC/Springer JATS puts both `<element-citation>` and `<mixed-citation>` inside each `<ref>`. Concatenating `.//pub-id[@pub-id-type="doi"]` doubled every DOI string and caused precheck's OpenAlex query to return HTTP `400 Bad Request` (`references_checked = 0`). After deduplicating sibling citation elements, all `67` unique DOI references and all `24` DOI-less references (`91` total) were queried cleanly in OpenAlex. Reference `20` was the sole retracted reference found (`is_retracted = true`).

## Counterfactual Mechanism & Sensitivity Analysis

Under the retracted-citation dependency test, background claims can survive removal of one retracted paper when independent co-cited studies establish the same proposition, or when the retracted paper only frames introductory context rather than contributing effect sizes to the paper's own statistical tests. Here, Reference 20 (`Panagioti et al., 2018`) is cited alongside a non-retracted surgical burnout meta-analysis (`Reference 19`, `Al-Ghunaim et al., 2022`) to support general physician burnout risk in the Background. Because none of the study's `13`-student MBHP pre-post outcomes depend on `Panagioti et al. (2018)`, removing Reference 20 leaves Tables 1, 2, and 3 numerically untouched (`does_not_affect_headline`).

Sensitivity checks on the study's own statistical reporting uncovered a non-kernel arithmetic discrepancy in Table 2 and the Abstract for `Anxiety (GAD-7)`. Methods state `r = Z / sqrt(N)`. In paired pre-post tests with `N = 13` pairs (`2N = 26` total observations under the standard Rosenthal paired formula `Z / sqrt(2N)`), dividing `Z` by `sqrt(26) = 5.0990` matches `PHQ-9` (`3.18 / 5.0990 = 0.6236` vs. `0.62`), `FFMQ` (`0.6236` vs. `0.62`), `PSS-10` (`1.89 / 5.0990 = 0.3707` vs. `0.37`), `Observing` (`0.4923` vs. `0.49`), `Acting with Awareness` (`0.5138` vs. `0.51`), `Nonjudging` (`0.3903` vs. `0.39`), and `Describing` (`0.2334` vs. `0.23`), with `Nonreacting` off by `0.01` (`2.70 / 5.0990 = 0.5295` vs. `0.52`). For `Anxiety (GAD-7)` (`Z = 2.45`), however, neither `Z / sqrt(26) = 0.4805` (`0.48`) nor `Z / sqrt(13) = 0.6795` (`0.68`) reproduces the reported `r = 0.41`. Meanwhile, `Z = 2.45` corresponds to exact two-sided normal `p = 0.01429` (`0.014` printed), passing `verify_nhst`. All seven significant focal tests in Tables 2 and 3 pass the Simonsohn `p`-curve (`p_right_skew = 0.019`).

## Falsification Checks & Alternative Explanations

Before finalizing `UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY` on Reference 20, three alternative explanations were tested and ruled out:

1. Timing check: `Panagioti et al. (2018)` carried an initial correction on `2019-03-04` (`PMC6450298`) and full retraction on `2020-05-18` (`DOI: 10.1001/jamainternmed.2020.1755`, *JAMA Intern Med* 180(7):931, `PMID: 32421149`). Both dates predate target receipt (`2025-03-18`), preprint posting (`2025-04-25`), and publication (`2025-08-01`) by nearly five years.
2. Disclosure search: Inspecting full JATS text (`PMC12315393`) and Research Square preprint PDF (`rs-6255794/v1`) confirmed zero occurrence of "retract", "withdrawn", "erratum", or "correction" near Reference 20.
3. Passing mention vs. substantive reliance: Background sentence `sec[1]/p[4]` states burnout "is significantly associated with... reduced patient safety, and a higher risk of malpractice claims [ 19 , 20 ]", classifying `reliance_classification = substantive_support`.

Falsification checks also prevented two false-positive quantitative flags on Table 1:

- Baseline mean age `23.6` (`N = 13`) is reported to one decimal place. Running `verify_grim` with `decimals = 1` confirms feasibility (`307 / 13 = 23.6154`), whereas `decimals = 2` would falsely fail. Integer-only `GRIMMER` on `mean = 23.6, SD = 5.23` fails parity (`odd sum 307` vs. even integer `7578` inside sample-SD sum-of-squares bounds `[7577.531, 7578.786]`, `closest_feasible_sd = 5.2367`), but clinical studies frequently derive continuous fractional ages from participant birthdates, falsifying the integer-only assumption.
- All Table 1 subgroup percentages (`10/13 = 76.9%`, `3/13 = 23.1%`, `12/13 = 92.3%`, `1/13 = 7.7%`, `8/13 = 61.5%`, `4/13 = 30.8%`, `9/13 = 69.2%`, `11/13 = 84.6%`) match exact `N = 13` arithmetic (`table_1` uses `"1st e 2nd"`, an untranslated Portuguese conjunction).

Minor prose-to-table and registry discrepancies outside kernel scope were also logged: Results `sec[3]/p[8]` calls Table 3's Nonreacting median scores (`14` to `19`) "mean scores", Discussion `sec[4]/sec[5]/p[1]` cites `"32 to 62%"` where exact median shifts span `31.8%` to `62.5%`, and ReBEC `RBR-44cvfnq` refers to `"average questionnaire score"` across outcomes while reporting matching `69%` PHQ-9 and `62.5%` GAD-7 decreases (`registered 2025-02-26`, `last approval 2025-03-13`, openly disclosed as retrospective).

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict covers `JATS full-text XML`, the Research Square preprint PDF (`rs-6255794/v1`), OpenAlex canonical and retraction records, `PMC6233757`, baseline and Wilcoxon statistics in Tables 1 through 3, peer-review chronology (`125` days), competing interests, and LLM prompt-residue screening. Individual participant data are not publicly archived (available from authors on request only) and were not re-analyzed, so paired raw-score distributions and `GAD-7` `r = 0.41` could not be recomputed directly from participant records. Automated `registry_diff` did not execute directly against `ReBEC` (`RBR-44cvfnq`) because the built-in kernel parser targets ClinicalTrials.gov JSON, OSF, and Wayback HTML schemas, though manual HTML inspection verified matching outcomes (`69%` PHQ-9, `62.5%` GAD-7) and disclosed retrospective registration. Cross-paper overlap against same-author works (`cluster:team(1)`) was screened on the preprint roster (`6/6` identical authors) without full-text similarity scoring. During this runtime cycle, the `consigliere` MCP server (`get_life_context`, `check_authority`, `log_evidence`) was inactive and unavailable.
