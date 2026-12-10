# Audit Report: nutr-pmc5558259

## Target Work & Canonical Source Anchors

This audit examines Knowles et al. (2017), "Impact of a Genetic Risk Score for Coronary Artery Disease on Reducing Cardiovascular Risk: A Pilot Randomized Controlled Study," published in Frontiers in Cardiovascular Medicine (DOI `10.3389/fcvm.2017.00053`, PMCID `PMC5558259`, PMID `28856136`, OpenAlex `W2746902023`, catalog work ID `nutr-pmc5558259`). Priority scoring assigned weight 32.2 (impact 10.1, detection surface 14.5, association 7.7) with no prior confirmed findings linked to this author group, handling editor Mete Civelek, or Stanford University in `priority_profile.json`. Canonical JATS XML verification uses Europe PMC/NCBI E-utilities (`PMC5558259`, 84,677 bytes, SHA-256 `04b34568d4f1638abec155ee28952f46db63c648a4fe59eb0b5278b0b053105f`) alongside the ClinicalTrials.gov API v2 JSON record for `NCT01406808` (11,522 bytes, SHA-256 `e89f16f7647a246df30fa51bb74c45aafb26e1dbbba9b63083646c1ceb52cd33`). Where instrument item counts and original endpoint pre-specification required external protocol checks, we consulted the published 2012 trial design paper (`PMC3394683`, DOI `10.1161/CIRCGENETICS.112.962746`) and the archival Frontiers Figure 1 CONSORT diagram (`fcvm-04-00053-g001.jpg`).

## Audited Claims & Verbatim Quotes

Six canonical anchors in `PMC5558259_fullText.xml` were extracted and verified:

1. Attrition and completion paragraph (`/pmc-articleset/article/body/sec[3]/p[1]`):

```text
Of the remaining 94 participants, we randomized 49 to the GRS arm and 45 to the standard-of-care arm. We summarize the distribution of baseline characteristics in Table 1 . A total of 77 participants (82%) attended the 3-month follow-up visit and 65 participants (69%) attended the 6-month final follow-up visit. A total of 17 participants in the GRS arm and 11 in the standard-of-care arm did not return to clinic to complete the study ( p = 0.14).
```

2. Abstract completion split (`//front//abstract`):

```text
Sixty-five participants completed the protocol including 30 participants in the GRS arm.
```

3. Table 1 baseline demographics (`//table-wrap[@id='T1']`, `n = 49` GRS vs `n = 45` standard-of-care across age, sex, weight, race/ethnicity, 10-year Framingham risk, systolic and diastolic BP, diabetes, total cholesterol, LDL-C, HDL-C, triglycerides, anti-HTN use, and non-statin lipid therapy).

4. Primary outcome definition (`//body//sec[title='Outcomes']/p[1]`): `"The primary outcome was the change in LDL-C between visits 2 and 3 between the standard-of-care and the GRS arm."`

5. Table 2 secondary behavioral outcomes (`//table-wrap[@id='T2']`), including Physical activity (single-item Stanford L-Cat coded 1 to 6: GRS `n = 23`, 3-month `3.4 + 1.6`; standard-of-care `n = 29`, `3.9 + 1.3`, CI `0.5 (−1.1)`, `p = 0.20`) and Diet (scored 0 to 5: GRS `n = 21`, `3.4 + 0.6`, `3.3 + 0.7`, delta `0.3`; standard-of-care `n = 28`, `−0.03 + 0.8`).

6. Three-month antihypertensive medication comparison (`//body//sec[title='Results']/p[2]`): `23% in the GRS vs. 40% in the standard-of-care arm, p = 0.15`.

## Deterministic Forensic Verification

Running the base-branch forensic kernel in `tools/verify_audit.py` establishes an overall verdict of `FINDING_CONFIRMED` driven by one mathematical margin conservation and contingency failure (`CONTINGENCY_MARGIN_IMPOSSIBILITY`), alongside five `REPRODUCED_CLEAN` control checks:

- Check `chk-results-attrition-contingency` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): Results `p[1]` randomizes `49` participants to GRS and `45` to standard-of-care (`N = 94`) and reports `65` (`69%`) attended the 6-month final visit, which requires exactly `94 - 65 = 29` non-completers. The next sentence states that `17` participants in the GRS arm and `11` in the standard-of-care arm did not return (`17 + 11 = 28` non-completers, leaving `66` completers), violating arithmetic column-sum conservation (`[28, 66] != [29, 65]`). Furthermore, exact two-sided tests on `[[17, 32], [11, 34]]` produce uncorrected chi-square `p = 0.2777`, Yates `p = 0.3899`, and Fisher `p = 0.3673`, contradicting printed `p = 0.14`.
- Check `chk-table1-baseline-carlisle` (`baseline_carlisle` -> `REPRODUCED_CLEAN`): Across all 13 Table 1 baseline variables (`n1 = 49`, `n2 = 45`), correlation-adjusted Carlisle-Stouffer testing yields Stouffer `Z = -0.8437` (`p = 0.3988` independent), `Z_corr = -0.3189` (`p = 0.7498` at `rho = 0.5`), and Fisher combined `p = 0.3243`, showing no baseline uniformity anomaly despite nominal baseline systolic BP imbalance (`p = 0.0101`).
- Check `chk-nct01406808-registry-alignment` (`registry_diff` -> `REPRODUCED_CLEAN`): Although `NCT01406808` specifies `"change in LDL cholesterol"` at `"6 mo"` and actual enrollment `100`, the 2012 protocol (`PMC3394683`) pre-specified the 3-to-6-month delta because genetic results remained concealed until visit 2 (`3 months`), and `PMC5558259` transparently discloses the funnel from `100` consented to `94` randomized and `65` completers (`52%` complete-case no-imputation LDL-C retention, `49/94`).
- Check `chk-table2-pa-lcat-grimmer` (`grimmer` -> `REPRODUCED_CLEAN`): On the single-item 1-to-6 Physical activity L-Cat scale, `n = 23`, mean `3.4`, SD `1.6` is arithmetically feasible under exact GRIMMER variance-granularity rules (as are the remaining Physical activity cells in Tables 2 and 3).
- Check `chk-table2-diet-multiitem-grim` (`grim` -> `REPRODUCED_CLEAN`): An uncalibrated 1-item GRIM check would falsely reject standard-of-care Diet delta `-0.03` (`n = 28`), since `-1/28 = -0.0357` rounds to `-0.04`. Protocol `PMC3394683` documents an 11-item dietary instrument rescaled `0` to `5` (`denominator = 308`), rendering `-0.03` cleanly feasible.
- Check `chk-results-antihtn-3m-contingency` (`contingency` -> `REPRODUCED_CLEAN`): Antihypertensive proportions at 3 months (`23%` vs `40%`, `p = 0.15`) match `7/30` vs `14/35` under two-sided uncorrected chi-square (`p = 0.1520`).

