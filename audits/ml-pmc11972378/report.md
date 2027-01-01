# Prompting and fine-tuning in a twelve-task biomedical benchmark

## Target Work & Canonical Source Anchors

Chen and colleagues compared traditional baselines with language models for extraction, classification, question answering, summarization and simplification. The primary record is the 2025 Nature Communications article [PMC11972378](https://doi.org/10.1038/s41467-025-56989-2). The source snapshot pins the JATS text. Each Table 2 score used for a column mean is bound to a row, column and printed token. Supplementary Table S3 and the [author release](https://github.com/BIDS-Xu-Lab/Biomedical-NLP-Benchmarks/tree/510cad108e9d8d159ea329f65ff6a9acd0a3619e) provide sensitivity checks.

## Audited Claims & Verbatim Quotes

The introduction compares the baseline to the “best zero- and few-shot LLM performance across 12 benchmarks (0.65 vs. 0.51)”. The Results distinguish three prompting conditions from fine-tuning. A separate statement gives “10 out of the 12 datasets” for the comparison between the two fine-tuned models. The baseline versus prompting comparison also reports ten wins. Keeping the two model pairs separate changes which of these counts can be reproduced.

## Deterministic Forensic Verification

Read the primary metric row for each task, leaving auxiliary metrics out of the average. For each of twelve columns, assign one unit of weight per task. The first comparison in the proof matches the two textual summaries. Twelve more checks reconcile the 144 scores with the twelve macro-averages. The mean of the printed baseline scores is 0.6535917. The largest mean among nine prompting columns is 0.486225 for five-shot GPT-4. All twelve published averages are compatible with the precision of the underlying cells. The best fixed prompted value rounds to 0.49 at two places. The difference between 0.51 and the Results value of 0.4862 exceeds the combined rounding allowance of 0.00505.

The last check compares the reported win fraction with the mean of twelve binary outcomes. Each outcome is one exactly when the penultimate Table 2 score exceeds the final score. The proof records all twelve operand pairs. Cochrane PLS is the only loss, at 0.2355 against 0.2370. The smallest win, PLOS, is 0.2583 against 0.2577. Rounding both values cannot remove a gap of 0.0006. This yields eleven wins. By contrast, the traditional baseline beats every static prompting condition on exactly ten tasks, with MedQA and PubMedQA the exceptions.

![Separation of prompted and fine-tuned scores](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The fine-tuned LLaMA 2 score of 0.5131 would round to 0.51. This gives one numerical explanation for the introduction. The final ranking survives the correction. At four decimals the baseline advantage over the best fixed prompt is 0.1674. Giving each task its own best static prompting choice after seeing the results yields only 0.49095. Allowing dynamic nearest-neighbor choices from Table S3 raises this deliberately optimistic bound to 0.502908. Even that value falls below 0.505.

## Falsification Checks & Alternative Explanations

The companion calculation reads the tagged archive at commit 510cad108e9d8d159ea329f65ff6a9acd0a3619e. It recounts ten available test files. For six structured datasets, the recorded identifiers or normalized question strings show no exact test overlap with training or development. The two question answering rows also admit integer correct counts at their respective test sizes. These checks cannot detect paraphrase overlap.

The twelve pairwise CSV files match the deposited supplement byte for byte. Each contains all 55 unordered pairs of eleven methods. Of 660 comparisons, 594 have nominal p below 0.05 and 531 meet an illustrative threshold of 0.05 divided by 660. These counts are descriptive. Resampling the same observations repeatedly can yield dependent scores. Reproducing the pair list does not establish the calibration of the reported significance tests.

## Limitations & Scope of Verdict

The two confirmed discrepancies concern the score assigned to prompting and the directional count for two tuned models. A win here means a higher point estimate. It carries no implied significance. The starting value of 0.2837 mentioned in the fine-tuning discussion does not identify a unique prompting condition, so its derivation remains unresolved. No original inference service or fine-tuning run was repeated. Prediction files and resampling indices would be needed to recalculate the uncertainty. The main qualitative ranking remains supported by the displayed task scores.
