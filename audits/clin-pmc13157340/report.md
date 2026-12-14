# Audit Report: Resilience in symptom response to cancer treatment: a new lens for examining variable symptom trajectories in older adults with advanced cancer.

- Work ID: `clin-pmc13157340`
- Track: `clinical-trials`
- DOI: `10.1093/oncolo/oyag094`
- PMCID: `PMC13157340`
- OpenAlex ID: `W7139985328`
- Journal: The oncologist (published 2026-03-20, received 2025-07-29, accepted 2026-03-11, turnaround 225 days)
- Overall verdict: `FINDING_CONFIRMED`
- Audit timestamp (CST): 2026-12-14 07:15 America/Chicago
- Model: `antigravity-hourly`
- Licenses: `CC0-1.0` for `proof.json`, `source_snapshot.json`, `report.md`, and `diagrams/mechanism.svg` with `Apache-2.0` for `repro.py`

## Target Work & Canonical Source Anchors

- `pmc_pmc13157340` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13157340&retmode=xml` (SHA-256 `faa75e906306781283ff44938fc43ef53e8a9f81e7110594e152a7fb31cf001b`)
- `ctgov_nct02054741` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02054741` (SHA-256 `ab89532bc90f5fcdea5616b53c73e89eed8a9107a2ea146b5b099821e248423a`)
- `fig_02_s3` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC13157340.1/oyag094f2.jpg` (SHA-256 `5537781829b964198c151e948042747210080de99af13a7eb87961e8aaee2df5`)
- `supp_docx_s3` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC13157340.1/oyag094_supplementary_data.docx` (SHA-256 `829b0e80fb9fc74204f11309842265cf5d849901bc71665a1ca40d4d538f068d`)

Zhang et al. (10 authors led by Zhihong Zhang and Marie Flannery at the University of Rochester) report a secondary longitudinal analysis of 710 older adults with advanced cancer from the GAP70+ cluster-randomized trial (`NCT02054741`). All 10 XML `<contrib>` elements carry `contrib-type="author"` with zero handling editors (`work_meta.editors = []`). Patients were classified by six-month mortality (`n = 189` deceased, classified as non-resilient) and growth mixture modeling of 24-item PRO-CTCAE symptom severity scores among the `521` patients alive at 6 months, paired with longitudinal linear mixed models of Instrumental Activities of Daily Living (IADL) scores.

Because `priority_profile.json` flagged shared-funder links (`NCI NIH HHS` and `NIA NIH HHS`) with prior confirmed audits featuring `CONTINGENCY_MARGIN_IMPOSSIBILITY` and `REGISTERED_ENDPOINT_DIVERGENCE` (`clin-pmc7808620`, `clin-pmc9714926`, `clin-pmc11405272`, `appl-pmc7850547`), this audit tested every contingency percentage, subgroup margin, trial registry field, and supplementary chart XML series. Cross-checking the published publisher PDF (`PMC13157340.1.pdf`), NIH RePORTER (`UG1CA189961`, `R01CA177592`, `U01CA233167`, `K24AG056589`), related open-access articles (`PMC13173077`, `PMC13800349`), and all `62` reference DOIs in PubMed confirmed zero retracted citations and matching conflict disclosures.

## Audited Claims & Verbatim Quotes

