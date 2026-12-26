# Audit Report: Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint inhibitor-related adverse events.

- Work ID: `psyc-pmc8237720`
- Track: `psych-behavior`
- DOI: `10.1136/jitc-2021-002435`
- PMCID: `PMC8237720`
- Journal: Journal for immunotherapy of cancer

## Target Work & Canonical Source Anchors

- `pmc_pmc8237720` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8237720&retmode=xml` (SHA-256: `bed8e30d5e6c852a835be93bd0dd257dae8425d655be644c6fd025bb70224652`)
- `ctgov_nct04438382` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04438382` (SHA-256: `ed77ef707f17a5110b63aaeb6e080f8c771927aceb7765544e0b36ee85057841`)

The audited work is the Society for Immunotherapy of Cancer clinical practice guideline on immune checkpoint inhibitor-related adverse events, published in the Journal for immunotherapy of cancer in 2021. It is a guideline rather than a primary study. Its numbers are incidence rates and counts quoted from cited studies, together with a summary of levels of evidence. The only table (Table 1) lists the Oxford levels of evidence and contains no counts. The canonical source is the PMC full-text XML listed above. The work metadata also lists the trial registration NCT04438382; no registry data were retrieved for this audit, and no registry content is used in any check. The audit covers only the printed text of the guideline. The primary studies it cites were not downloaded.

## Audited Claims & Verbatim Quotes

The audit extracted the printed sentences that pair a count with a percentage and a printed denominator. Six such pairs were found, and each is a sealed contingency row in proof.json.

1. Registry sentence (section on cardiovascular toxicity): "data gathered from an eight-center patient registry of 964 patients treated with ICIs found that the overall incidence of myocarditis was 1% (n=35)."
2. Myocarditis outcome sentence (same section): "Among the 35 patients with myocarditis, 16 (46%) experienced a major adverse cardiac event."
3. Neurological toxicity: "Another single-institution study found an incidence of 1.5%, with 28 patients with neurological irAEs grade ≥3 among 1,834 patients treated with ICIs over a 6-year period."
4. Neurological toxicity: "...by anti-AChR antibody and anti-MuSK antibody of 66.7% (30/45) and 5.3% (1/19), respectively."
5. Hepatobiliary toxicity: "...reported a cholangitis incidence of 3% (3 cases)."

Other printed percentages were compared with the text around them. Where a group size or count was not printed, the percentage could not be tested, and these are listed in the inventory with the reason.

## Deterministic Forensic Verification

Six contingency rows were run through the kernel, and all six were sealed. One row fails: the registry sentence (chk-myocarditis-incidence). The kernel computes 35/964 = 3.63% against the printed 1%, a percentage_mismatch that returns CONTINGENCY_MARGIN_IMPOSSIBILITY. The other five rows reproduce at the printed precision: 16/35 = 45.71% against 46%; 28/1,834 = 1.53% against 1.5%; 30/45 = 66.67% against 66.7%; 1/19 = 5.26% against 5.3%; and 3/91 = 3.30% against 3%.

The following values were checked by hand and were not sealed, for the reasons given. Troponin elevation 94%, abnormal EKG 89% and normal LVEF 51% among the 35 myocarditis cases each match a whole count of 35 (33/35 = 94.3%, 31/35 = 88.6%, 18/35 = 51.4%), but no count is printed for them. The re-challenge percentages of 43% and 13% (n = 40) fall on the half-unit boundary of 17/40 = 42.5% and 5/40 = 12.5%, inside the rounding tolerance. The 26% and 26% re-challenge values (n = 38) match 10/38 = 26.3%. The 25% value for re-challenged pneumonitis (n = 12) matches 3/12 exactly. The odds ratio of 12.0 with 95% CI 2.1 to 67.1 implies a two-sided p of 0.0049 on the log scale, which rounds to the printed 0.005; the geometric midpoint of the interval is 11.87. The colitis (n = 32, 37%) and myocarditis (n = 22, 25%) figures among fatal combination-therapy toxicities imply a denominator of 87, which is not printed, so they were not sealed.

The number of checks is stated as follows: six contingency rows were run and six were sealed, of which one is a failing row and five are passing rows. Other printed percentages, including the steroid-timing and mortality-by-treatment groups, lack printed group sizes and were not tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed count of 35 and the printed denominator of 964 give an incidence of 3.63%. The printed value is 1%. The printed 1% has a rounding window of 0.5% to 1.5%. With the stated denominator of 964, a count between 5 and 14 would print as 1% (derived: 0.005 x 964 = 4.82 and 0.015 x 964 = 14.46). With the printed count of 35, a denominator between 2,334 and 7,000 would print as 1% (derived: 3,500 / 1.5 = 2,333.3 and 3,500 / 0.5 = 7,000). The guideline prints no denominator in that range for this registry. The difference of about 2.6 percentage points is far larger than the half-unit tolerance of 0.5 points at the printed precision. The discrepancy is therefore between two printed numbers in the same sentence, and it is not a rounding difference.

The sentence is background to the guideline's myocarditis recommendations. Those recommendations, covering suspicion, baseline and serial troponin and EKG, and corticosteroid dosing, do not cite the 1% figure or the count of 35, so the discrepancy is recorded as not affecting the headline recommendations.

## Falsification Checks & Alternative Explanations

The failing row was rerun under each benign alternative that the paper does not rule out. A different denominator in the range 2,334 to 7,000 would reproduce 1%, but the paper names only the 964-patient registry and prints no other denominator for it. The other denominators in the text belong to different analyses: 2,279 patients in the lipase analysis gives 1.5%, not 1%, and the case series of more than 4,000 patients concerns cholecystitis. Rounding to the nearest integer and rounding half-to-even give the same result, because 3.63% is far from any rounding boundary. The table footnotes were checked: the guideline's only table has no counts and no footnote on this sentence. The guideline's sentence on limited data says: "Owing to the low number of events, data on incidence divided by drug and by specific cardiovascular toxicities (eg, myocarditis, pericardial disease) are limited." That sentence describes the scarcity of incidence data and does not state a missing-data rule that would explain the gap. A reading in which 1% refers to a different measure, such as per treatment course or per patient-year, is not stated in the paper and cannot be tested. Under the rules applied to this bundle, none of these alternatives is a genuine non-finding, so the failing row stays sealed as a finding with tier 2 table arithmetic.

## Limitations & Scope of Verdict

The verdict covers the printed text of this guideline and only the pairs listed above. It does not assess the cited primary studies, which were not downloaded, and it does not assess the registry paper from which the 964-patient figure is drawn. Figure content was not examined. Percentages without printed denominators were not tested, and the sentences that print group rates without group sizes were not tested. The finding is confined to one background sentence, and it describes an internal inconsistency in the printed numbers. It does not say which number is correct. The source of the mismatch cannot be determined from the bundle.
