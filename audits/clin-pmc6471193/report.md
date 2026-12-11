# Audit Report: PHAGE Study: Effects of Supplemental Bacteriophage Intake on Inflammation and Gut Microbiota in Healthy Adults.

- Work ID: `clin-pmc6471193`
- Track: `clinical-trials`
- DOI: `10.3390/nu11030666`
- PMCID: `PMC6471193`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc6471193` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6471193&retmode=xml` (SHA-256: `f4d644e94eb7df6ecae5520d0140a99b705f7967ccae18dde00d0028bb38a48d`)
- `ctgov_nct03269617` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03269617` (SHA-256: `ba2acd0186725452472c83ecee9dea4228f4cdf3f221de9ca5f98a70b9e9d543`)

Febvre et al. (2019) report a randomized, double-blind, placebo-controlled crossover trial (`NCT03269617`, Colorado State University IRB `#16-6666HH`) evaluating 28 days of daily supplementation with a commercial four-strain *Escherichia coli*-targeting bacteriophage cocktail (`PreforPro`, 10^6 phages per 15 mg capsule) versus rice maltodextrin and coconut triglyceride placebo, separated by a washout period of at least two weeks. Of 43 enrolled healthy adults aged 18 to 65 with self-reported gastrointestinal distress, 36 completed at least one arm and 32 completed the full crossover; analyses in `PMC6471193` use the 36-participant sample (`n = 21` in the baseline *E. coli* responder subset). Publisher JATS metadata record receipt on January 21, 2019, acceptance on March 14, 2019 (52-day turnaround), and publication on March 20, 2019. Safety and tolerability endpoints from the same cohort were published separately in Gindin et al. (2018/2019, `10.1080/07315724.2018.1483783`).

## Audited Claims & Verbatim Quotes

- **Registration and ethics claim (`pmc_pmc6471193`, Section 2.2):**
  > "#16-6666HH, and all participants provided written informed consent prior to beginning the study. The study is also registered at clinicaltrials.gov as NCT03269617 [ 9 ]."
- **Enrollment and analyzed sample size (`pmc_pmc6471193`, Section 2.1):**
  > "43), 36 completed at least one arm of the study and 32 of those completed the entire study. The data shown here represent analysis from these 36 participants."
- **Canonical registry dates (`ctgov_nct03269617`, `statusModule`):**
  > "\"COMPLETED\", \"expandedAccessInfo\": { \"hasExpandedAccess\": false }, \"startDateStruct\": { \"date\": \"2016-10-01\", \"type\": \"ACTUAL\" }, \"primaryCompletionDateStruct\": { \"date\": \"2017-05-30\", \"type\": \"ACTUAL\""
  > "\"completionDateStruct\": { \"date\": \"2017-05-30\", \"type\": \"ACTUAL\" }, \"studyFirstSubmitDate\": \"2017-08-01\", \"studyFirstSubmitQcDate\": \"2017-08-30\", \"studyFirstPostDateStruct\": { \"date\": \"2017-09-01\","
  > "\"type\": \"ACTUAL\" }, \"lastUpdateSubmitDate\": \"2019-04-02\", \"lastUpdatePostDateStruct\": { \"date\": \"2019-04-04\", \"type\": \"ACTUAL\" } }, \"sponsorCollaboratorsModule\": { \"responsibleParty\": { \"type\": \"PRINCIPAL_INVESTIGATOR\","
- **Canonical primary outcome (`ctgov_nct03269617`, `outcomesModule`):**
  > "\"otherNames\": [ \"rice maltodextrin\" ] } ] }, \"outcomesModule\": { \"primaryOutcomes\": [ { \"measure\": \"Microbiota modulation\", \"description\": \"Use of 16s rRNA sequencing of stool samples to determine whether the administered"
- **Headline cytokine and lipid claims (`pmc_pmc6471193`, Section 3.2, Section 3.3, Table 1, Table 2):**
  > "responses across timepoints or between treatments in these parameters, with one exception. Interleukin-4 (Il-4) was significantly reduced from baseline after 28 days of phage consumption ( p = 0.002; CI = -15.63 to -3.67) ( Table"
  > "1.85 (±0.13) 1.73 (±0.12) Il-2 (pg/mL) 2.24 (±0.14) 2.15 (±0.18) 2.46 (±0.28) 2.36 (±0.31) Il-4 (pg/mL) 69.48 (±5.75) a 59.83 (±4.43) b 63.79 (±4.95) a,b 61.71 (±3.88) a,b Il-5 (pg/mL) 8.16 (±3.26)"
  > "0) and day 28 of the placebo period ( p = 0.045; CI = 0.00 to 0.18), possibly driven by a trend toward reduced HDL cholesterol during this period ( p = 0.08; CI = -3.87 to -1.75) ( Table 1 ). However, these statistical differences are unlikely"

## Deterministic Forensic Verification

Five deterministic kernel checks were executed against the SHA-256-pinned JATS XML and ClinicalTrials.gov APIv2 JSON records:

