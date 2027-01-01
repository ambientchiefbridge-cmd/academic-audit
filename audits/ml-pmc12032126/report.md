# Which model wins the social media comparison?

## Target Work & Canonical Source Anchors

Ding and colleagues compared six classifiers on binary and seven-class tasks in *Scientific Reports* (25 April 2025, DOI 10.1038/s41598-025-99167-6, PMC12032126). The main inferential result under review is the asserted advantage and stability of GRU over ALBERT. The broader discussion of computational trade-offs can stand independently.

The proof binds the PMC article to both linked notebooks at Git commit 3b0488d443b2262a6c80e3e45302bc5238e67922. Line numbers refer to the raw notebook JSON. A separate pinned statsmodels source establishes the asymptotic reference distribution. It does not establish the authors’ exact package version. The independent analysis uses the public Kaggle dataset by Suchintika Sarkar, *Sentiment Analysis for Mental Health*. The accompanying social.py and inputs.json identify every source by URL and digest. No statement text or individual predictions are included.

## Audited Claims & Verbatim Quotes

Paragraph 73 describes “model performance scores (e.g., F1 scores) across different cross-validation runs”. Paragraph 75 says “GRU significantly outperformed ALBERT in pairwise comparisons”. The binary ALBERT versus GRU row of Table 5 gives a statistic of 42.05 and names ALBERT as winner. Table 6 gives 918038.0 and names GRU. The latter is a seven-class comparison.

Tables 2 and 3 favor ALBERT descriptively, with F1 of 0.9650 versus 0.9520 on the binary task and 0.7917 versus 0.7765 on the seven-class task. A comparison of means alone cannot resolve a claim about stability.

## Deterministic Forensic Verification

**What the test compares.** The multiclass notebook builds class predictions with predict at lines 11635–11638 and argmax at 9748–9750 and 11545–11546. Lines 12221–12231 pass the arrays to the comparison function. Lines 11669–11697 use the true labels for a length check. The one-dimensional branch sends the predicted class numbers directly to the signed-rank test. The alternative two-dimensional branch takes maximum confidence. Neither computes correctness or foldwise F1. Both definitions were inspected.

The two-sided statistic is the smaller of the positive and negative rank sums. Exchanging inputs leaves that number and its probability unchanged. For a significant comparison with a positive statistic the function names model two. All 14 significant rows in Table 6 have a positive statistic and select the second model. The fifteenth is inconclusive. Ten statistics match the saved output exactly. All five GRU statistics differ. This is paper-to-code drift with an observable order effect. The released cells cannot substantiate the claimed advantage across runs.

**Binary probabilities.** The binary notebook uses asymptotic McNemar testing with continuity correction at line 6533. For all 15 rows the proof tests the raw column against the upper tail of a one-degree-of-freedom chi-square distribution. Allowing half a last printed unit in the statistic and p-value leaves two mismatches. The separate script also reapplies Holm across all 15 pairs, using the probability interval endpoints to bound adjusted values.

| Pair | Column | Printed | Feasible interval |
|---|---|---:|---:|
| SVM and random forest | Raw | 0.001 | 0.001808–0.001818 |
| Random forest and logistic regression | Raw | 0.672 | 0.606706–0.613576 |
| SVM and logistic regression | Holm | <0.001 | 0.001614–0.001622 |

These differences leave the 0.05 decisions unchanged. The first raw discrepancy could reflect truncation. The final adjusted interval agrees with the notebook result 0.001620245. In the logistic regression versus ALBERT row the notebook statistic is about 148.53 against 184.25 in print. No original discordance counts are inferred from a rounded statistic.

**Class metrics and averaging.** All seven Table 4 F1 values agree with the per-class precision and recall. Reconstructing integer counts from the seven test supports gives weighted F1 of 0.77655, near the Table 3 LightGBM estimate of 0.7767. Paragraphs 77–79 refer to several different class numbers, for example personality disorder is class 4 in Table 4. Table 4 contains no off-diagonal counts to establish specific confusion pairs.

Table 3 calls the AUC micro-averaged. The ALBERT cell at line 9607 explicitly uses macro averaging. Its saved estimate 0.9676 and both confidence limits match the table. Five of six printed AUCs agree with saved macro outputs. GRU shows 0.9588 in the notebook and 0.9569 in print. The tie described in paragraph 67 is absent from the displayed AUCs of 0.9676, 0.9566 and 0.9569 for ALBERT, LightGBM and GRU.

## Counterfactual Mechanism & Sensitivity Analysis

![Exchanging models changes the winner and relabelling the categories changes significance](diagrams/mechanism.svg)

The independent refit uses scikit-learn 1.3.2 and LightGBM 4.1.0. Removing incomplete rows leaves 52,681 of 53,043 records. All seven marginal counts agree. There are 51,073 distinct strings and 51,093 distinct text-label pairs. Splitting at seed 42 into 20% test and then 25% validation from the remainder gives 31,608 training, 10,536 validation and 10,537 test rows. Of the test rows, 420 exactly match training text and 416 also match the label. Including validation increases the text overlap to 528. Common short phrases can recur independently. No user identifiers were available for a person-level split.

The released second vectorizer has 10,000 unigrams, as checked by static inspection without loading serialized objects. The first has the 1,000-feature unigram and bigram configuration in paragraph 17. The notebook transforms the model inputs with the second at lines 615–624. Rebuilding its vocabulary from training statements gives the following descriptive comparison.

| Refit | Weighted F1 | F1 on 10,117 unseen training strings | Macro AUC | Micro AUC |
|---|---:|---:|---:|---:|
| Logistic regression | 0.7466 | 0.7369 | 0.9480 | 0.9626 |
| LightGBM | 0.7771 | 0.7680 | 0.9565 | 0.9693 |

With the first vectorizer logistic F1 is 0.7407. Filtering changes test composition, so these differences do not estimate a causal inflation. LightGBM alone is correct 890 times and logistic regression alone 594 times. An illustrative exact paired accuracy test gives p = 1.55 × 10⁻¹⁴ under independent rows. Repeated text weakens that assumption. This comparison does not test F1.

Applying the notebook rule to those predictions gives statistic 709049 and p = 0.0000356. Exchanging model order reverses the declared winner. Mapping labels 0 through 6 to 3, 0, 6, 1, 2, 5, 4 gives p = 0.264 while preserving every classification decision. Adjusting the first probability for 15 tests still leaves it below 0.001.

## Falsification Checks & Alternative Explanations

The linked repository’s sole branch contained the April 12 commit and no release tag. Another unpublished run could explain changed GRU outputs. Even if class numbers represented an ordered scale, their differences between models would not measure agreement with truth. Paired fold scores and a variability estimate could directly test the stated claim. Neither is supplied in the comparison cells. A generous reading that paragraph 75 refers only to the seven-class task leaves its explicit mention of the binary test unexplained.

## Limitations & Scope of Verdict

The confirmed finding concerns comparative inference, outcome direction and reporting. The two independent refits are diagnostic reconstructions, separate from the deterministic proof. They do not reproduce all training times, bootstrap samples or neural weights. The historical Kaggle extract was not pinned by the article. The overlap applies to the retrieved copy. Observed predictive performance on this benchmark remains plausible. Clinical validity, authorship of individual posts and provenance before dataset assembly are unresolved.
