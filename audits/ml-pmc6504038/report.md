# Audit Report: SleepEEGNet: Automated sleep stage scoring with sequence to sequence deep learning approach.

- Work ID: `ml-pmc6504038`
- Track: `ml-compbio`
- DOI: `10.1371/journal.pone.0216456`
- PMCID: `PMC6504038`
- Journal: PloS one

## Target Work & Canonical Source Anchors

[Canonical JATS](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6504038&retmode=xml) · `pmc_pmc6504038` · SHA-256 `c71a2bb1a9de1f56e013da821f9a0fd7ee533a27d5181ab82ce16496421326ac`

SleepEEGNet assigns sleep stages from a single EEG channel. The headline accuracy is reproducible from the released predictions. The public evaluation does not establish how accurately the model scores someone absent from training. In both channels the two nights of six people occur in different test folds.

The manuscript was received on 12 March 2019, accepted on 23 April and published on 7 May. The [pinned repository](https://github.com/SajadMo/SleepEEGNet/tree/288ee50700ef34780c6e056a884cf22308aa6de2) provides predictions for Sleep-EDF 2013. The [March 2019 version](https://github.com/SajadMo/SleepEEGNet/tree/530f3bc36d82ffbf4cd878a97e860fd7dc41c8e2) has the same loader and all 40 prediction files match byte for byte. [PhysioNet](https://physionet.org/content/sleep-edfx/1.0.0/) documents the SC4ssN subject and night identifiers.

## Audited Claims & Verbatim Quotes

The paper describes “the fold is taken as test set and the remaining folds as a training set” and calls the evaluation an “inter-patient paradigm”. The abstract reports 84.26% accuracy, 79.66% macro F1 and kappa 0.79. Table 4 identifies the corresponding channel as Fpz-Cz. Those numbers and the claim of subject separation require different tests.

## Deterministic Forensic Verification

The `epochs-1` and `epochs-2` checks sum the five stage counts to 42,308 and 222,479. For the earlier data, the independent replay read all 39 hypnograms listed by `data_2013/download_physionet.sh`. It divided scored durations into 30-second epochs, combined stages 3 and 4, omitted movement and unknown labels and retained up to 60 wake epochs on either side of sleep. The resulting counts of 8,285, 2,804, 17,799, 5,703 and 7,717 exactly reproduce Table 1.

The ten `matrix` checks use each diagonal cell as a true positive and the remaining row and column as false negatives and false positives respectively. The five-class matrices reconstructed from `y_true` and `y_pred` match all 50 cells of Tables 2 and 3. In 40,600 Fpz-Cz predictions, 34,211 are correct. Accuracy is 84.26355%, mean class F1 is 79.66003% and kappa is 0.78703. The Pz-Oz accuracy is 82.82759%. One Pz-Oz prediction falls outside the five stages, leaving 40,599 entries in the printed matrix. Averaging those five class F1 scores gives 77.01741%.

The `night-split` check traces `dataloader.py` lines 102–151 into the training call. The active code partitions filenames by permutation and array splitting. It loads every other file into the training array. The commented subject-selection loop has no effect. Lines 182–206 shuffle ten-epoch sequences, and the trainer keeps only complete batches of twenty sequences.

To identify held-out nights despite shuffling, the replay tested 39 singletons and 1,482 ordered pairs against each output. It required the observed length to equal 200 times the integer part of available epochs divided by 200. Every observed ten-epoch block had to occur in the candidate with at least its observed multiplicity. Each file matched exactly one candidate. Every night appeared once per channel. All twenty assignments agreed across channels. Seven folds containing 14,800 evaluated epochs include at least one person whose other night is in another fold. This count describes whole folds, not the number of overlapping epochs.

## Counterfactual Mechanism & Sensitivity Analysis

![Reconstructed group separation](diagrams/mechanism.svg)

Keeping each person in one fold would remove this overlap from the loader. The `test-selection` check also finds that the training code at lines 684–705 compares test F1 every five epochs and saves improving checkpoints. A separate inner validation set would decouple that decision from outer-fold evaluation. Neither change can be quantified by simply subtracting affected predictions. Both require training again.

## Falsification Checks & Alternative Explanations

A saved permutation could group nights by person. This was tested against the actual labels. Thirteen of nineteen paired participants stayed together, six did not. An independent training cache could override the newly loaded training array at lines 544–545. No historical cache or training lists accompanied the outputs. The saved filenames also differ from the current writer. The evidence directly establishes test membership and how the released loader assigns the complement. It cannot establish the precise files consumed by each historical fit.

The `accuracy-formula` check compares Equation 10 with `summary.py` line 52. The published equation image also repeats the false-positive term and omits true positives from the denominator. The standard formula recovers the score. Table 4 additionally gives 70.00% macro F1 for 2018 Pz-Oz, whereas its five values average 75.84%. Two-decimal rounding permits at most 0.01 percentage points of difference. A transcription error in a class score or an alternative aggregation would require the missing outputs to resolve.

## Limitations & Scope of Verdict

The formal finding concerns published procedure and code. The independent label replay is in `recheck.py`, function `sleep`, with aggregate output `results/sleep.json`. It does not authenticate original physiological recordings or retrain the network. Neither the direction nor the size of any change in participant-independent accuracy is identified. A full fold manifest, actual cached arrays and checkpoint selection records would resolve the remaining ambiguity.