- Baseline marital status (`Table 2`): "Marital status Married/domestic partner 446 (62.8) Other 264 (47.2)"
- Table 2 footnotes: "a Mean and standard deviation. b Standard treatment refers to the therapeutic regimen that adheres to standard dose and scheduling outlined by NCCN guidelines or experimental therapeutics documented in published phase II/III trials. Abbreviations: GA, geriatric assessment; GI, gastrointestinal; GU, genitourinary."
- Results trajectory classification (`Resilience or non-resilience classification`): "In contrast, patients in the other three trajectories (red lines, total n = 395) reflected non-resilient symptom patterns. Among these, one small subgroup ( Non-resilience 3 , n = 29) demonstrated severe symptom burden at baseline with symptom severity steadily increasing over time. The other two trajectories ( Non-resilience 1 , n = 220; Non-resilience 2 , n = 143) began with moderate symptom severity"
- Trajectory table (`Table 3`, 4-class row): "4 13099.8 13180.7 .170 0.722 0.800-0.934 144 (27.6) 29 (5.6) 126 (24.2) 222 (42.6)"
- Six-month survival subsample (`Trajectories of summary severity score`): "Over the six-month follow-up period, 189 patients died, leaving 521 patients alive at 6 months. The GMM analysis utilized data on the summary severity score from 521 patients who were alive at 6 months."
- Abstract demographic and functional summary (`Abstract`): "The study included 710 patients (average age 77.2, 43.2% female, 88.0% receiving chemotherapy). Overall, 17.7% of patients showed resilience in symptom response, which was associated with higher baseline functional status (13.2 vs 12.0, P < .001) and stable functioning over 6 months."

## Deterministic Forensic Verification

Eight kernel checks in `proof.json` yield two confirmed discrepancies (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) and six clean verifications (`REPRODUCED_CLEAN`).

