# Audit report: PMC12686399 (ml-pmc12686399)

Hua Y, Blackley SV, Shinn AK, Skinner JP, Moran LV, Zhou L. Identifying psychosis episodes in psychiatric admission notes via rule-based methods, machine learning, and pre-trained language models. Translational Psychiatry. 2025;15:508 (published 2025-11-29). DOI: 10.1038/s41398-025-03629-4. PMCID: PMC12686399. OpenAlex: https://openalex.org/W4416820421.

This audit confirms three verifiable discrepancies alongside closed clinical data that blocks end-to-end replication. First, the linked GitHub repository at https://github.com/ningkko/psychosis_identification contains zero scripts, notebooks, or keyword files across all eight blobs at pinned commit 82ae21515ec2df190e6e1d021ea57f86e4832226, contradicting the Code availability statement. Second, two secondary rows in Table 3 print AUROC point estimates strictly below their own 95 percent confidence intervals: All keyword selected MLPClassifier lists 0.9529 [0.9677, 0.9693], and All keyword selected XGBoost lists 0.9685 [0.9748, 0.9760]. Third, supporting materials contain internal numerical conflicts in Table 3 (rule-based Base+strict keywords pairs recall 1 with NPV 0.9643, and Base keyword selected BlueBERT reports F1 0.8841 against precision 0.8672 and recall 0.887) and between Supplement Appendix B (25 epochs, batch sizes 32 and 12) and Appendix C (5 epochs, batch size 12). The headline XGBoost result (F1 0.8881, AUROC 0.9725 [0.9717, 0.9733]) and discharge-code baseline (F1 0.7608) pass internal metric checks, so the status of the primary conclusion remains unclear pending release of code or external validation.

## Target work & canonical source anchors

All primary checks anchor to immutable public records in source_snapshot.json:
1. Canonical JATS XML for PMC12686399 (source pmc_pmc12686399, SHA-256 64bcfabff0f7906ccde62af89931c4df3f2dd4a03d973bc86b5c559f53fe392e).
2. OpenAlex record W4416820421 for DOI 10.1038/s41398-025-03629-4 (source oa_target_10_1038_s41398_025_03629_4, SHA-256 c7805e5aa4ad4d327a5678292ba6a5af8540998f9287af60cbb6bc2c078dd402).
3. Archival Open Access PDF PMC12686399.1.pdf (source pdf_pmc12686399, SHA-256 a40eeb9c13df6479da8c1623bc42973f442d657940c341e649a8b6cd9fb85533).
4. GitHub tree JSON for ningkko/psychosis_identification at HEAD commit 82ae21515ec2df190e6e1d021ea57f86e4832226 (source repo_tree_psychosis, SHA-256 f7e33bddd47f724b535c3aa783c9b72d96e9d9033adec0e254bda8e62cf1a8b4).
5. PMC S3 raster assets for Fig. 1, Fig. 2, Fig. 3, and Table 3 (41398_2025_3629_Tab1_HTML.jpg, SHA-256 002bbbd13cba5358c011967023271f92ac0b8328745b33e048fdea04a00fa7ea) plus supplement 41398_2025_3629_MOESM1_ESM.docx (SHA-256 752c7ec2bda99cb5b15960e5063fff4545bfa947926888473975e8f555e5fd67).
6. Three sampled reference snapshots in OpenAlex (CR1 Marshall et al. 2005, CR2 Howes et al. 2021, CR3 Hill et al. 2012).

Note that the starter metadata omitted fifth equal-contributing author Lauren V. Moran, so all six JATS authors are included in proof.json.

## Audited claims & verbatim quotes

In Code availability, the manuscript states: "The code used for this study and all keywords developed can be found at https://github.com/ningkko/psychosis_identification ."

In the Abstract, the manuscript states: "Analyzing 4629 initial psychiatric admission notes (1196 cases of psychosis versus 3433 controls) from 2005 to 2019, including patients aged 16–35 years, selected based on the 75th percentile for age at onset of schizophrenia, we discovered that the XGBoost classifier employing Term Frequency-Inverse Document Frequency (TF-IDF) features derived from notes pre-selected by expert-curated keywords, attained the highest performance with an F1 score of 0.8881 (AUROC [95% CI]: 0.9725 [0.9717, 0.9733]). BlueBERT demonstrated comparable efficacy with an F1 score of 0.8841 (AUROC [95% CI]: 0.97 [0.9580, 0.9820]) on the same set of notes."

In Table 3 (41398_2025_3629_Tab1_HTML.jpg), two rows under All keyword selected print AUROC point estimates below their own 95 percent intervals: MLPClassifier prints 0.9529 [0.9677, 0.9693], and XGBoost prints 0.9685 [0.9748, 0.9760]. On the Full set, Base+strict keywords prints F1 0.4129, precision 0.2601, recall 1, specificity 0.0137, accuracy 0.2677, and NPV 0.9643, whereas Base keywords prints identical values except NPV 1. On Base keyword selected, BlueBERT prints F1 0.8841, precision 0.8672, and recall 0.887.

![Forensic audit summary for PMC12686399](diagrams/mechanism.svg)

