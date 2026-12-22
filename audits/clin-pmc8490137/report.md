# Forensic Audit: clin-pmc8490137 (REMDACTA Trial)

Verdict: REPRODUCED_CLEAN

## Target Work & Canonical Source Anchors

This audit examines "Tocilizumab and remdesivir in hospitalized patients with severe COVID-19 pneumonia: a randomized clinical trial" (REMDACTA), published in Intensive Care Medicine in October 2021 (DOI 10.1007/s00134-021-06507-x, PMCID PMC8490137, PMID 34609549, OpenAlex W3202802293, ISSN 0342-4642). The paper reports a phase 3, randomized, double-blind, placebo-controlled, multicenter trial comparing tocilizumab plus remdesivir against placebo plus remdesivir in hospitalized adults and adolescents requiring more than 6 L/min of supplemental oxygen. JATS XML metadata record a submission date of 2021-07-13, an acceptance date of 2021-08-07 (25-day review turnaround), and an electronic publication date of 2021-10-05. No handling editors are listed in the JATS XML `<contrib>` elements; all 21 contributor entries carry `contrib-type="author"`.

Two canonical public sources were retrieved on 2026-12-21 at 22:25:07 CST (2026-12-22T04:25:07Z) and pinned by SHA-256 hash in `source_snapshot.json`:

