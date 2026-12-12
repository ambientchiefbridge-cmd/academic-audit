# Audit Report: Specialized coding of sensory, motor and cognitive variables in VTA dopamine neurons.

- Work ID: `ml-pmc7147811`
- Track: `ml-compbio`
- DOI: `10.1038/s41586-019-1261-9`
- PMCID: `PMC7147811`
- Journal: Nature

## Target Work & Canonical Source Anchors

The target is a 2019 Nature paper that reports calcium imaging of dopamine neurons in the ventral tegmental area (VTA) of mice performing a virtual-reality task. The canonical source is the PMC JATS XML record, registered as `pmc_pmc7147811` (`jats_xml`, SHA-256 `9b27a9794411dc84402f9958b47a474323271d41ece0a57c139ba5b028288484`, from `audits/ml-pmc7147811/source_snapshot.json`).

Precheck (`python tools/desk.py precheck ml-pmc7147811`) reported tables=0, figures=15, nhst_scanned=0, supplements=1, github_repos=2, and retracted_refs=0. The paper has no parsed table and no printed test statistic. Its printed values that can be recomputed are counts and percentages in the Results text. This audit recomputes only those values. The two code repositories and the supplement were not retrieved or executed.

## Audited Claims & Verbatim Quotes

The Results give these printed values, quoted in short fragments from the JATS source:

- Total: "n=303 DA neurons from 20 mice".
- Location split: "292 neurons were estimated to be in the VTA and 11 in the SNc".
- Modulated count: "Responses of 284 out of 303 DA neurons were significantly modulated".
- Six variable counts, each with a printed percentage: spatial position 91 (30%), kinematics 137 (45%), reward-predicting cues 77 (25%), choice accuracy 69 (23%), reward history 95 (31%), and reward 232 (77%).

The Methods state the criterion used to count a neuron as significantly modulated: "the threshold for significance was a p-value of 0.01 after correction". The verbatim source locators for both checks are stored in `proof.json`.

## Deterministic Forensic Verification

Two `contingency` checks were run with the kernel. The parameters were taken from `python tools/desk.py schema contingency`.

- chk-1 (REPRODUCED_CLEAN): table `[[292, 11]]` with `reported_row_totals` `[303]`. The recomputed row sum is 292 + 11 = 303, which equals the printed total. No margin anomaly was reported.
- chk-2 (REPRODUCED_CLEAN): the same table with `reported_percentages` for the six printed counts, denominator 303, decimals 0. Each recomputed percentage rounds half-up to the printed integer. No percentage mismatch was reported.

Derived values: the exact percentages at denominator 303 are 30.03, 45.21, 25.41, 22.77, 31.35 and 76.57. The printed integers are 30, 45, 25, 23, 31 and 77. The denominator 303 is printed as the total in the same sentence, and the Methods state that the full dataset of 303 neurons was used in Fig. 2a; the rounding comparison is consistent with it. At denominator 284 (the modulated count) the same counts would give 32.04, 48.24, 27.11, 24.30, 33.45 and 81.69, which do not match the printed integers. The table entries 292 and 11 are printed, and 303 is printed. The 284 denominator was tested only for comparison.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Rounding bounds are derived. They use denominator 303 and half-up rounding to the nearest integer percent. The integer counts that would print the same percentage are: 30% for 90 to 92 neurons; 45% for 135 to 137; 25% for 75 to 77; 23% for 69 to 71; 31% for 93 to 95; and 77% for 232 to 234. Several printed counts sit at an end of their interval, for example 137 for 45%, 95 for 31% and 69 for 23%. Each printed percentage is consistent with a range of three neurons, so the printed integers constrain the counts only to that range.

For the location split, a VTA count of 291 or 293 would make the row sum 302 or 304, so chk-1 would report a margin mismatch. Neither value is printed. No value was read from a figure image. The bar heights in Fig. 2a were not measured.

## Falsification Checks & Alternative Explanations

Both checks carry the Methods significance threshold as the `methods_quote` falsification field. The first alternative explanation is that the percentages use the 284 modulated neurons as denominator. The recomputation above does not support this, because the printed integers do not match that denominator. The second alternative is that the 303 total includes neurons that were not modulated. This reading is consistent with the printed text and is not contradicted by any printed count.

A second observation was checked and is not a discrepancy. The Results give reward as n=232, while several Extended Data legends give n=233 and a Methods passage gives n1=129 plus n2=104, which totals 233. The Methods define the 233 separately: of the 303 neurons, "n=233 were considered to have a good fit by the encoding model" during the cue period. The 233 is therefore the reduced good-fit dataset, not the count of reward-modulated neurons, and the two numbers describe different subsets. The same Methods passage states that the full dataset of 303 neurons was used in Fig. 2a, which is the figure cited in the Results sentence. This supports the 303 denominator directly, in addition to the rounding comparison. No check in this audit depends on the 233 subset.

## Limitations & Scope of Verdict

The verdict covers only the two arithmetic checks listed above. It recomputes the printed total, the VTA and SNc split, and six printed count-to-percentage conversions. It does not re-run the encoding models, the nested-model F statistics, the shuffle-based significance tests, or the Bonferroni correction. It does not assess the scientific claims of the paper.

No figure image was read, the supplementary file was not opened, and the two GitHub repositories were not cloned or executed. The first two precheck attempts failed because the workstation had little free memory (an OpenBLAS allocation error and a MemoryError while importing scipy). The third attempt succeeded with `OPENBLAS_NUM_THREADS=1`. The precheck output was not affected by the failed attempts.
