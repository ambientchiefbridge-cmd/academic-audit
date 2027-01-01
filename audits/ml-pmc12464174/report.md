# Audit Report: Epileptic seizure detection from electroencephalogram signals based on 1D CNN-LSTM deep learning model using discrete wavelet transform.

- Work ID: `ml-pmc12464174`
- Track: `ml-compbio`
- DOI: `10.1038/s41598-025-18479-9`
- PMCID: `PMC12464174`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

[Canonical JATS](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12464174&retmode=xml) · `pmc_pmc12464174` · SHA-256 `ab1f21969c9699eef1db86ef3fa319a28e975d81a86b542b111f6f5eeef10bc9`

The proposed CNN-LSTM has the highest mean accuracy in each set of ten published folds. None of those three means equals its printed summary. On CHB-MIT the described method also differs from the available training path. The paper was received on 25 March 2025, accepted on 2 September and published on 25 September. The audit links the article to the [published supplementary tables](https://pmc-oa-opendata.s3.amazonaws.com/PMC12464174.1/41598_2025_18479_MOESM1_ESM.docx) and the [15 August repository](https://github.com/Homakashefi/1D-CNN-LSTM-for-Seizure-Detection-EEG-Signals-/tree/ef27cde2374ec45c9e44c79856bbb3b440b0d337).

## Audited Claims & Verbatim Quotes

The Results describe “stratified k-fold cross-validation” and “a class-weighted loss function” on CHB-MIT. The Methods specify “15% is further split for validation”. The abstract and proposed rows in Tables 4–6 agree about all three accuracy summaries. The `abstract-acc` checks verify that documentary agreement. The averaging test below goes back to the underlying published fold values.

## Deterministic Forensic Verification

The `binary-protocol` check inspects `Model_Training.py` lines 85–195. The binary path uses ordinary shuffled KFold with ten splits and random state 2. The splitter sees data without labels. The fit uses binary cross-entropy without class or sample weights. The `validation-size` check finds 0.20 in this branch. That yields 72% for fitting, 18% validation and 10% testing, against the stated 76.5%, 13.5% and 10%.

The `binary-entry` check pairs the two arguments supplied in `Main.py` line 36 with the three required parameters on line 85 of the callee. Even after supplying the dataset argument, lines 144–145 of the CHB-MIT path read local training arrays before assignment. The multiclass path does specify 0.15 validation, but the article identifies CHB-MIT as binary.

The six `ppv` checks compare Precision and PPV in Table 5. In both released binary branches these estimate true positives divided by predicted positives using the same arrays. The paired entries are 86.83 versus 83.55, 76.64 versus 73.79, 62.19 versus 57.54, 91.50 versus 87.00, 91.14 versus 94.76 and 95.43 versus 95.30 percent. Every difference exceeds the 0.01-point allowance for two rounded values. Supplement S2 also separates the two fields in all 60 folds.

An independent script reads the five Word tables from the DOCX XML. It uses the actual header order, which reverses the metric order of the main tables. Tables S1–S3 contain six methods with ten rows each. Across eight metrics, 109 of 144 printed means and 102 of 144 standard deviations are outside conservative rounding bounds.

| Dataset | Printed accuracy | Ten-fold mean | Printed SD | Sample SD | Population SD |
|---|---:|---:|---:|---:|---:|
| Bonn | 97.24 | 97.281 | 0.38 | 0.396 | 0.376 |
| CHB-MIT | 96.94 | 97.038 | 1.22 | 0.962 | 0.913 |
| TUSZ | 94.32 | 94.212 | 0.86 | 1.087 | 1.031 |

## Counterfactual Mechanism & Sensitivity Analysis

![Fold means compared with published summaries](diagrams/mechanism.svg)

Each entry receives half a unit in its last printed digit. For means, add the average input allowance to the reported mean allowance. For a standard deviation, centering cannot increase Euclidean distance. Divide the norm of the ten allowances by the square root of nine or ten, then add the reported SD allowance. Count a conflict only if both conventions fail. The Bonn accuracy SD passes the population convention.

With identical fold numbers paired within each dataset, all 150 accuracy differences favor the proposed approach. The smallest mean gain is 1.85 percentage points. All fifteen two-sided paired t-test probabilities are at most 0.0000231. Four explicit probabilities in the text, 0.003, 0.001, 0.005 and 0.002, do not match those reconstructions. The GNB inequality below 0.001 holds. All two-sided signed-rank probabilities are 0.001953125. Fold dependence and unknown split alignment limit inference even when the descriptive order is clear.

## Falsification Checks & Alternative Explanations

Unequal weighting, pooled predictions or a second experiment could yield different means. The released binary reporting code takes arithmetic means at lines 231–242. Under a single binary confusion matrix, accuracy lies between sensitivity and specificity. Twenty-one CHB-MIT rows fall outside even allowing rounding, including all decision-tree and MLP rows and one GNB row. In S5 the mean F1 for each of eight TUSZ classes exceeds the arithmetic mean of its precision and sensitivity by 2.79 to 4.00 points. Harmonic means cannot exceed that bound under common weights. Different class definitions or weights would require explicit documentation.

## Limitations & Scope of Verdict

The formal findings concern the supplied code and matched metrics. The separate fold calculations are reproducible in `recheck.py`, function `cnn`, with `cnn_moments.csv`, `cnn_binary.csv` and `cnn_paired.csv`. These checks cannot reconstruct individual predictions or identify which run generated a table. No restricted TUSZ recordings were accessed. Corrected executable scripts, fold memberships and prediction files are needed to verify the reported procedure and exact performance.
