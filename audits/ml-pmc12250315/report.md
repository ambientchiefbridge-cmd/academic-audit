# Audit Report: Short-horizon neonatal seizure prediction using EEG-based deep learning.

- Work ID: `ml-pmc12250315`
- Track: `ml-compbio`
- DOI: `10.1371/journal.pdig.0000890`
- PMCID: `PMC12250315`
- Journal: PLOS digital health

## Target Work & Canonical Source Anchors

[Canonical JATS](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12250315&retmode=xml) · `pmc_pmc12250315` · SHA-256 `fd2231e90d8312e35b95ac35f2c1f62d9c7c61a7601208e06a02858d26143528`

The paper evaluates seizure warnings from neonatal EEG. In the released alarm calculation, a prediction labelled three minutes before a seizure can use scores recorded after onset. Moving the average into the past has little effect on one replayed area under the ROC curve. The claimed warning time still requires an evaluation in which every score is available at the stated decision time.

The article was received on 17 January 2025, accepted on 11 May and published on 11 July. The [19 April repository](https://github.com/dbernardo05/neoSeer/tree/2fbe8f84e76494a76ed4ed044c7766de173f8265) contains Figure 4 code and score files. The audit also examines [Helsinki annotations](https://zenodo.org/records/4940267), [Cork metadata](https://zenodo.org/records/7477575), [S2 Table](https://pmc-oa-opendata.s3.amazonaws.com/PMC12250315.1/pdig.0000890.s007.docx) and [S3 Table](https://pmc-oa-opendata.s3.amazonaws.com/PMC12250315.1/pdig.0000890.s008.docx).

## Audited Claims & Verbatim Quotes

The abstract reports “SPH 3 min and SOP 7 min, with AUROC 0.8.” The Methods require “sufficient lead time preceding a seizure”. SPH denotes minimum lead time. SOP denotes the subsequent interval during which a seizure is expected. S1 Fig defines success relative to an alarm trigger. That distinction matters when an active alarm lasts longer than a single threshold crossing.

## Deterministic Forensic Verification

The `lookahead` check connects three facts. S3 Table gives 20 seconds per epoch. `Figures_4.ipynb` sets three windows per minute. The helper at `notebooks/notebook_utils.py` line 293 requests a moving average of 20 times this rate. Lines 49–53 pad by 30 scores on the left and 29 on the right, then convolve 60 scores. At interior index t the result uses t−30 through t+29. The code thresholds the smoothed series at the original index without delaying decisions for the 580 seconds of possible future input.

For an onset at index s, the nominal window in code is [s−30, s−9). Its final index is s−10 and its smoothing window reaches s+19, or 380 seconds after the onset index where enough data exist. The `alarm-extension` check shows another change. A threshold crossing persists for 21 additional bins before the software searches that window. An isolated crossing as early as s−51 can therefore receive credit, extending the nominal ten-minute upper limit to seventeen minutes.

The `time-vs-events` check follows positive detections and false alarms into the precision ratio. Successful detections increment an event count by one. False-positive time counts 20-second bins. The time-normalization switch is off. The `fixed-merge` check finds that a fixed three-minute gap, including equality, is used for the whole grid although the stated merging condition varies with SPH.

The `dataset-size` check confirms 53 plus 79 equals 132. Helsinki annotations cover 79 records and 111.8958 hours. Cork grades contain 169 rows for 53 infants. The `huh-share` comparison finds 52% in Methods and 49% in Results. The latter agrees with 39/79. S2 lists 74 in its heading but its indications sum to 79. With no further filtering, two-expert agreement at any second identifies 46 Helsinki records with seizures and 492 contiguous runs. Unanimity yields 39 and 343 respectively. Neither reconstruction establishes the event definition that yielded 516 seizures.

## Counterfactual Mechanism & Sensitivity Analysis

![Decision timing on the released 20-second grid](diagrams/mechanism.svg)

The independent replay parses `preds_df.pd` as CSV. The notebook’s LSTMPlus selection gives 48,081 rows and 132 subjects, each in a single fold. S3 lists 49,797 epochs. The score file marks all 3,451 ictal rows positive in `y_test`. Alarm replay uses `sz_mask` for onset and `y_preds_run0` as the score. It does not equate those positive labels with a clean preictal classification sample.

Using 101 thresholds at steps of 0.01 and the released event logic gives 97 eligible onset pairs. At threshold 0.68 the replay counts 77 hits and 0.685 false alarm runs per seizure-free hour. Centered smoothing yields AUROC 0.8131 and the mixed-unit precision calculation yields AUPRC 0.0815. Using only the last 60 scores including the current one gives AUROC 0.8103. The resulting discrimination survives this sensitivity check. The difference is descriptive. A second implementation checked the 0.68 threshold directly by looping over each time index. It found 167 contiguous false-alarm runs in 43,901 seizure-free bins under the helper’s exposure convention.

With properly aligned event bounds, shifting centered scores forward by the full 29 bins needed for availability removes 17 of 77 previously credited detections at the same 0.68 threshold. This counts lost hits only. Other events can gain hits and the threshold can be retuned.

When a record starts in seizure, blindly pairing rising and falling edges can reverse event bounds. The replay encounters 28 such pairs. Aligning each onset with the next offset and then requiring at least one unextended score at or above threshold in the nominal interval, with trailing smoothing, yields AUROC 0.8051 under the remaining released scoring conventions. This is a sensitivity calculation, not a prospective validation.

## Falsification Checks & Alternative Explanations

The `stored-grid` comparison uses saved notebook output rather than rerun values. It gives 0.799990 at the stated setting and a maximum of 0.802795 at SPH six, SOP seven. Both round to 0.80. The `auprc-horizon` comparison finds that the Results select one minute and the Figure 4 caption selects three minutes for AUPRC 0.23 at SOP seven. The published heatmap favors three visually. Rounded ties or an earlier plotting run could account for this. The independent replay cannot recreate the published precision area from the pinned helper and score file.

## Limitations & Scope of Verdict

The code checks establish timing and unit differences in a public implementation. They do not establish which revision produced the original curves. Aggregate outputs are in `results/neo.json` and `neo_saved_auroc.csv`. The separate `alarms.py` and `recheck.py` replay neither trains a model nor verifies acquisition timestamps, feature availability or event adjudication. A complete prediction-to-epoch map, causal feature pipeline and frozen scoring script are needed to establish real-time warning performance.
