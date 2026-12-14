# Audit Report: Efficacy and safety of talimogene laherparepvec versus granulocyte-macrophage colony-stimulating factor in patients with stage IIIB/C and IVM1a melanoma: subanalysis of the Phase III OPTiM trial.

- Work ID: `clin-pmc5119624`
- Track: `clinical-trials`
- DOI: `10.2147/ott.s115245`
- PMCID: `PMC5119624`
- Journal: OncoTargets and therapy

## Target Work & Canonical Source Anchors

- `pmc_pmc5119624` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5119624&retmode=xml` (SHA-256: `3ac36230250c505f482fce0271b31f6ef49605faee20e903c1503c0736ebf366`)
- `ctgov_nct00769704` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00769704` (SHA-256: `23013e09a3680d9a4a4fa881d6703f5101664dd76e62d74f5f818aa7000e6aa9`)
- `ctgov_nct01740297` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01740297` (SHA-256: `e0341f1399c9955bfc1c5fb4413f0da238475566b0d2f70a55f4ed91960f2fff`)
- `ctgov_nct02263508` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02263508` (SHA-256: `d4271791d8ed7d749468070fe38f659f8030fd2aa9b99a40e62f7e24b7e37940`)
- `ctgov_nct02366195` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02366195` (SHA-256: `6fe57655ab08aec16748501104544681a8fca4ab8ffb3e18f24d27d70a29606d`)

This audit covers a 2016 subanalysis of the phase III OPTiM trial (NCT00769704), published in OncoTargets and Therapy. The analysed subgroup is the patients with stage IIIB, IIIC or IVM1a melanoma in the randomised population: 249 patients, of whom 163 were allocated to talimogene laherparepvec (T-VEC) and 86 to subcutaneous GM-CSF. The Results text gives the 249 total and states that it is 57.1 percent of the 436-patient intent-to-treat population. The derived share, 249 divided by 436, is 57.1 percent and agrees with the printed value.

The canonical source is the PMC JATS XML listed above. The cached XML carries six tables: Table S1 (participating institutions), Table 1 (injection volume by lesion size), Table 2 (baseline characteristics), Table 3 (efficacy), Table 4 (adverse events) and Table 5 (durable response by risk). It also references three figures. The figure images were not read, and no value in this report was taken from a figure. The registry record for NCT00769704 and the three other trials cited in the Discussion are listed in the snapshot, but no registry field was compared in this audit.

## Audited Claims & Verbatim Quotes

The efficacy claims in the Results are that the durable response rate (DRR) and the overall response rate (ORR) were higher with T-VEC. Table 3 prints the DRR row as "DRR, n (%) * 41 (25.2) 1 (1.2)" and the ORR as 66 (40.5) and 2 (2.3). The Statistical analysis section names the test: "An unadjusted Fisher’s exact test was used to evaluate the difference in DRR and ORR between treatment arms." These two statements are the central claims tested here.

The population statement "In total, 249 patients with stage IIIB (n=34), IIIC (n=97), or IVM1a (n=118)" was tested against the Table 2 stage counts. The stage counts reconcile: 22 + 12 = 34, 66 + 31 = 97 and 75 + 43 = 118, which total 249 across the two arms. The Table 2 sex, ECOG performance status and line-of-therapy partitions were tested the same way. The Table 3 and Table 4 percentages, and the Table 3 response-at-last-assessment figure of 46 of 66 (69.7 percent), were also recomputed.

## Deterministic Forensic Verification

Ten checks were sealed. Two are contingency checks on the two-by-two durable-response and overall-response tables, each compared with the printed inequality P < 0.0001. Eight are denominator-conservation checks on the sex, disease stage, ECOG performance status and line-of-therapy partitions of Table 2, one per arm, each compared with the stated arm size of 163 or 86. Each check's methods quote is the paper's statement of its analysis population or test.

Derived two-sided Fisher exact p-values are 8.1 x 10^-8 for DRR (41 of 163 against 1 of 86, with non-responders 122 and 85) and 1.6 x 10^-12 for ORR (66 of 163 against 2 of 86). Both lie below the printed bound of 0.0001. If the GM-CSF denominator is instead the 76-patient safety count shown in Table 4, the derived p-values are 6.9 x 10^-7 and 3.9 x 10^-11, and the decision does not change.

Every printed percentage in Tables 2 to 5 was recomputed from its printed count and denominator. One hundred seventy-two one-decimal values reproduce exactly. The one whole-number figure in the text, 20 of 41 durable responders (49 percent), derives to 48.8 percent and rounds to the printed 49 percent.

The Table 3 intervals were recomputed by two methods. The DRR intervals match the asymptotic binomial interval that the footnote names. For T-VEC the derived interval is 18.49 to 31.81 (printed 18.5 to 31.8). For GM-CSF it is minus 1.10 to 3.43 (printed 0.0 to 3.4, with the negative lower limit reported as zero). The ORR intervals do not match that method. The derived asymptotic intervals are 32.96 to 48.03 for T-VEC and minus 0.86 to 5.51 for GM-CSF. The printed ORR intervals, 32.9 to 48.4 and 0.3 to 8.1, match the Clopper-Pearson exact interval, which derives to 32.88 to 48.45 and 0.28 to 8.15. The exact method reproduces all four printed endpoints at one decimal. The method difference is recorded below and was not counted.

The Results text gives the DRR difference as 24 percent, with a 95 percent interval of 17.0 to 31.0. The derived Wald interval for the difference is 23.99 percent, with limits 16.95 and 31.03. These round to the printed values, although the lower limit sits about 0.005 point above its rounding edge. The number needed to treat, derived as 100 divided by 23.99, is 4.17. Across the rounding limits of the printed percentages it lies between 4.15 and 4.18, which is consistent with the text's "approximately four".

Table 4 grade 3 or higher adverse events reproduce: 53 of 163 (32.5 percent) for T-VEC and 18 of 76 (23.7 percent) for GM-CSF. Table 5 percentages also reproduce: 2 of 41 (4.9 percent), 39 of 41 (95.1 percent), 17 of 121 (14.0 percent), 104 of 121 (86.0 percent), 3 of 75 (4.0 percent) and 72 of 75 (96.0 percent). The text's "about 95 percent" and "14 percent" agree.

Labels used in this report: printed values are the counts, percentages, interval endpoints and p-value bounds taken from the article's text and tables. Derived values are the Fisher exact p-values, the Wald and exact intervals, the arm difference, and the number needed to treat, each computed in Python from printed counts. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the subgroup counts from randomisation through the durable-response and overall-response comparisons. The sensitivity question is whether a different plausible denominator would change a printed percentage or a significance decision.

For one-decimal percentages the kernel flags a row only when the derived and printed values differ by more than two half-units, which is 0.10 point. Under that tolerance, the printed DRR and ORR percentages reproduce on the 163 and 86 denominators. On the 76-patient GM-CSF safety denominator, the GM-CSF DRR (1 of 76, derived 1.3 percent) and ORR (2 of 76, derived 2.6 percent) would not match the printed 1.2 and 2.3. The printed GM-CSF response percentages therefore rely on the 86 denominator, while the Table 4 percentages rely on 76. The significance decision is insensitive to this choice, as stated above.

The footnoted asymptotic ORR interval would fail the kernel tolerance at the T-VEC upper limit: the derived value is 48.03 against a printed 48.4, a difference of 0.37 points. Under the exact method the largest difference is 0.05 point (48.45 derived against 48.4 printed), which is within tolerance.

Two count gaps are not percentages, so no tolerance applies to them. The LDH rows of Table 2 sum to 157 of 163 for T-VEC (a gap of 6) and to 78 of 86 for GM-CSF (a gap of 8), while the printed percentages use 163 and 86. Table 5 rows sum to 162 for T-VEC against 163. These gaps are recorded below and were not counted.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the subgroup comparisons are descriptive. The paper states that all subgroup comparisons are descriptive, at a nominal two-sided 5 percent level without multiplicity adjustment, and that the subgroup was not designed to detect subgroup differences. The sealed contingency checks test only the printed inequality. Their significance is nominal and does not establish a treatment-by-stage interaction, which the paper does not test.

Alternative explanation two: the GM-CSF arm size differs by table. Table 2 and Table 3 use 86 randomised patients, while Table 4 uses 76 safety-population patients, and Table 5 uses 1 plus 75. The Table 4 footnote describes the safety population as all randomised and treated subjects, but the number of randomised GM-CSF patients who were not treated is not printed. The sealed denominator checks use the 86 stated in the Results.

Discrepancies recorded but not counted:

1. Table 2, LDH rows: T-VEC 154 + 2 + 1 = 157 against 163, and GM-CSF 75 + 2 + 1 = 78 against 86. The percentages use 163 and 86 and reproduce. The table has no missing row. An undisclosed missing or excluded category would account for the gap, so this is not counted as a denominator mismatch.
2. Table 5, T-VEC rows: 41 + 121 = 162 against 163. GM-CSF rows sum to 76, which matches the Table 4 safety count. A one-patient gap for T-VEC would be explained only by an undisclosed exclusion, so it is not counted.
3. Table 3, ORR interval method: the footnote states an asymptotic interval. The printed ORR intervals match the exact Clopper-Pearson method, while the DRR intervals in the same table match the asymptotic method. The mixed method is not disclosed, so it is recorded only.
4. Table 3, subsequent-therapy block: the column headers read "T-VEC (n = 67)" and "GM-CSF (n = 43)", while the percentages use 163 and 86 (67 of 163 is 41.1 percent; 43 of 86 is 50.0 percent). The header appears to label the numerator, so it is recorded only.
5. Table 4 GM-CSF denominator: 76 against the 86 randomised patients in Table 2. The ten-patient difference is not quantified in the text.
6. Results, health-related quality of life: the TOI difference is printed as 4.5 percent, while the printed proportions 28.0 and 23.4 differ by 4.6. Rounding bounds of the two values (4.5 to 4.7) include 4.5, so this is within bounds and is noted only for completeness.

Cloned-tuple screen: no whole table row is duplicated with its test statistic. Identical count pairs recur across Table 4 rows with different adverse-event names, such as 3 (1.8) against 0 (0.0). The one repeated full row, Infected neoplasm, appears under both the grade 3 and serious adverse event blocks, which is plausible for one event type. The Missing row appears under ECOG and Sites with the same counts, which is consistent with the same missing patients. No cloned-tuple finding is raised.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text of the article. Kaplan-Meier estimates, the hazard ratios and intervals for overall survival, time to treatment failure, time to response and duration of response, and the landmark analyses could not be recomputed, because record-level trial data are not printed. The health-related quality-of-life percentages could not be recomputed, because per-measure evaluable denominators are not printed. The interval midpoints for those percentages match the printed differences within rounding, which is recorded but is not a check. Exposure-adjusted adverse-event rates need patient-years, which are not printed. The number needed to harm rests on Figure 3B, which was not read. Figures 1 to 3 were not read. The intent-to-treat figures in the Introduction and Discussion come from reference 6 and were not checked. Registry fields for the cited NCT identifiers were not compared.

The verdict REPRODUCED_CLEAN rests on ten sealed checks, all of which reproduce. It does not resolve the interval-method, count-sum and label discrepancies listed above, which were recorded but not counted as findings.
