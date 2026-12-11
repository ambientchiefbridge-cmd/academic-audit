# Audit Report: Gamma frequency sensory stimulation in mild probable Alzheimer's dementia patients: Results of feasibility and pilot studies.

- Work ID: `clin-pmc9714926`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0278412`
- PMCID: `PMC9714926`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc9714926` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9714926&retmode=xml` (SHA-256: `13b0f366704772f2a42f858de3ac5148035e380876384cf5bc96bc358ec6bda4`)
- `ctgov_nct04042922` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04042922` (SHA-256: `b21bbbd4725d3f5fc2921b436528b9cd3062ebb2b8501cf4a84ab86c51ae5f68`)
- `ctgov_nct04055376` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04055376` (SHA-256: `903125a3aac231f4375627e97f54fd87e78c475f69d731ecc630a2fa4958c6ed`)

Chan et al. (2022) report two clinical studies of 40 Hz combined visual and auditory stimulation (GENUS) in `PLOS ONE` (received 2022-04-05, accepted 2022-10-11, published 2022-12-01; 189-day editorial turnaround). The Phase 1 acute feasibility study (`NCT04042922`) evaluated single-session EEG entrainment and tolerability at MIT and the University of Iowa in young cognitively normal adults (`n = 13`), older cognitively normal adults (`n = 12` enrolled, `n = 10` with adverse-event data), patients with mild Alzheimer's disease dementia (`n = 16`), and neurosurgical epilepsy patients (`n = 2`), though the Introduction lists `n = 27` cognitively normal volunteers instead of `25`. The Phase 2A single-blinded randomized pilot trial (`NCT04055376`) screened 87 individuals and enrolled 15 mild AD participants (`n = 8` active, `n = 7` control) for daily at-home stimulation, reporting 3-month MRI and neuropsychological outcomes and 4-month actigraphy outcomes after COVID-19 halted 6-month follow-up.

## Audited Claims & Verbatim Quotes

Table 3 (`pone.0278412.t003`) summarizes adverse events across all six study cohorts and states in its column headers and summary rows:

> "acute and chronic GENUS stimulation. Study Phase 1 study Phase 2A study Adverse events (n, %) Young CN (n = 13) Older CN (n = 10) a Mild AD (n = 16) Epilepsy Patients (n = 2) Control (n = 7) Active (n ="

> "(28.5) 2 (25) 0.89 Bored 0 0 0 0 0 1 (12.5) 0.37 Nausea 1 (7.6) 0 0 0 Seizures 0 0 0 0 0 0 ≥1 Adverse Event 1 (7.6) 1 (10) 0 0 2 (28.5) 4 (50) 0.43 No Adverse Events 6 (46.1) 5 (50) 14 (87.5) 0 3 (42.8)"

> "to the nearest integer. Abbreviations: AD, Alzheimer’s Disease; CN, cognitively normal. a Two participants not included due to missing data."

For Phase 1 registration and outcomes, the Methods section states:

> "Study design The Phase 1 study ( NCT04042922 , ClinicalTrials.gov) was performed at the Massachusetts Institute of Technology (MIT) and"

> "study visit, during which the participant underwent EEG recording with sensory stimulation. The primary outcome measures for this study were safety and degree and localization of entrainment. The Phase 2A study was a single-blinded, randomized,"

For Phase 2A registration, CONSORT flow, structural MRI, and cognitive outcomes, the manuscript states:

> "the 3-month but not the 6-month timepoint (see Fig 1 for a CONSORT diagram for the study). The primary outcome measures for this study were safety and compliance. Safety was assessed with adverse events questionnaires completed over weekly"

> "Safety, feasibility, and exploratory outcomes of using chronic daily GENUS for 40 Hz entrainment Eightyseven potential participants were screened, of whom 56 did not meet study criteria ( S1 Table ) due to moderate to severe dementia at"

> "at Month 3 was observed (p = 0.024) ( Fig 4A and 4B ; S5 Table ). The control group (n = 6) exhibited ventricular enlargement (4.34 ± 1.72%, p = 0.0016), while the active group (n = 7) had no significant change in ventricular"

> "At the Month 3 visit, the active group (n = 4) had a significant improvement in accuracy on the FNA-DRT ( Fig 6A ; 3.75 ± 0.96 pts, p = 0.004)"

> "was correlated with increased functional connectivity of the MVN ( Fig 6B ; R 2 = 0.52, R = 0.772, p = 0.028)."

## Deterministic Forensic Verification

Seven deterministic checks were executed in `proof.json` against the canonical JATS XML and ClinicalTrials.gov API v2 records, yielding two confirmed findings (`CONTINGENCY_MARGIN_IMPOSSIBILITY` and `REGISTERED_ENDPOINT_DIVERGENCE`) and five clean checks (`REPRODUCED_CLEAN`).

1. **Table 3 Contingency Margin Impossibility (`chk_table3_adverse_events_contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: Constructing the partition matrix `[[1, 6], [1, 5], [0, 14], [0, 0], [2, 3], [4, 3]]` for `[≥1 Adverse Event, No Adverse Events]` across the six cohorts yields row totals `[7, 6, 14, 0, 5, 7]` (total `39`), failing to match the stated cohort denominators `[13, 10, 16, 2, 7, 8]` (total `56`) in every column. Furthermore, individual event rows exceed `≥1 Adverse Event` in four cohorts: Young CN reports `Sleepy or Drowsy = 5` versus `≥1 Adverse Event = 1`; Older CN reports `Sleepy or Drowsy = 4` versus `1`; Mild AD reports `Light Sensitivity = 1` and `Sleepy or Drowsy = 1` versus `0`; and Control reports `Nervousness or anxiety = 3` versus `2`. In addition, the Table 3 footnote states that percentages are rounded to the nearest integer, whereas 11 cells display one decimal place obtained by truncation rather than rounding (`1/13 = 7.69%` reported as `7.6`, `5/13 = 38.46%` as `38.4`, `1/16 = 6.25%` as `6.2`, `3/7 = 42.86%` as `42.8`).