1. NCBI PMC E-utilities JATS XML for PMC8490137 (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8490137&retmode=xml`), SHA-256 `40257ce1fcd5c8257876c3091ab8a19b31f91b65cce2afe1ce5787ffea9f5875` (108,540 bytes).
2. ClinicalTrials.gov API v2 JSON record for NCT04409262 (`https://clinicaltrials.gov/api/v2/studies/NCT04409262`), SHA-256 `db3dec9341c76bb8254bac1ef3967b09a4f633515e02223887aff2fde428708a` (212,313 bytes).

Priority ranking (`priority_profile.json`, score 27.72) flagged zero confirmed links and zero clean links to prior completed audits in this repository; catalog-level author and institution cluster tags reflected un-audited works rather than prior findings.

## Audited Claims & Verbatim Quotes

Primary outcome and enrollment (Abstract Results, `/pmc-articleset/article/front/article-meta/abstract/sec[3]/p`): "Among 649 enrolled patients, 434 were randomly assigned to tocilizumab plus remdesivir and 215 to placebo plus remdesivir. 566 patients (88.2%) received corticosteroids during the trial to day 28. Median time from randomization to hospital discharge or "ready for discharge" was 14 (95% CI 12–15) days with tocilizumab plus remdesivir and 14 (95% CI 11–16) days with placebo plus remdesivir [log-rank P = 0.74; Cox proportional hazards ratio 0.97 (95% CI 0.78–1.19)]."

Protocol amendment disclosure (Methods Outcomes, `/pmc-articleset/article/body/sec[3]/sec[2]/p[2]`): "The primary outcome was initially defined as clinical status assessed by the investigator using a 7-category ordinal scale of clinical status on day 28, but this was changed to time from randomization to hospital discharge or "ready for discharge" to day 28 in response to evolving external data, including results from COVACTA and EMPACTA, which suggested that time to discharge was a more sensitive outcome for trials in this patient population [8, 9]. The amendment was finalized in September 2020, and the original primary outcome was retained as a secondary outcome."

Table 1 reports baseline continuous variables for the modified intention-to-treat (mITT) population (tocilizumab + remdesivir N = 430; placebo + remdesivir N = 210): age 60.1 ± 13.3 vs 58.2 ± 13.3 years, weight 94.4 ± 26.5 vs 96.4 ± 25.3 kg, NEWS2 score 6.5 ± 2.3 vs 6.4 ± 2.4, prior remdesivir duration 1.3 ± 0.7 (n = 83) vs 1.5 ± 0.6 days (n = 40), and time since first COVID-19 symptom 8.8 ± 4.8 vs 8.9 ± 4.7 days. Table 2 reports Day 14 clinical status across the 7-category ordinal scale (tocilizumab + remdesivir N = 428 evaluable; placebo + remdesivir N = 210), Day 28 mortality ("78 (18.1) [14.5–21.8]" vs "41 (19.5) [14.2–24.9]", P = 0.69), and Day 60 mortality ("97 (22.6) [18.6–26.5]" vs "54 (25.7) [19.8–31.6]", P = 0.39).

## Deterministic Forensic Verification

Seven kernel checks were executed deterministically against the pinned XML and registry JSON, and all seven returned `REPRODUCED_CLEAN`.

![REMDACTA deterministic verification summary](diagrams/mechanism.svg)

1. `chk-nct04409262-registry-alignment` (`registry_diff`): NCT04409262 lists "Time to Hospital Discharge or \"Ready for Discharge\" up to Day 28" as the primary outcome with timeframe "Up to Day 28" and actual enrollment of 649. Token Jaccard overlap against the published outcome string is 0.8333, and the analyzed-to-registered mITT ratio is 640 / 649 = 0.9861. Zero divergences were flagged even with `disclosed_in_paper` set to false.
2. `chk-table1-carlisle-stouffer` (`baseline_carlisle`): Across the five continuous baseline variables in Table 1, Welch two-sample p-values range from 0.0905 (age) to 0.8020 (time since first symptom). The independent Stouffer Z is 0.8129 (two-sided p = 0.4163), the correlation-adjusted Stouffer Z at rho = 0.5 is 0.4693 (two-sided p = 0.6389), and the Fisher combined p-value is 0.2356, all compatible with random 2:1 allocation.
3. `chk-table1-grim-news2-tcz` (`grim`): For the integer NEWS2 score on [0, 20] with N = 430, the effective rounding granularity is 1 / 430 = 0.0023, so reported mean 6.5 is feasible.
4. `chk-table2-day14-ordinal-tcz` (`contingency`): The seven tocilizumab + remdesivir Day 14 counts (231, 11, 38, 41, 21, 43, 43) sum to 428, matching Table 2 footnote e (two of 430 mITT patients lacked postbaseline ordinal data to Day 14). Every published percentage reproduces within rounding (53.97%, 2.57%, 8.88%, 9.58%, 4.91%, 10.05%, 10.05%).
5. `chk-table2-day14-ordinal-pbo` (`contingency`): The seven placebo + remdesivir Day 14 counts (110, 4, 24, 14, 14, 24, 20) sum to 210 exactly, and all seven published percentages match within rounding (52.38%, 1.90%, 11.43%, 6.67%, 6.67%, 11.43%, 9.52%).
6. `chk-table2-mortality-d28` (`contingency`): Day 28 mITT mortality (78/430 = 18.14%, 41/210 = 19.52%) yields grand total 640 and matches Table 2. Unadjusted chi-square p = 0.6726, Yates p = 0.7532, and Fisher exact p = 0.6667 align with the reported stratified Cochran-Mantel-Haenszel p = 0.69 (NCT04409262 p = 0.6944).
7. `chk-table2-mortality-d60` (`contingency`): Day 60 mITT mortality (97/430 = 22.56%, 54/210 = 25.71%) yields grand total 640 and matches Table 2. Unadjusted chi-square p = 0.3773, Yates p = 0.4331, and Fisher exact p = 0.3744 align with the reported stratified CMH p = 0.39 (NCT04409262 p = 0.3919).

Outside the seven bound kernel checks, secondary manual verification checked 144 reported percentages across Tables 1, 2, 3, and body text; Cox hazard ratios and log-rank p-values against posted ClinicalTrials.gov results (primary HR 0.965, 95% CI 0.78 to 1.19, p = 0.7414 vs published 0.97 and 0.74; MV/death HR 0.980, p = 0.8993 vs 0.98 and 0.90; Day 28 death HR 0.948, p = 0.7867 vs 0.95 and 0.79); and raw Day 14 ordinal means reconstructed from category counts (2.792 vs reported 2.8; 2.857 vs reported 2.9).

## Counterfactual Mechanism & Sensitivity Analysis

Two apparent numerical tensions were tested quantitatively before assigning the clean verdict.

First, for the prior remdesivir duration rows in Table 1 (1.3 ± 0.7 days, n = 83; 1.5 ± 0.6 days, n = 40), a bounded-moment feasibility check restricted strictly to the interval [1, 2] returns infeasible because the Popoviciu upper bound on SD over [1, 2] is 0.458 for mean 1.3 and 0.500 for mean 1.5. However, checking the eligibility text in Methods and NCT04409262 shows the amendment restricts prior exposure by dose count (<=2 doses), not elapsed calendar days. On [0, 2] (for instance, same-day partial exposure coded as 0 or 0.5 days) or [1, 3] (for instance, two doses spanning three calendar days or protocol deviations), both reported SDs fall well inside Popoviciu bounds (maximum SD 0.954 and 0.866 on [0, 2]).

Second, the Abstract reports Day 28 deaths as 78 (18.2%) and 42 (19.7%), whereas Table 2 reports 78 (18.1%) and 41 (19.5%), and NCT04409262 `adverseEventsModule` lists 97 and 55 deaths. Comparing populations resolves all three sets: the Abstract quotes Day 28 safety-population deaths matching Table 3 (N = 429 and N = 213), Table 2 reports Day 28 mITT deaths (N = 430 and N = 210), and ClinicalTrials.gov `adverseEventsModule` spans through Day 60 (matching Table 2's 97 mITT TCZ deaths and 54 mITT PBO deaths plus one death among the two remdesivir-only patients assigned to the PBO safety arm). In the body text, 48 patients (22.7%) received a second placebo infusion; 48 / 213 = 22.54%, while 48 / 211 placebo-exposed patients = 22.75% (0.16 percentage point denominator difference from excluding the two remdesivir-only patients).

## Falsification Checks & Alternative Explanations

Four targeted falsification checks were applied:

1. Disclosed protocol amendment: The September 2020 switch of the primary outcome from Day 28 7-category ordinal scale to time to hospital discharge is explicitly disclosed in Methods (Sec4) and Strengths and Weaknesses (Sec12), and the original outcome is retained as a secondary endpoint and posted in NCT04409262.
2. Randomized vs mITT baseline population: ClinicalTrials.gov `baselineCharacteristicsModule` reports placebo age SD as 13.6 (N = 215 randomized), whereas Table 1 reports 13.3 (N = 210 mITT). That 0.3-year difference reflects the five excluded placebo patients rather than a transcription error.
3. Table 1 mechanical ventilation vs ordinal categories 5 and 6: In the placebo arm, ordinal 5 + 6 equals 9 + 13 = 22, matching mechanical ventilation (22). In the tocilizumab arm, ordinal 5 + 6 equals 39 + 26 = 65 versus mechanical ventilation 59, consistent with non-invasive organ support or ECMO classification definitions documented in Table 1 footnotes.
4. Sponsor and conflict disclosures: F. Hoffmann-La Roche Ltd. funded the trial and appears in JATS `<funding-group>`. Seventeen of 21 authors disclose sponsor employment, stock, grants, patents, or advisory relationships with Roche, Genentech, Gilead, or related firms in the Declarations section; four authors (PR, AWC, JG-D, IG) declare nothing to disclose and carry no JATS ORCID identifiers.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers only the summary statistics, table conservation checks, baseline randomization balance, and ClinicalTrials.gov NCT04409262 alignment verified from the public JATS XML and API v2 JSON snapshots. It does not re-execute individual patient-level survival models, Cox proportional-hazards assumptions, or subgroup interaction tests, because participant-level data require controlled-access requests via Vivli.org. The three Online Resource supplementary files (two PDFs and one DOCX containing the full protocol, statistical analysis plan, Figs. S1–S3, and Tables S1–S3) were not fetched or parsed in this run, and historical ClinicalTrials.gov version change logs prior to the current API v2 snapshot were not retrieved. Verification of competing-interest declarations was limited to intra-document inspection; external comparator XML records were not queried for authors without ORCIDs.

## License & AI-Assistance Disclosure

Structured verification files (`proof.json`, `source_snapshot.json`, `manifest.json`, `timestamp_proof.json`, and `diagrams/mechanism.svg`) and this report (`report.md`) are released under CC0-1.0 Universal (`https://creativecommons.org/publicdomain/zero/1.0/`). Repository verification code under `tools/` is licensed under Apache-2.0.

This audit was drafted and executed with AI assistance (`antigravity-hourly`), using deterministic Python verification modules under `tools/forensics/`. All quoted text, numerical bindings, SHA-256 hashes, and verdict checks are independently validated by `tools/verify_audit.py` against the pinned public sources.