1. `chk-1` (`contingency`, `Table 2` Marital status -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In a sample of `N = 710`, `446` married or partnered patients equals `62.817%` (printed `62.8%`), while `264` patients in the `Other` category equals `37.183%` (`37.2%`), not the printed `47.2%`. Printed marital percentages sum to `110.0%` (`+10.017` percentage-point error).
2. `chk-2` (`contingency`, `Results` non-resilience subgroups -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): Within the `Resilience or non-resilience classification` section, text reports `total n = 395` non-resilient trajectories among `521` survivors yet specifies `Non-resilience 1, n = 220`, `Non-resilience 2, n = 143`, and `Non-resilience 3, n = 29`. Their sum is `392` (`col_total_mismatch`: `3` patients short of `395`, yielding `126 + 392 = 518` rather than `521`).
3. `chk-3` and `chk-4` (`contingency`, `Table 3` and `Table 2` treatment type -> `REPRODUCED_CLEAN`): All four GMM class counts in `Table 3` (`144, 29, 126, 222`) sum to `521` with matching one-decimal percentages, and treatment counts (`146, 328, 151, 85`) sum to `710`.
4. `chk-5` (`registry_diff`, `NCT02054741` -> `REPRODUCED_CLEAN`): The GAP70+ parent trial was prospectively registered on `2014-01-31` (`181` days before start on `2014-07-29`), retains `710` of `733` enrolled subjects (`96.86%`), and has posted ClinicalTrials.gov results (`6`-month survival `0.71` and `0.74`, matching `521 / 710 = 73.4%`). Because this article explicitly presents a secondary exploratory trajectory analysis, differing primary endpoints do not constitute undisclosed outcome switching.
5. `chk-6` (`table_ratio_and_subgroup`, `Baseline IADL` -> `REPRODUCED_CLEAN`): Subgroup baseline means (`13.2` for `n = 126`, `12.0` for `n = 584`) give an unadjusted weighted average of `12.213`, compatible with the printed overall baseline mean of `12.3` (`12.25` in supplementary `chart2.xml`) under arm and cluster mixed-model adjustment.
6. `chk-7` (`llm_and_reference_forensics`, full XML -> `REPRODUCED_CLEAN`) and `chk-8` (`reexecution_sandbox`, `repro.py` -> `REPRODUCED_CLEAN`): Zero conversational assistant prompt patterns appear in `PMC13157340_fullText.xml`, and `repro.py` reproduces `Table 3` resilience (`24.18%` vs `24.2%`) alongside all `Table 2` and `Table 3` arithmetic checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Reproducing `47.2%` from `264` in `Table 2` would require a denominator of `559` (`264 / 559 = 47.227%`), which contradicts `446 + 264 = 710` and the clean percentages printed in `9` of the `10` remaining demographic blocks. A single leading-digit typographical error (`37.2` printed as `47.2`) explains the `+10.0` percentage-point margin excess.

In `Results`, substituting the `Table 3` and `Figure 2` legend values (`222` for `Non-resilience 1` and `144` for `Non-resilience 2`, rather than `220` and `143`) restores exact conservation (`222 + 144 + 29 = 395`, and `126 + 395 = 521`). Three smaller text slips follow the same typographical pattern without forming standalone contingency failures: `Abstract` prints `43.2% female` (`307 / 710 = 43.24%`) whereas `Table 2` prints `308 (43.4%)` (`308 / 710 = 43.38%`), `Figure 3` caption prints `n = 512` alive at 6 months instead of `n = 521` (digit transposition), and `Figure 2` y-axis misspells `"Summary"` as `"Sumamry"`.

Inspecting embedded DrawingML vector charts inside `oyag094_supplementary_data.docx` (`repro.py`) revealed one additional presentation discrepancy in `Figure S1` (`word/charts/chart1.xml`). Although `chart1.xml` is titled `"Mean Summary Severity Score and 95%CI"` and the Word caption states `"Note: CI = Confidence Interval."`, its XML `<c:errBars>` elements store exact `1x SD` values (`9.28416, 9.61472, 9.36058, 9.10917`, matching `SD = 9.3, 9.6, 9.4, 9.1` printed in main text). Actual two-sided `95% CI` half-widths at `N = 706, 621, 521, 451` are `[0.686, 0.758, 0.806, 0.843]`, making the plotted error bars `10.8x` to `13.5x` wider than true confidence intervals. By contrast, `Figure S2` (`word/charts/chart2.xml`, `"Mean IADL Score with 95%CI"`) stores true `95% CI` half-widths (`0.19, 0.22, 0.22, 0.24` against exact `t * SD / sqrt(N)` of `[0.184, 0.220, 0.223, 0.240]`).

## Falsification Checks & Alternative Explanations

1. XML-conversion artifact ruled out: Retrieving and parsing the published Oxford University Press PDF (`PMC13157340.1.pdf`) verified that `47.2` (page 5), `Non-resilience 1, n = 220; Non-resilience 2, n = 143` (page 5), `n = 512` (page 7), and `43.2% female` (page 1) appear identically in the typeset PDF and the JATS XML.
2. Unlisted missing data ruled out: `Table 2` places `Missing 1 (0.1)` under `Race/ethnicity` and `Decline to answer 154 (21.7)` under `Income`, leaving `Marital status` at full `446 + 264 = 710` with zero missing entries. `Methods` specifies inclusion of all `710` participants with at least one PRO-CTCAE record and GMM estimation over all `521` six-month survivors.
3. Conflicting author disclosures and retracted citations checked: All four NIH awards (`UG1CA189961`, `R01CA177592`, `U01CA233167`, `K24AG056589`) resolved to University of Rochester investigators in NIH RePORTER, PubMed checks on related articles (`PMC13173077`, `PMC13800349`) matched `"None declared"` (a Gilead grant on `PMID 42790294` carries a 2027 issue date after `2026-03-20`), and PubMed plus EuropePMC queries returned `0` retracted DOIs across the `62` cited references.

## Limitations & Scope of Verdict

Because `PMC13157340` states that underlying patient-level PRO-CTCAE and IADL trajectories are available only on reasonable request, individual longitudinal Mplus growth-mixture models, LMR-LRT likelihood ratios (`Table 3` `P = 0.170` for the 4-class vs 3-class model), and SAS `PROC MIXED` regressions could not be re-estimated from microdata. The `FINDING_CONFIRMED` verdict rests strictly on deterministic margin and percentage arithmetic contradictions verified directly in `Table 2` and the `Results` text (`chk-1` and `chk-2`), supplemented by embedded XML chart verification of `Figure S1`. The `consigliere` MCP server was inactive during this audit cycle, so remote `log_evidence` could not be recorded.
