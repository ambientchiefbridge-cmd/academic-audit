# Audit Report: Home-Based Exercise Prehabilitation During Preoperative Treatment for Pancreatic Cancer Is Associated With Improvement in Physical Function and Quality of Life.

- Work ID: `clin-pmc7050956`
- Track: `clinical-trials`
- DOI: `10.1177/1534735419894061`
- PMCID: `PMC7050956`
- Journal: Integrative cancer therapies

## Target Work & Canonical Source Anchors

- `pmc_pmc7050956` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7050956&retmode=xml` (SHA-256: `b390151a948f07c8bcd47dfff0fcb3b4446d032ccbc09c7d6c5262d4664ba78f`)
- `ctgov_nct02295956` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02295956` (SHA-256: `96fd7a6a2712b0c8dec0e602c813a05126de773aa95187e434bdfe4cbdbb21d7`)

The target study is a single-arm prospective trial of a home-based exercise program given during preoperative chemotherapy, chemoradiation, or rest in patients with resectable pancreatic adenocarcinoma. The paper reports 50 enrolled participants (abstract; Table 1, N = 50), enrollment between February 2015 and January 2017, and a publication in 2019. The registry record for NCT02295956 was retrieved from the ClinicalTrials.gov API and is the second canonical source. Its study start date is 2015-02-02, its primary completion date is 2019-06-06, and its enrollment is listed as 75 with type ACTUAL. The full-text JATS XML was retrieved and parsed for all prose, tables and table footnotes. The supplementary table was not downloaded, and the participant-flow figure (Figure 1) was not retrieved as an image, so any counts printed only in those items were not examined.

## Audited Claims & Verbatim Quotes

The audited claims were the counts and percentages in Table 1 (ECOG performance status and body mass index categories), the treatment-group counts and percentages in the first Results paragraph, and the number of participants given for the baseline physical function values in the Results text and in the Table 2 title. The quotes used as source locators are taken from the cached full-text XML and the cached registry JSON with the verification tool, not typed by hand. The ECOG quote reads "ECOG performance status 0 14 (28) 1 32 (64) 2 4 (8)" within the Table 1 block. The treatment quote reads "13 patients (26%) received chemotherapy alone". The text quote reads "baseline physical function of the 50 participants was as follows: 6MWT 462.5 (82.7) meters". The Table 2 title reads "Outcome Measures at Baseline Assessment and at the Preoperative Follow-up Visit (Reported in 45 Patients)".

Table 2 and Table 3 were read in full. Their claims are listed in the inventory in `proof.json` and in the falsification section below.

## Deterministic Forensic Verification

Four checks were sealed. Three are `contingency` checks that test one-way count rows with printed percentages against their stated total of 50. The fourth is a `claim_consistency` check that compares the two participant counts printed for the same baseline values.

- `chk_1_table1_ecog_contingency`: counts 14, 32 and 4 sum to 50. Recomputed percentages are 28.0%, 64.0% and 8.0%, which match the printed 28%, 64% and 8% exactly. Verdict: REPRODUCED_CLEAN.
- `chk_2_table1_bmi_contingency`: counts 18, 18 and 14 sum to 50. Recomputed percentages are 36.0%, 36.0% and 28.0%, matching the printed 36%, 36% and 28%. Verdict: REPRODUCED_CLEAN.
- `chk_3_results_treatment_contingency`: counts 13, 25 and 12 sum to 50. Recomputed percentages are 26.0%, 50.0% and 24.0%, matching the printed 26%, 50% and 24%. Verdict: REPRODUCED_CLEAN.
- `chk_4_table2_sample_size`: the Results text says 50 participants and the Table 2 title says 45 patients for the same four baseline means and SDs. Verdict: CLAIM_CONSISTENCY_MISMATCH.

Rows run and passed, counted after the last change: the three contingency checks tested 12 rows in total (9 printed percentages and 3 row totals), and all 12 passed. The sample-size check compared one pair of printed counts and failed. Values that were computed by the script are the sums and percentages above. Values that were printed are the counts, percentages and N values. No value was read from a figure image.

Additional arithmetic checked by hand and not sealed: the Table 1 percentages for female sex (24 of 50 = 48.0%), sarcopenia (28 of 50 = 56.0%), frailty (8 of 50 = 16.0%), and the surgical resection count in the text (24 of 50 = 48.0%) all reproduce at the printed precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sample-size check depends on both passages describing the same values. They do: the walk test 462.5 (82.7), sit-to-stand 11.4 (4.2), handgrip 35.7 (11.8) and gait speed 1.17 (0.2) are identical in the text and the table. The counts would agree if the text said 45, or if the table title applied 45 to the follow-up column only.

The three percentage checks have no rounding sensitivity. Each printed percentage is a whole number equal to the exact value, so a denominator of 50 reproduces all of them exactly.

The FACT-Hep totals in Table 2 show a separate sensitivity case, which is not sealed. At baseline the printed FACT-G mean (84.0) plus the hepatobiliary subscale mean (54.1) is 138.1, against the printed FACT-Hep mean of 137.9. The gap of 0.2 is larger than the 0.15 bound implied by the three values' rounding to one decimal, so the additivity would fail if all three means used the same patients. At follow-up the sum is 142.2 against 142.3, a gap of 0.1 that lies within the bound. The paper does not state the sample size for each score, so this difference is reported and not sealed.

## Falsification Checks & Alternative Explanations

Alternative explanation for the two sample sizes. The 45 may be the patients measured at both visits, with the baseline column covering all 50. The title and footnotes of Table 2 do not say this, and the title applies 45 to both columns.

Registry enrollment, compared and not sealed. The registry record lists 75 actual participants, and the paper reports 50. The paper covers patients who presented between February 2015 and January 2017, while the registry record closed in June 2019. The two counts cover different periods, so they do not describe the same population. The paper does not mention participants enrolled after January 2017. Earlier versions of the registry record were not retrieved.

Registered primary outcome not compared. The registry lists one primary outcome, "Feasibility of Prehabilitation Program Among Pancreatic Patients," with the description "Feasibility established if > 60% of patients are adherent" and a time frame of 6 weeks. The paper does not report an adherence percentage against that threshold and does not label any of its measures as primary. Because the paper does not designate primary outcomes, the outcome comparison was not sealed. The paper also reports a mean preoperative program duration of 16 weeks (standard deviation 9 weeks), which is longer than the registered 6-week preoperative window. This is reported and not sealed.

Table 2 P values were not recomputed. The table prints means and standard deviations only, and the stated test is the Wilcoxon signed-rank test for paired data. Individual-level data would be needed. Table 3 prints betas and P values without standard errors, t values or confidence intervals, so a regression consistency check would test containment only. The abstract's beta and P values for the 6MWT, self-reported physical functioning, LPA and SA match the Table 3 entries, but agreement between text and table was not treated as verification.

## Limitations & Scope of Verdict

The verdict covers the full-text JATS XML, the registry JSON record and the printed tables and text of the paper. The supplementary table was not downloaded, and Figure 1 was not retrieved as an image. The verdict does not establish whether 45 or 50 is the correct count. It does not change any printed mean, SD or P value, so the headline impact is recorded as not affecting the main results.

Checks sealed: 4 in total, of which 3 are REPRODUCED_CLEAN and 1 is a FINDING_CONFIRMED discrepancy. Items reported and not sealed: the FACT-Hep additivity difference at baseline (0.2 against a 0.15 bound), the registry enrollment of 75, the registered primary outcome and its 6-week time frame, and the untestable Wilcoxon and regression values.