2. **Phase 1 Retrospective Registration (`chk_nct04042922_retrospective_registration`, `REGISTERED_ENDPOINT_DIVERGENCE`)**: `NCT04042922` records an actual start date of `2019-04-19`, first submission on `2019-07-24` (`retrospective_days = 96 > 90`), and first posting on `2019-08-02` (`105` days after start). No passage in the manuscript discloses retrospective registration.

3. **Five Verified Clean Checks (`REPRODUCED_CLEAN`)**: Phase 2A `NCT04055376` (`chk_nct04055376_phase2a_registry`) was submitted `2019-08-05` prior to its `2019-08-14` actual start (`-9` days), matches actual enrollment `n = 15`, and discloses COVID-19 truncation from 6 months to 3–4 months. Phase 2A CONSORT flow (`chk_phase2a_consort_flow`) conserves exactly (`87 - 72 = 15`; `8 + 7 = 15`). Control ventricular enlargement (`4.34 ± 1.72%`, `n = 6`, `df = 5`, `t = 6.1806`) yields exact `p = 0.001613` matching `0.0016` (`chk_structural_mri_ventricular_nhst`). Active FNA-DRT change (`3.75 ± 0.96`, `n = 4`) passes GRIM/GRIMMER with integer witness `[3, 3, 4, 5]` (`chk_fna_drt_active_grimmer`) and yields `t = 7.8125`, `df = 3`, `p = 0.00437` matching `0.004` (`chk_fna_drt_active_nhst`).

