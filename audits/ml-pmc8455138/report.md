# Do held-out videos guarantee held-out animals?

## Target Work & Canonical Source Anchors

Bohnslav and colleagues report a supervised system for classifying animal behavior in videos. This audit concerns the 2021 [eLife paper](https://doi.org/10.7554/eLife.63377), PMC8455138. The Results describe the relationship between subjects and videos. The acquisition protocol for Mouse-Ventral1 and the training section document how the data were collected and divided. The [archived project revision](https://github.com/jbohnslav/deepethogram/tree/ffd7e6bd91f52c7d1dbb166d1fe8793a26c4cb01) points to a public collection of videos and annotation files.

## Audited Claims & Verbatim Quotes

The article states that “Each video in a dataset was recorded using a different individual mouse or fly”. It infers transfer to new individuals from performance on other recordings. The Mouse-Ventral1 protocol says “Each mouse was recorded in two of these sessions”. The two sessions were 72 hours apart. Fourteen mice produced twenty-eight videos. The training section describes a 60%, 20%, 20% random division of videos, subject to class coverage.

## Deterministic Forensic Verification

The first check compares two statements about repeated recordings. A different animal for every video rules out repetition within a dataset. Two sessions for each mouse require repetition in Mouse-Ventral1. These are categorical readings of the quoted passages. The checker tests their compatibility. Neither the file names nor visual similarity are used to infer animal identities.

The accompanying screen collected SHA-256 digests for 107 MP4 files and 223 annotation CSVs from six datasets. All 107 video byte strings have distinct digests. For each clip it compared the container frame count with the row count of the first annotation file. All 107 pairs agree. Together they contain 6,117,603 frames. The sandboxed script repeats the totals from the included digest and count ledger. For Mouse-Ventral1 there are 28 clips with 419,846 rows. For Fly there are 19 clips with 3,419,943 rows. Four exact comparisons against the Methods pass. These are file-level checks of the deposited collection.

![Subject grouping required to interpret a holdout](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

To test transfer across animals, keep both sessions from each of the fourteen mice together during splitting. For illustration, take a uniformly random division into 17 training, five validation and six test videos without a coverage filter. Each test video's partner would have probability 17/27 of being in training. The expected number of test videos with a training partner would be 6 times 17/27, about 3.78. This calculation illustrates a design risk. It cannot identify the assignments used by the investigators. Grouping both sessions by mouse reduces this number to zero.

Figure 3A offers a separate test of the abstract's accuracy summary. Linear calibration of the four axis ticks on PDF page 12 gives approximate unweighted averages of 94.06%, 94.30% and 94.40% for the fast, medium and slow variants across nine datasets. Of 27 model bars, 24 exceed 90%. The three Sturman-FST bars are approximately 85.02%, 86.24% and 86.23%. The average supports a typical accuracy above 90%. The value does not apply to every dataset.

## Falsification Checks & Alternative Explanations

Each clip can have a single subject while its paired recording shows the same subject. Distinct file hashes cannot resolve that distinction. An undocumented grouping step could protect particular splits. The text only specifies a class coverage constraint. A list matching animal identities to both sessions and to each partition would settle this question.

Four second-annotator files in Mouse-Ventral1 differ from their respective video counts by one row, two in each direction. Their differences cancel in aggregate. Among first annotations, 16,716 rows in Mouse-Ventral1 and 645 in Mouse-Openfield have zeros for every behavior including background. They may represent unlabeled intervals. The screen separates nonbinary sentinels and skips agreement calculations when column names differ. These observations require the original annotation and exclusion rules for interpretation.

## Limitations & Scope of Verdict

The confirmed inconsistency limits the generalization claim for Mouse-Ventral1. The available material does not establish actual historical overlap or a score change after grouped retraining. The ledger tests container metadata and label counts. It does not authenticate the acquisition process. The three Sturman datasets enter the plot analysis only. No networks were retrained, and the bar geometry alone cannot establish statistical equivalence with human annotators.
