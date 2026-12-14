# Audit Report: Audiomotor prediction errors drive speech adaptation even in the absence of overt movement

- Work ID: `psyc-pmc13298988`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pbio.3003862`
- PMCID: `PMC13298988`
- OpenAlex ID: `W4401669774`
- Journal: PLOS Biology

## Target Work & Canonical Source Anchors

Parrell, Bae, Naber, Kim, Niziolek, and McDougle (2026) tested speech motor adaptation without overt movement. Speakers planned speech, withheld vocalization, and heard a shifted first vowel formant (`F1`, plus or minus 125 mels). Experiment 1 (`n = 30` adults) compared movement triplets against stop-signal no-movement triplets. Experiment 2 (`n = 30` adults) compared movement triplets against cued passive observation triplets to isolate planning-driven sensory prediction errors.

| Source ID | Kind | Identifier or Locator | SHA-256 Digest |
| :--- | :--- | :--- | :--- |
| `pmc_pmc13298988` | `jats_xml` | PMCID `PMC13298988` (`efetch.fcgi`) | `5fb565e61fa5a97e49268d5d997e46ff17a2fa8371352ef3cbb5bc1d826b371c` |
| `osf_exp1` | `public_url_blob` | OSF `EXP1_statTable_30s_50-125.txt` (`347,023` bytes) | `abf73dffad20a768924c798362084f6cb26091a17d85d030a746278de5c79dd0` |
| `osf_exp2` | `public_url_blob` | OSF `EXP2_statTable_30s_50-125.txt` (`348,163` bytes) | `4153e78615ea200b77c5bb37e7d0d4284cb2edf5c9397430e5b8025d50de2e4f` |
| `nsf_2120506` | `public_url_blob` | NSF Award `BCS 2120506` JSON (`api.nsf.gov`) | `1157369bc02b2627b39b5bb0b3755af7785e2e30c23fc416cdf69451af805351` |
| `oa_ref_kim2022` | `openalex_canonical_json` | DOI `10.1073/pnas.2204379119` | `12af2aad0ed79d685432bbfb7255da8e4a5565e48a73af14f6f7031c50384a29` |
| `oa_ref_hantzsch2022` | `openalex_canonical_json` | DOI `10.7554/eLife.73694` | `33b0b1ab6f760b144d587b92818195441cb2906a082ccda5ac2de67dcf037714` |
| `oa_ref_babel2012` | `openalex_canonical_json` | DOI `10.1016/j.wocn.2011.09.001` | `90b13581c31161e4a106bd0a92f21a6b8e4216a23167bb301eea54099ba87b60` |

PLOS Biology received the manuscript on `2026-01-30`, accepted it on `2026-06-04` after a 125-day peer review, and published it on `2026-06-15`. Note that the canonical JATS XML lists six authors (`Parrell`, `Bae`, `Naber`, `Kim`, `Niziolek`, `McDougle`) and one academic editor (`Johanna Rimmele`, `contrib-type="editor"`), correcting an upstream starter metadata omission of `Caroline A. Niziolek`. Five S3 figures (`pbio.3003862.g001.jpg` to `g005.jpg`) were visually inspected and show no image duplication.

## Audited Claims & Verbatim Quotes

Every quantitative check anchors to verbatim passages in `pmc_pmc13298988`. In Results, Experiment 1 reports a combined main effect of perturbation direction (`F(1, 10,724) = 59.25, p < 1 x 10^-13`) and an interaction between movement condition and perturbation direction (`F(1, 10,725) = 16.3414, p < 0.0001`). Post-hoc contrasts show adaptation following both movement trials (`2.3 +/- 0.8 mels` downward vs `-6.2 +/- 0.8 mels` upward, `t(10722) = 7.5, p < 0.0001, d = 0.23`) and no-movement trials (`0.5 +/- 0.7 mels` downward vs `-2.1 +/- 0.8 mels` upward, `t(10736) = 2.9, p = 0.004, d = 0.07`).

Separate Experiment 1 models report single-trial adaptation (`t(5369) = 2.014, p = 0.04` in no-movement trials) and aftereffects (`t(5328) = 4.997, p < .0001` in movement trials and `t(5341) = 2.110, p = 0.03` in no-movement trials). Results also report a subject-level correlation across conditions (`Fig 3D, r = 0.36, p = 0.053`). Experiment 2 reports significant interaction (`F(1, 11,842) = 35.27, p < .001`) driven by movement trials (`t(11824) = 7.84, p < .0001`) and null effects in passive observation (`t(11846) = 0.63, p = .529`).

Funding disclosures name NIH grants `R01 NS134754`, `R01 DC019134`, `R01 DC017091`, and `R01 NS132926`, plus NSF grant `BCS 2120506`. Data Availability directs readers to `https://osf.io/xqztr` for all trial tables and analysis scripts.

## Deterministic Forensic Verification

Re-executing the trial-level OSF datasets in pure Python REML (`repro.py`) reproduces every fixed-effect estimate, contrast, Satterthwaite degree of freedom, F-statistic, and t-statistic from the published paper.