4. **Secondary Textual Observations**: In Results (`Cognition`), the Fig 6B correlation reports `R2 = 0.52, R = 0.772, p = 0.028`, which violates `R^2 = r^2` (`0.772^2 = 0.5960`, whereas `sqrt(0.52) = 0.7211`). In Table 4, Control Month 3 `MoCA` (`n = 6`) reports median `14.05`, which cannot occur as the midpoint of two integer MoCA scores (medians for `n = 6` integers must end in `.0` or `.5`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To satisfy row-sum conservation in Table 3, `[≥1 Adverse Event, No Adverse Events]` would need to sum to `[13, 10, 16, 2, 7, 8]`, meaning `[6, 4, 2, 2, 2, 1]` participants (`17` total) are unaccounted for across the two summary rows. Comparing `No Adverse Events` against individual event totals suggests an empirical pattern: if `≥1 Adverse Event` actually tabulated participants with **more than one** (`>= 2`) adverse event, then the implied single-event counts (`n - No AE - (>=2 AE)`) would be `[6, 4, 2, 0, 2, 1]` for Young CN, Older CN, Mild AD, Epilepsy, Control, and Active, respectively, yielding exact minimum event totals (`1*6+2*1 = 8` vs `1+1+5+1 = 8` in Young CN; `1*4+2*1 = 6` vs `1+1+4 = 6` in Older CN; `1*2+2*0 = 2` vs `1+1 = 2` in Mild AD; `1*2+2*2 = 6` vs `3+1+2 = 6` in Control; `1*1+2*4 = 9 <= 10` in Active). However, the published label literally reads `≥1 Adverse Event`, and even under a `>1` relabeling hypothesis, `Epilepsy Patients (n = 2)` still lists `0` for `No Adverse Events` despite zero recorded events. For the Fig 6B correlation, at `n = 9` (`df = 7`, combining `n = 4` active and `n = 5` control), `R^2 = 0.52` (`R = 0.7211`) produces `t = 2.7538` and `p = 0.02835` (matching `0.028`), whereas `R = 0.772` yields `p = 0.0148`; at `n = 8` (`df = 6`), `R = 0.772` gives `p = 0.0248` and `R^2 = 0.52` gives `p = 0.0435`. Under either `n`, `0.772^2 = 0.5960` cannot equal `0.52` (nor adjusted `R^2`, which equals `0.5383` at `n = 9` and `0.5286` at `n = 8`).

## Falsification Checks & Alternative Explanations

Adversarial falsification tested four benign explanations before finalizing findings. First, Table 3 footnotes were inspected for declared exclusions: footnote `a` explains only why Older CN decreased from `12` to `10` (`Two participants not included due to missing data`) and cannot explain the `6/10` summary sum or deficits in the other five cohorts (`n = 13, 16, 2, 7, 8`). Second, although Methods states that categorical `p`-values used Fisher's exact test, recomputation shows all eight Table 3 `p`-values (`0.18, 0.37, 0.21, 0.35, 0.89, 0.37, 0.43, 0.85`) and Table 2 `Female sex` (`0.74`) match two-sample Student's `t`-tests on binary `0/1` indicators (`0.1786, 0.3688, 0.2115, 0.3457, 0.8866, 0.3688, 0.4346, 0.8469, 0.7377`), while the remaining five Table 2 categorical `p`-values match uncorrected Pearson chi-square tests; because none cross `alpha = 0.05`, these method deviations were not flagged as decision flips. Third, for `NCT04042922`, `80` (`ESTIMATED`) enrollment and status `ACTIVE_NOT_RECRUITING` (`primaryCompletionDate = 2026-04-30`) reflect an ongoing umbrella protocol, so enrollment divergence was excluded from defect parameters and only the `96`-day retrospective registration gap was evaluated. Fourth, reported structural MRI Cohen's `d` values (`0.59` ventricular, `0.26` hippocampal) differ from pooled-SD `d` computed from percent changes (`1.45` and `0.53`), but because raw-volume denominators in `S5 Table` were not audited, those values were not flagged as mathematical impossibilities.

## Limitations & Scope of Verdict

This audit verified the canonical PMC JATS XML (`PMC9714926`) and the two ClinicalTrials.gov v2 JSON records (`NCT04042922`, `NCT04055376`). Supplementary files on PMC S3 (`S1`–`S16`, including `S5 Table`) and the external Harvard Dataverse repository (`doi:10.7910/DVN/56XZ3F`) were not downloaded or re-executed, and figure image blobs were not inspected for dot-level digitization (leaving `n = 8` versus `n = 9` in Fig 6B unresolved). The findings establish arithmetic non-conservation in Table 3 adverse-event summary rows and undisclosed retrospective registration (`96` days) of `NCT04042922`, alongside clean verification of the Phase 2A registry timeline, CONSORT flow, and focal MRI and FNA-DRT parametric tests. These results reflect deterministic source-record verification only and do not imply intent or invalidate the broader EEG entrainment observations.