1. **Registry Alignment and Timing (`chk_registry_diff_nct03269617`, `registry_diff`):** Confirmed `REGISTERED_ENDPOINT_DIVERGENCE`. Although the published primary focus (gut microbiota modulation via 16S rRNA sequencing) matches the registered primary outcome (`Microbiota modulation`, token Jaccard = `0.25`) and the analyzed sample size (`36` of `43` enrolled, ratio = `0.8372`) remains within the 25% attrition threshold, `NCT03269617` was first submitted on `2017-08-01` and first posted on `2017-09-01` for a study that started on `2016-10-01` and reached both primary and overall completion on `2017-05-30`. First submission occurred `304` days after study start (exceeding the 90-day retrospective registration threshold) and `63` days after completion (`94` days to public posting), without disclosure in Section 2.2 or elsewhere in the manuscript. The registry record also shows a post-completion update submitted on `2019-04-02` and posted on `2019-04-04` (`674` days after completion and `15` days after journal publication).
2. **Interleukin-4 Confidence Interval Consistency (`chk_regression_il4`, `regression_consistency`):** Verified `REPRODUCED_CLEAN`. The reported Il-4 change from Treatment `t = 0` (`69.48 pg/mL`) to `t = 28` (`59.83 pg/mL`) is `-9.65 pg/mL`, matching the exact midpoint of the reported 95% CI (`-15.63` to `-3.67 pg/mL`, half-width `5.98`). With `df_resid = 35`, `t = -3.276` corresponds to `p = 0.00238`, consistent with the reported `p = 0.002`.
3. **Tabular Terminal-Digit Uniformity (`chk_synthetic_terminal_digits`, `synthetic_data_forensics`):** Verified `REPRODUCED_CLEAN`. Across `141` qualifying multi-decimal entries (at least 2 decimal places and 3 significant digits) extracted from Table 1 and Table 2, trailing digits (`0` through `9`) show counts `[7, 18, 11, 17, 14, 22, 19, 11, 11, 11]` against `14.1` expected per digit (`chi2(9) = 14.1064`, `p = 0.1186`; `G = 14.2070`, `p = 0.1151`), well above `alpha = 0.0005`.
4. **Peer-Review Chronology (`chk_editorial_timeline`, `editorial_and_cartel_forensics`):** Verified `REPRODUCED_CLEAN`. The JATS history (`2019-01-21` received, `2019-03-14` accepted, `2019-03-20` published) is monotonic with a `52`-day editorial turnaround.
5. **Text Residue and Reference Checks (`chk_llm_residue`, `llm_and_reference_forensics`):** Verified `REPRODUCED_CLEAN` with `0` conversational AI boilerplate hits in the JATS XML. Separately, all `29` extracted reference DOIs resolved via OpenAlex with zero retractions.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under prospective clinical trial registration standards, a public registry record must be submitted before or near participant enrollment (`start_date = 2016-10-01`, or within the kernel's `90`-day tolerance ending `2016-12-30`) so that primary endpoints, secondary biomarker panels, and planned enrollment (`40` volunteers in `detailedDescription` versus `43` actual in `enrollmentInfo`) are locked prior to outcome observation. Here, first submission occurred on `2017-08-01`—`214` days past the `90`-day cutoff and `63` days after final data collection (`2017-05-30`)—eliminating any pre-completion timestamped public record. Wayback Machine CDX queries confirm no archived `ClinicalTrials.gov` snapshot exists prior to `2019-09-29`, leaving pre-completion protocol state unverifiable.

Secondary reporting discrepancies outside the five kernel checks were also observed by inspection. First, Section 3.2 pairs `p = 0.08` for placebo HDL cholesterol change with `CI = -3.87 to -1.75`, an interval that excludes zero (midpoint `-2.81`, half-width `1.06`, implying `|t| > 5` and `p < 0.0001` under any symmetric CI). Given Table 1 placebo HDL means of `65.74` (`t = 0`) and `63.91` (`t = 28`, difference `-1.83 mg/dL`), a 95% CI consistent with `p = 0.08` (`SE` near `1.02`) would be approximately `[-3.89, +0.23]`, pointing to a likely sign or transcription error in the upper bound (`-1.75`). Second, Table 1's footnote states `Data represent means (±SD)`, whereas reported spreads (such as `±4.93 mg/dL` for total cholesterol `189.70 mg/dL`) match standard errors (`SEM`) and Table 1 lists plasma triglycerides in `ng/dL` (`99.94 ± 9.11`) rather than `mg/dL` (given `vLDL = 20.21 mg/dL`).

## Falsification Checks & Alternative Explanations

To rule out benign explanations for the confirmed registration timing discrepancy, the entire `PMC6471193` JATS XML was searched for `"NCT03269617"`, `"register"`, `"retrospect"`, `"protocol"`, `"amendment"`, `"2016"`, and `"2017"`. Only one sentence in Section 2.2 mentions `NCT03269617`, citing Gindin et al. (`[9]`) with no mention of trial start date, completion date, or post-completion registration (`amendment_disclosure_searched = true`). Cross-checking Gindin et al. (`10.1080/07315724.2018.1483783`) and the `NCT03269617` JSON confirms `2016-10-01` and `2017-05-30` are marked `"ACTUAL"` rather than estimated dates, ruling out placeholder date artifacts. Because crossover baseline visits (`Treatment t = 0` and `Placebo t = 0`) represent repeated measurements on the same participants rather than independent randomized arms, Carlisle-Stouffer baseline balance testing was intentionally excluded to avoid false positives.

## Limitations & Scope of Verdict

This audit evaluates only the canonical `PMC6471193` JATS XML, the `NCT03269617` ClinicalTrials.gov APIv2 record, Wayback CDX archives, and OpenAlex reference metadata. Raw 16S rRNA `.biom` sequencing files, participant-level covariate spreadsheets, and the supplementary PDF (`nutrients-11-00666-s001.pdf`) were not bundled for re-execution, so linear mixed-model estimates, EdgeR differential-abundance `q`-values, and the exact source of the Section 3.2 HDL confidence-interval typo could not be recomputed from microdata. The confirmed finding pertains solely to the verifiable, undisclosed post-completion timing of `NCT03269617` registration and makes no inference regarding author intent or the validity of the underlying laboratory measurements.