![Attrition flow and contingency sensitivity analysis](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Inspecting `Figure 1` (`fcvm-04-00053-g001.jpg`) exposes why three incompatible participant decompositions appear across the paper. In `Figure 1`, `49` participants are allocated to GRS (`48` received intervention, `1` did not return follow-up), after which `16` are lost to follow-up and `1` discontinues due to anxiety, yielding `31` GRS analyzed (`18` total non-completers). Standard-of-care allocates `45` (`45` received intervention), followed by `10` lost to follow-up and `1` discontinuing after insurance loss, leaving `34` analyzed (`11` total non-completers). Results `p[1]` sums only the post-allocation Follow-Up boxes (`16 + 1 = 17` and `10 + 1 = 11`), dropping the single pre-allocation GRS non-returnee from the `N = 94` denominator (`28` instead of `29`). Simultaneously, Abstract `p[3]` and Table 2 blood pressure/weight rows report `30` GRS and `35` standard-of-care completers (`19` vs `10` dropouts), reversing one participant relative to both Figure 1 (`31` vs `34`) and Table 3 standard-of-care weight (`n = 34`). Across all tested exact matrices, `p = 0.14` never matches standard two-sided contingency tests: text `17/49` vs `11/45` gives `p = 0.2777` (Barnard `0.3255`, Boschloo `0.2908`); Figure 1 `18/49` vs `11/45` gives `p = 0.1975` (Fisher `0.2643`, Barnard `0.2308`); post-allocation `17/48` vs `11/45` gives `p = 0.2490` (Fisher `0.2680`); and Table 2 `19/49` vs `10/45` gives uncorrected chi-square `p = 0.0826` (Yates `0.1305`, Fisher `0.1174`, Barnard `0.0866`). Noticeable counterfactual behavior: halving the two-sided chi-square p-value of the arithmetically incomplete text split `17/49` vs `11/45` (`0.2777 / 2 = 0.1389`, matching a one-sided z-test) rounds to `0.14`, though Methods reports no one-sided testing and all four medication comparisons in Results `p[2]` align with two-sided uncorrected chi-square.

## Falsification Checks & Alternative Explanations

Mandatory falsification tests ruled out false positives on four candidate anomalies before finalizing the verdict: (1) Table 2 Diet `-0.03` was cleared after `PMC3394683` verified an 11-item questionnaire rather than a single integer score; (2) Table 1 baseline randomization (`Z_corr = -0.3189`, `p = 0.7498`) cleared randomization integrity; (3) `NCT01406808` timeframe and enrollment ratios were cleared against disclosed retention (`52%` lipid complete-case `49/94` vs `69%` visit attendance `65/94`) and pre-specified 3-to-6-month protocol endpoints; and (4) Verily employment for author MM and NIH/Stanford/AHA grants were explicitly disclosed, with no intra-XML or comparator COI contradictions. Conversely, we also document two non-kernel editorial anomalies in Table 2 that remain unverified against raw participant-level records: GRS Diet change prints bare `0.3` without an SD while visit means decrease from `3.4` to `3.3` and group median difference equals `-0.10`, and Physical activity 95% CI prints `0.5 (-1.1)` instead of a comma-separated interval such as `0.5 (-1, 1)`. Neither alternative explanation repairs the `17 + 11 = 28 != 29` attrition conservation error or reconciles Figure 1 (`31/34`), Abstract/Table 2 (`30/35`), and Results `p[1]` (`17/11`, `p = 0.14`).

## Limitations & Scope of Verdict

This audit relies solely on public JATS XML, archival publisher graphics, ClinicalTrials.gov metadata, and summary statistics; individual participant-level trial datasets are not publicly deposited. Consequently, this verification cannot determine whether Table 2 (`30/35`) or Figure 1 (`31/34`) reflects the true underlying 6-month arm counts, nor whether one-sided z-testing on `17/49` vs `11/45` explains `p = 0.14`. All findings describe observable numerical, diagrammatic, and textual discrepancies without attributing authorial intent.

## License & AI-Assistance Disclosure

This audit record (`report.md`, `proof.json`, `source_snapshot.json`) and local diagram (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Verification kernel and inspection scripts run under `Apache-2.0`. Automated source retrieval, statistical checks, and draft synthesis were assisted by `antigravity-hourly` with all arithmetic, verbatim XPath quotes, and falsification predicates independently verified against canonical sources.
