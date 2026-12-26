# Audit Report: Structured information extraction from scientific text with large language models.

- Work ID: `ml-pmc10869356`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-024-45563-x`
- PMCID: `PMC10869356`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc10869356` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10869356&retmode=xml` (SHA-256: `ebab3e6d5998a2476106ef8368cf7289c00779686c37dca0107d49d66f158227`)

The target study is a 2024 Nature Communications article that fine-tunes GPT-3 and Llama-2 to perform joint named entity recognition and relation extraction on three materials-science tasks: solid-state impurity doping, metal-organic frameworks (MOFs), and general materials information. Table 1 prints the training sample counts: 413 doping sentences, 507 MOF abstracts and 634 general-materials abstracts. Doping models are scored on a hold-out set of 77 relevant sentences. The general-materials manual scores in Table 3 come from one random 10 percent test set. The JATS full text in the cache is the only text source audited. Figures and supplementary files were not retrieved.

## Audited Claims & Verbatim Quotes

The audited numbers are the printed precision, recall and F1 values in Table 4 (host-dopant extraction, eight rows) and Table 3 (manual scores, six rows). Each F1 was recomputed from the precision and recall printed in the same row. The Methods define F1 as the harmonic mean of precision and recall for each relation, and the manual score as a basis for precision, recall and F1. Representative verbatim table quotes include "Llama-2 Doping-JSON 0.836 a 0.807 0.821" (Table 4) and "name 0.692 1.0 0.818" (Table 3), where the Table 3 column order is recall, precision, F1.

Text claims were compared with the tables. The Results state F1 = 0.821 for Llama-2 Doping-JSON, F1 = 0.809 for GPT-3 DopingExtra-English and F1 = 0.814 for Llama-2 Doping-English; all three match Table 4. The Results give exact-match and manual F1 pairs for four formula-linked relations (name 0.456 against 0.818, application 0.537 against 0.832, structure 0.482 against 0.829, description 0.354 against 0.704); each exact-match value matches Table 2 and each manual value matches Table 3. The Results also state that the Llama-2 Doping-JSON F1 is an improvement of 13 percent over GPT-3, which the printed values reproduce (0.821 over 0.726 or 0.725 is 13.1 to 13.2 percent). Three further text statements were compared with the tables and are not sealed; they are listed in the Deterministic Forensic Verification section.

## Deterministic Forensic Verification

Kernel: `stem_metrics_forensics`, mode `classification_metric_algebra`, with `decimals` 3 and `is_percent` false. In this mode the kernel tests F1 against 2PR/(P+R) using a tolerance of max(0.008, 0.6 x 10^-3) = 0.008. This tolerance is wide relative to the printed precision, so the checks detect gross mismatches only.

Rows run: 14 of 14 harmonic-mean F1 rows were run and sealed. Eight are host-dopant rows from Table 4 (GPT-3 Doping-JSON, GPT-3 Doping-English, GPT-3 DopingExtra-English, Llama-2 Doping-JSON, Llama-2 Doping-English, Llama-2 DopingExtra-English, MatBERT-Proximity, seq2rel) and six are manual-score rows from Table 3 (formula, name, acronym, applications, structure or phase, description). Table 2 repeats the host-dopant values of Table 4 and is not sealed a second time. Sealed checks: 14. Each sealed check recomputes F1 from the printed precision and recall, with the printed F1 inside the rounding range of the two inputs.

Derived values (computed, not printed): the largest gap between the printed F1 and the harmonic-mean point value is 0.0004, reached by Llama-2 Doping-English (0.00043), MatBERT-Proximity (0.00043) and Llama-2 DopingExtra-English (0.00035). The smallest is 0.0000 (formula row). Across all 14 rows the printed F1 lies inside the rounding range computed from the printed inputs. Range widths run from 0.00100 to 0.00106; GPT-3 Doping-JSON, for example, spans 0.72484 to 0.72584.

Rows near a threshold: GPT-3 Doping-JSON F1 prints 0.725 in Table 4 and 0.726 in Table 2. Both lie inside the rounding range of the printed precision 0.772 and recall 0.684 (0.72484 to 0.72584), so the difference is a rounding difference and is not sealed as a finding. The Llama-2 Doping-English F1 prints 0.814 and its point value is 0.81357, which sits 0.0004 below the printed value and inside its range (0.81307 to 0.81407). The acronym F1 prints 0.500 and its point value is 0.50009, inside the range 0.49956 to 0.50062.

Not sealed, with reasons. (1) Table 2, general and MOF rows (nine row pairs, 18 F1 values). The caption states that these values are averages over five cross-validation sets, and the paper does not say whether F1 was computed from averaged precision and recall or averaged across folds. Under the first reading the printed F1 should equal the harmonic mean of the printed inputs, and the gaps are large: the Llama-2 MOF name-formula row prints F1 0.276 against a harmonic mean of 0.457 (gap 0.181), and the GPT-3 MOF name-description row prints 0.404 against 0.484 (gap 0.080). Under the second reading the identity need not hold. Per-fold values are not printed, so the two readings cannot be separated and no check was sealed. (2) The Results sentence that Llama-2 scores are on average 20 to 30 percent lower than GPT-3 counterparts. Computed from Table 2, the mean per-row shortfall over the nine general and MOF pairs is 14.6 percent, the pooled shortfall is 15.5 percent, the general-row shortfall is 8.5 percent and the MOF-row shortfall is 22.7 percent. The sentence does not say which average it means, so no kernel mode applies. (3) The statement that acronyms appear in 52 abstracts, about 9 percent of the documents. Computed, 52 of 634 is 8.2 percent; 9.0 percent would need a denominator of 576, which is not printed. The sentence is approximate and does not name its denominator. (4) The Methods state approximately 650 general-materials entries, while Table 1 prints 634 abstracts. Both are approximate and the units differ.

Text-to-table checks that matched exactly: the exact-match and manual pairs for the four formula relations, the three F1 values in the Results, and the 413 doping training sentences (Table 1 and Methods). Their values are identical on both sides, so they add no independent check beyond the Table 2, 3 and 4 rows already listed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed row, the counterfactual is the printed F1 that the harmonic mean of the printed precision and recall would give. Under the kernel's tolerance of 0.008, a row would fail only if the printed F1 differed from that value by more than 0.008; no sealed row is within 0.001 of that threshold. Changing one printed input by one unit in its third decimal place moves the derived F1 by between 0.0003 and 0.0008 across these rows, computed from the partial derivatives of the harmonic mean at the printed values. This is why the rounding ranges stated above are narrow.

For the general and MOF rows the counterfactual is different. If F1 had been computed from the averaged precision and recall, the printed F1 values would have to equal the harmonic means given above, and the MOF Llama-2 name-formula value would have to be 0.457 rather than 0.276. If instead the printed F1 is an average of per-fold F1 values, no value in Table 2 would be expected to equal its harmonic mean of averaged inputs, and the gaps are consistent with that scheme. The two readings are not distinguished by the printed material.

Derived quantities used in this report: harmonic-mean F1 for each row, the rounding range from the printed inputs (each taken as plus or minus half a unit in the third decimal place), the gap between printed and point F1, the per-row and pooled relative shortfalls of Llama-2 against GPT-3 for the nine general and MOF pairs, and the acronym share 52 of 634. Printed values are the precision, recall and F1 entries of Tables 2, 3 and 4 and the counts in Table 1. No value was read from a figure image. Figure 3 annotation-time percentages and Figure 4 learning-curve values were not read.

## Falsification Checks & Alternative Explanations

Alternative 1: the printed F1 values are the harmonic mean of the printed precision and recall. This is the expected identity for the doping hold-out rows, which are single-set scores, and for the manual-score rows, which come from one 10 percent test set. All 14 sealed rows satisfy it within rounding. This is the reading the sealed checks test.

Alternative 2: rounding of the printed inputs explains the small gaps. The rounding ranges computed from the printed three-decimal inputs contain every sealed printed F1, so the largest gap of 0.0004 is inside rounding. No row depends on a rounding choice to pass.

Alternative 3: a different denominator. The doping rows are scored on the 77-sentence hold-out set, the manual rows on one 10 percent sample, and no alternate denominator is printed for either. A different F1 definition (for example, averaging per fold) would apply only to the general and MOF rows, which are not sealed.

Alternative 4: the difference between Table 2 and Table 4 (GPT-3 Doping-JSON F1 0.726 against 0.725) comes from two independent roundings of the same underlying value. Both printed values sit inside the same rounding range, so the discrepancy is inside tolerance.

Alternative 5: the 20 to 30 percent sentence and the 9 percent acronym sentence describe the same data under a different average or denominator. Both are reported as unsealed above, with the alternatives computed, and neither is a kernel-testable statement without a stated average or denominator.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the F1 identity on the 14 printed rows of Tables 3 and 4. It does not cover the Table 2 general and MOF rows, whose averaging scheme is not stated. It does not test confusion-matrix counts, because true-positive, false-positive and false-negative counts are not printed. The kernel tolerance of 0.008 means these checks detect gross arithmetic mismatches only; the rows agree within 0.0004 of the point value, so a closer test would need counts that the paper does not print.

Not audited: figure values (Figure 3 annotation-time reductions and Figure 4 learning curves), supplementary tables and notes (not retrieved), the code and data repositories named in the Data availability statement (not retrieved), and any re-execution of the models. The sealed verdict concerns only the printed numbers in the cached JATS full text. Statements about manual scoring methods, human-in-the-loop timing and model hallucination were not tested. No finding of a headline-affecting discrepancy is made.