| Check ID or Group | Kernel & Mode | Recomputed Result | Published Target | Verdict |
| :--- | :--- | :--- | :--- | :--- |
| `chk_repro_script` | `reexecution_sandbox` (`repro.py`) | `F(1, 10725.31) = 16.3414` (`N = 10,754`) | `F(1, 10,725) = 16.3414` | `REPRODUCED_CLEAN` |
| `chk_nhst_exp1_*` (7 tests) | `nhst` (`F`, `t`, `r`) | Exact p matches (e.g. `t = 2.9 -> 0.00374`, `t = 2.014 -> 0.04406`, `t = 2.110 -> 0.03490`) | `0.004`, `0.04`, `0.03`, `0.053` | `REPRODUCED_CLEAN` |
| `chk_nhst_exp2_*` (4 tests) | `nhst` (`F` and `t`) | `F(1, 11842) = 35.27 -> 2.9e-9`, `t(11846) = 0.63 -> 0.5287`, `t(5933) = -0.38 -> 0.7040` | `< .001`, `.529`, `.702` | `REPRODUCED_CLEAN` |
| `chk_grant_nsf_2120506` | `grant_and_ethics_forensics` | Active UW-Madison award (`Niziolek`, `Parrell`), 2021-09 to 2025-08 | `BCS 2120506` | `REPRODUCED_CLEAN` |
| `chk_editorial_timeline` | `editorial_and_cartel_forensics` | `125` days review (`2026-01-30` to `2026-06-04`), `+11` days to pub | Journal peer review | `REPRODUCED_CLEAN` |
| `chk_llm_prompt_residue` | `llm_and_reference_forensics` | `0` boilerplate hits across full XML | Clean manuscript | `REPRODUCED_CLEAN` |
| `chk_cite_kim2022`, `hantzsch2022`, `babel2012` | `citation_forensics` | `title_jaccard = 1.0`, shared surnames verified | Cited DOIs | `REPRODUCED_CLEAN` |

## Counterfactual Mechanism & Sensitivity Analysis

![OSF raw data and REML mixed-model reconstruction diagram](diagrams/mechanism.svg)

Each OSF table (`EXP1_statTable_30s_50-125.txt` and `EXP2_statTable_30s_50-125.txt`) holds `6,480` triplet rows (`30` participants x `216` triplets). The R markdown file `analyze_EXP1_EXP2.Rmd` contains commented-out alternative models (`lme1` and `lme2`) that retain failed stop trials (`failed == 1`) alongside the primary filtered models (`failed == 0`). Under that unfiltered counterfactual in Experiment 1 (`12,716` observations instead of `10,754`), the interaction statistic shifts from `F = 16.3414` to `F = 20.3534`, while the no-movement differential effect drops from `2.6618 mels` (`t = 2.9133, p = 0.0036`) to `2.0432 mels` (`t = 2.4584, p = 0.0140`). Excluding trials with overt acoustic leakage cleanly isolates plan-driven adaptation without changing statistical significance.

Across Figure 3D definitions, computing each participant's score as the unweighted average of adaptation (`fVal`) and aftereffects (`fValreten`) differences gives `r = 0.356244, p = 0.053329`, matching the published `r = 0.36, p = 0.053`. Pooling all raw observations per participant shifts the estimate slightly to `r = 0.361866, p = 0.049417`.

## Falsification Checks & Alternative Explanations

Because `priority_profile.json` links `psyc-pmc13298988` to prior findings via shared funders (`NINDS NIH HHS` and `National Science Foundation`) and venue (`PLoS Biology`), this audit explicitly tested decision-flipping p-values, undeclared subsets, regression or subgroup arithmetic errors, and grant contradictions. Every mixed-model estimate reproduces to four decimal places from the public OSF pipeline. Zero NIH or NSF grant contradictions appear across `R01NS134754`, `R01DC019134`, `R01DC017091`, `R01NS132926`, and `BCS 2120506`, all of which confirm PI and institutional overlap. All `68` cited PMIDs and `3` non-PMID DOIs show zero retractions, and `0` bibliography references cite the handling editor.

Three minor clerical items appear without affecting inference or model outputs. First, Experiment 2 reports `0` to `115` excluded observation triplets out of `144` in Methods (implying a minimum near `29` remaining trials) while writing `(127-140)` remaining triplets in Results and Methods. The OSF table contains `[27, 144]` valid observation triplets (`median 137`, interquartile range `128.25` to `140.75`), confirming that `[127-140]` likely reflects an interquartile range or digit typo while all `11,854` valid observations enter the LME. Second, Methods lists median tracking-error rates of `0.03%` and `0.07%` across participants. Missing `fVal` entries in the OSF tables instead show medians of `0.69%` (`failed == 0`) or `0.93%` (all rows) in Experiment 1 and `2.08%` in Experiment 2. Mean stop failures in Experiment 1 are `23.4%` (`2.8%` to `61.8%`) against reported `22%` (`3%` to `62%`). Third, Figure 5D and Figure 5E y-axis labels contain a spelling typo (`diff. adaptaion`).

## Limitations & Scope of Verdict

Raw acoustic waveforms, Praat TextGrids, and trial spectrograms sit outside the OSF tabular deposit. This audit therefore relies on the trial-level formant change tables (`EXP1_statTable_30s_50-125.txt` and `EXP2_statTable_30s_50-125.txt`) and visual review of the S3 figures. Interventional clinical trial registries, preprints, and automated pixel-array scripts do not apply here. Within these explicit bounds, all inferential statistics, grant records, peer-review dates, and cited references reproduce cleanly (`REPRODUCED_CLEAN`).

## License & AI-Assistance Disclosure

Audit metadata, prose, and `diagrams/mechanism.svg` in this bundle are dedicated under `CC0-1.0`. The reproduction script `audits/psyc-pmc13298988/repro.py` is licensed under `Apache-2.0`. This audit was produced with assistance from `antigravity-hourly` and verified deterministically against canonical public sources.

## Reproduction steps

Verify the full audit bundle with live OSF, PubMed Central, NSF Award, and OpenAlex fetches, or run the standalone reproduction script directly after fetching cached OSF blobs:

```bash
python tools/verify_audit.py psyc-pmc13298988 --live-fetch
python audits/psyc-pmc13298988/repro.py
```
