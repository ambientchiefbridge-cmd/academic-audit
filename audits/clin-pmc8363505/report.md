# Audit Report: CAR T cells with dual targeting of CD19 and CD22 in adult patients with recurrent or refractory B cell malignancies: a phase 1 trial.

- Work ID: `clin-pmc8363505`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-021-01436-0`
- PMCID: `PMC8363505`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc8363505` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8363505&retmode=xml` (SHA-256: `867e42cc8a75e80b049727ee1a4f4f2b73ead1a13b8348b0eeb8c3076711b2a5`)
- `ctgov_nct03233854` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03233854` (SHA-256: `9171f54b06b904031d734406c66bf45ed3bbbda4399e9b14c3ba9fa33819f800`)
- `ctgov_nct04088890` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04088890` (SHA-256: `cf871ed153c82899690d7f13fd634dcb1bf809429ea89196f3cdaf7de030d925`)

The target is a phase 1 trial of a bispecific CAR T product that targets CD19 and CD22 in adults with relapsed or refractory B-ALL and LBCL. The text reports 39 enrolled patients, with 17 in the B-ALL cohort and 22 in the LBCL cohort, and 38 patients who received the infusion. Table 1 lists 22 LBCL rows and Table 2 lists 17 B-ALL rows, and the infused-patient count in the table rows matches the text. The two ClinicalTrials.gov records were retrieved as anchors; their registry dates were read but no registry check was counted in the verdict.

## Audited Claims & Verbatim Quotes

The claims audited were the printed counts and percentages that can be tallied from the patient-level Tables 1 and 2, and the one baseline percentage sentence in the Results that is tied to Table 2. Each quoted sentence below was obtained with `desk.py quote`.

- "Cytokine release syndrome (CRS) of any grade occurred in 29 patients (76%)".
- "Grade ≥3 CRS occurred in 2 patients (5%)".
- "Neurological toxicity occurred in 14 patients (37%".
- "the best ORR at any time point was 62%" with "Five of 13 responders" in the same sentence group and "n = 21" for the LBCL cohort.
- "the CR rate was 29%" for the same LBCL cohort.
- "leading to an overall CR rate of 88%" for the B-ALL cohort.

Two baseline sentences were also compared with Table 2 row tallies and are documented, not sealed: "29% had previous CD22-directed therapy" and the 63% with previous CNS involvement. For the CD22 comparison, the six inotuzumab-containing entries in its "Previous anti-CD19/CD22" column are the rows for SA13, SA26, SA29, SA30, SA35 and SA37.

## Deterministic Forensic Verification

The contingency kernel was run on four sealed rows, chk-2 through chk-5. In each, the count, the percentage and the denominator are all printed in the text (38 infused patients and an LBCL cohort of n = 21). Two more rates, the LBCL CR rate and the B-ALL CR rate, were recomputed from tallies of the Best response column of Table 1 or Table 2; they reproduce but are not sealed, because the tallied counts have no printed token to bind.

Baseline CD22 sentence (documented, not sealed): the text gives 29% for previous CD22-directed therapy. Table 2 has 6 inotuzumab-containing entries among 17 B-ALL patients, which is 35.3%. The printed 29% corresponds to 5 of 17 (29.4%). The 6 is a tally of table cells with no printed total, so no printed token carries it and the bundle cannot bind it as a check input.

Reproduced rates (chk-2 to chk-5 sealed, the two CR rates from tallies): CRS of any grade, 29 of 38 (76.3%, printed 76%); grade 3 or higher CRS, 2 of 38 (5.3%, printed 5%); neurotoxicity, 14 of 38 (36.8%, printed 37%); LBCL best ORR, 13 of 21 (61.9%, printed 62%); LBCL CR, 6 of 21 (28.6%, printed 29%); B-ALL CR or CRi responses, 15 of 17 (88.2%, printed 88%). The LBCL Best response column holds 6 CR and 7 PR among 21 infused patients, which matches the printed 13 responders, and the B-ALL column holds 15 CR or CRi and 2 PR among 17.

Rows run: 8 (four sealed rows, two tallied response rates and two baseline comparisons). Rows sealed: 4, and all reproduce. Rows that sit near a rounding threshold: chk-5 (61.9% rounds to 62%, and the CI reported by the paper, 38 to 82%, matched a Clopper-Pearson interval recomputed as 38.4 to 81.9%); the tallied LBCL CR rate (28.6% rounds to 29%); chk-3 (5.3% rounds to 5%). All of these rows reproduce.

Not sealed, computed for the record: the Clopper-Pearson intervals for the 3-month response rates (5 of 15 and 6 of 15, printed as 12 to 62% and 16 to 68%) reproduce within rounding, using the scipy beta quantile method. The B-ALL day 28 counts (14 CR and 3 PR of 17) are not in the table and were not checked.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the CD22 row, the printed 29% is consistent with 5 of 17 (29.4%) and with no denominator near 17. The table lists 6 inotuzumab-containing entries. A denominator of 21 would give 6 of 21 = 28.6%, which rounds to 29%, but the B-ALL cohort is stated as 17 patients, so this alternative is not plausible. The implied count is therefore 5 of 17, and the table entry that differs cannot be identified from the paper. One possible reading is that one listed inotuzumab exposure was not counted as CD22-directed in the text, but the paper does not say so.

For the CNS sentence, the printed 63% does not match the table. The table shows 10 of 17 patients with previous or active CNS disease (58.8%). The printed value is consistent with 10 of 16 (62.5%, which rounds to 63%), so the sentence is consistent with one unlisted exclusion from the denominator. That alternative is not disclosed in the paper. Under it the comparison passes, so the row is recorded here with that assumption stated.

Printed values are: the cohort sizes, the response counts, and the CRS and neurotoxicity counts, which are stated in the text. Derived values are: the tallies from table rows, the percentages recomputed from those tallies, and the Clopper-Pearson intervals. Values read off a figure image: none.

## Falsification Checks & Alternative Explanations

The CD22 comparison was rerun under the alternatives that the paper does not rule out. The alternative denominators tested were 17 (the stated B-ALL cohort size, which gives 35.3%) and 21 (the LBCL cohort size, which gives 28.6% and rounds to 29%). Denominator 21 is excluded because the B-ALL cohort is stated as 17 patients. No footnote in Table 2 excludes patients from the baseline column. The difference therefore remains under every denominator tested. It rests on a tally of table cells rather than a printed count, which is why it is documented here and not sealed; a reader comparing the text with Table 2 will see the same 6 of 17.

The CNS row was rerun under the alternative denominator 16, which passes, as stated above.

The reproduced rows were checked for the alternative that the percentages are computed from a different cohort. For the LBCL rows, the paper states a best-response cohort of 21 infused patients, so the denominators were kept at 21. The table tally of 16 CRS-positive LBCL patients and 13 CRS-positive B-ALL patients gives 29 of 38 infused patients, which matches the text.

Other wording differences: the Figure 4 caption says "Six patients had <1,150 CD19 molecules per cell," and Table 1 lists one LBCL patient at exactly 1150 molecules per cell, which is not below 1,150. The six low-CD19 patients in the text are reproduced if that patient is counted at the cutoff, so this is a wording difference and not a count difference. The statement of 4 of 14 (29%) LBCL patients with CD19 negative or low expression at progression mixes IHC and flow criteria, and the combined rule is not stated, so it could not be checked.

## Limitations & Scope of Verdict

The audit covers the printed text, Table 1, Table 2 and the table footnotes of the JATS XML. The supplementary figures and the Extended Data tables were not parsed, and the Extended Data statements for the 3-month response and the tocilizumab use (15 patients, 39%) could not be checked from the table rows. The verdict rests on the four sealed safety and response rows, with the two tallied CR rates as supporting recomputations. It does not state that every baseline sentence matches Table 2: the CD22 (29% printed, 6 of 17 tallied) and CNS (63% printed, 10 of 17 tallied) sentences differ from the table rows, as documented above. Neither enters the safety or efficacy results.

The McNemar, Fisher and Firth tests, and the registry comparisons with the ClinicalTrials.gov records, were not recomputed. The table-row tallies are computed by script from the JATS, not verified against the published PDF, and the kernel checks use those tallies as inputs. No claim about intent is made. The verdict describes only the arithmetic of the printed values.