## Deterministic forensic verification

Running check chk_code_repo_missing_artifacts against pinned GitHub commit 82ae21515ec2df190e6e1d021ea57f86e4832226 returns zero matched files across Python, notebook, R, shell, YAML, JSON, text, and CSV patterns among eight repository blobs (README.md, three .DS_Store files, and four PNG images). Because Springer published Table 3 solely as a raster JPEG image (41398_2025_3629_Tab1_HTML.jpg) without machine-readable text cells in PMC XML or PDF, the visual Table 3 AUROC interval shifts and Base+strict NPV anomaly cannot receive XML text cell bindings and are recorded as explained observations in the examination inventory while verified algebraically inside repro.py.

In repro.py, summary re-execution confirms the Fig. 1 cohort flow (21,381 screened minus 16,752 exclusions leaves 4,629 eligible subjects, split into 3,433 controls and 1,196 cases), Table 1 cannabis use contingency totals, and headline XGBoost F1 (2 x 0.8932 x 0.8835 / (0.8932 + 0.8835) = 0.8883, difference -0.0002 from rounding). Exhaustive integer search over all subsets up to N_pos <= 1,196 and N_neg <= 3,433 in repro.py yields zero integer confusion matrices that simultaneously satisfy specificity 0.0137, recall 1 (to four decimals), and NPV 0.9643. For Base keyword selected BlueBERT, 2 x 0.8672 x 0.887 / (0.8672 + 0.887) gives 0.8770, differing by +0.0071 from the reported 0.8841 (which lies below the 0.008 tolerance threshold in stem_metrics_forensics and remains >0.11 above the 0.7608 ICD baseline).

Clean supporting checks pass for headline XGBoost classification algebra and AUROC CI containment, Base keyword BlueBERT AUROC CI containment (0.97 [0.9580, 0.9820]), Table 1 cannabis counts, six-author preprint continuity across medRxiv and Research Square, 11-page PDF font chronology and vector masking screens, pairwise S3 figure comparisons, 534-day editorial turnaround, LLM prompt-residue screening, NIH RePORTER verification of 5R01MH122427-03 (PI Lauren Moran, McLean Hospital), and all 22 extracted references via OpenAlex (zero retracted references, with CR1, CR2, and CR3 anchored in proof.json).

## Counterfactual mechanism & sensitivity analysis

The Table 3 AUROC interval mismatches follow an exact downward shift in the printed confidence-interval column. The interval [0.9677, 0.9693] printed beside All keyword selected MLPClassifier (0.9529) has midpoint 0.9685, matching the AUROC point estimate on the next row (All keyword selected XGBoost, 0.9685). The interval [0.9748, 0.9760] printed beside All keyword selected XGBoost (0.9685) has midpoint 0.9754, matching the point estimate and interval two rows further down (Base keyword selected LogisticRegression, 0.9754 [0.9748, 0.9760]). Copy-paste alignment of bootstrap confidence intervals across rows in manual table typesetting explains both violations without touching the headline Base keyword XGBoost metrics.

The Base+strict keywords discrepancy (NPV 0.9643 vs 1) would require at least one false negative with FN/(TN + FN) = 0.0357. At 100 percent cohort size (TN = 47 at specificity 0.0137), FN = 1 yields NPV = 0.9792 and FN = 2 yields NPV = 0.9592 while reducing recall below 0.9992. On any 10 to 30 percent test split (TN <= 14), even FN = 1 drops NPV below 0.9333.

## Falsification checks & alternative explanations

Could code reside on another Git branch or subdirectory? The linked tree at HEAD 82ae21515ec2df190e6e1d021ea57f86e4832226 holds only README.md, .DS_Store files, and PNGs from Step 1 (medRxiv 2024-03-19, which itself lists 4,617 notes for 1,196 cases plus 3,433 controls) and an unpublished Step 2 active-learning abstract. Could bootstrap confidence intervals legitimately exclude the point estimate under skewed sampling? Because ROC AUC bootstrap intervals are estimated around the test AUC distribution, a 1,000-sample interval excluding the test AUROC point estimate by 0.0148 with width 0.0016 points directly to mismatched row pasting instead of skewness. Notice also two minor presentation discrepancies that do not alter primary claims: Supplement Appendix B states 25 training epochs with batch sizes 32 (ClinicalBERT) and 12 (BlueBERT) whereas the Appendix C table lists 5 epochs and batch size 12, and Methods cites 54 U.S. Code of Federal Regulations 46.116 instead of 45 CFR 46.116.

## Limitations & scope of verdict

Under Mass General Brigham IRB privacy rules, individual-level clinical records cannot be released. Coupled with the unpopulated GitHub repository, independent reviewers cannot audit train-test split isolation, TF-IDF fitting scope, keyword definitions beyond Table 2, or per-fold averaging in BlueBERT. Primary headline XGBoost and ICD F1 metrics remain internally coherent, so the headline verdict impact is recorded as unclear instead of overturned. In this runtime, the consigliere MCP server was inactive, so governance checks operated under repository rules and workspace gates without live sovereign-kernel calls.
