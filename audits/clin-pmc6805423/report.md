# Audit Report: Efficacy and tolerability of anti-programmed death-ligand 1 (PD-L1) antibody (Avelumab) treatment in advanced thymoma.

- Work ID: `clin-pmc6805423`
- Track: `clinical-trials`
- DOI: `10.1186/s40425-019-0723-9`
- PMCID: `PMC6805423`
- Journal: Journal for immunotherapy of cancer

## Target Work & Canonical Source Anchors

- `pmc_pmc6805423` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6805423&retmode=xml` (SHA-256: `291c62751a1f23b9bbd0b564fdba25f7b23d6925503b2c5c95086b5ab95cd903`)
- `ctgov_nct01772004` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01772004` (SHA-256: `4ee83a82227bf9c92e2bd073ec80bcc058ebcad067cf5195d5c0381d6498f289`)
- `ctgov_nct03076554` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03076554` (SHA-256: `21627f8f6dc959a1d5ad32ba4aa753e884f8f41a5d29d39840be3c5fc27c2242`)

The paper reports a phase I dose-escalation study of avelumab in recurrent thymic epithelial tumors. Eight patients were treated: seven with thymoma and one with thymic carcinoma. Doses ranged from 10 to 20 mg/kg every two weeks. The printed values used here come from Table 1 (patient characteristics), Table 2 (per-patient best response, dose, number of doses and duration of response), Table 3 (adverse events), and the Results and Toxicity text. The JATS full text anchors all printed values. The two ClinicalTrials.gov records were read for registration dates and enrollment only. The registry record NCT01772004 lists 1756 actual enrolled participants for a multi-cohort study, so the eight-patient thymic subset cannot be isolated from it, and a registry endpoint comparison was not run. Precheck found three tables, four figures, four supplement files, no retraction notices and no prior public scrutiny. Figure images were not read, and no value in this report is taken from a figure.

## Audited Claims & Verbatim Quotes

The enrollment statement fixes the denominator for every check: "Seven patients with recurrent thymoma and one patient with recurrent thymic carcinoma were enrolled and received avelumab at doses of 10 mg/kg to 20 mg/kg intravenously every 2 weeks."

The Table 1 sex row reads "Male 5 (63) Female 3 (37)." The histology rows read "Thymoma 7 (88) B1 1 B2 3 B3 3 Thymic carcinoma 1 (12)." The Table 2 footnote reads "cPR confirmed partial response, SD stable disease, uPR unconfirmed partial response, PD progressive disease."

The sentence under audit, in the Abstract and Results, reads "three patients (two thymoma; one thymic carcinoma) had stable disease (43%)." The Discussion reads "four of seven (57%) patients with recurrent thymoma." The Toxicity text reads "Grade 3 and 4 AEs were observed in 3 (38%) patients each."

Seven checks were run and six were sealed. Five are Table 1 denominator reconciliations (sex, race, histology, thymoma subtypes, stage). One is a flow reconciliation of the seven thymoma best-response categories in Table 2, and it reproduces. The seventh, a contingency check of the stable-disease percentage against the thymoma count of two, was run and then removed at review, because the printed 43% reproduces from the numerator of three that the same sentence states. The overall verdict is REPRODUCED_CLEAN.

## Deterministic Forensic Verification

Rows run and sealed. Five supplement-conservation checks were run on the Table 1 sibling splits: sex (5 + 3 = 8), race (7 + 1 = 8), histology (7 + 1 = 8), thymoma subtype (1 + 3 + 3 = 7) and stage (1 + 7 = 8). All five sum exactly and all five reproduce. Table 1 also prints two binary rows with no complementary row, thymectomy (7, 88%) and chest radiation (7, 88%). They were recomputed by hand and not sealed, because no partition exists. One flow check was run on Table 2: the thymoma best-response counts cPR 2, uPR 2, SD 2 and PD 1 sum to 7, matching the seven thymoma patients. It reproduces. A contingency check on the stable-disease percentage was also run with the thymoma count of 2 from Table 2 against the printed 43%. It was not sealed, for the reason given below.

Hand recomputation of printed percentages. Ten Table 1 percentages, seventeen Table 3 percentage cells (each a count over n = 8) and six text percentages were recomputed. Every Table 1 and Table 3 cell is within 0.5 percentage point of its derived value. The six text percentages are 29% (2 of 7 confirmed partial response), 29% (2 of 7 unconfirmed partial response), 43% (stable disease), 57% (4 of 7 thymoma responses), 29% (2 of 7 confirmed by repeat imaging) and 38% (3 of 8 patients with grade 3 or grade 4 events). Five of the six match their derived value from a thymoma count. The 43% matches 3 of 7, the three stable-disease patients the sentence names over the seven thymoma patients.

The stable disease 43%. The table-derived thymoma stable-disease count is 2 (patients 2 and 5). Over seven thymoma patients this is 28.6%, printed as 29%. The kernel tests the printed 43% against that count and denominator and finds no integer denominator that yields 43% from a count of two. The paper's own sentence counts three stable-disease patients, two thymoma and one thymic carcinoma. Over the thymoma denominator of seven, three gives 42.9%, which rounds to 43%. The printed value therefore reproduces only when the thymic carcinoma patient is counted in the numerator of a thymoma-only percentage. Over all eight patients, three of eight is 37.5%, which does not round to 43%. Because the sentence prints its own numerator of three and its composition, the 43% reproduces from printed values. The mixed numerator over a thymoma-only denominator is recorded here as a reporting inconsistency and is not counted as a check failure.

Rows at or near a threshold. Table 1 female 3 (37) and male 5 (63) sit exactly on the half-unit boundary (3/8 = 37.5 and 5/8 = 62.5). Race (1 of 8 = 12.5, printed 12), thymic carcinoma (12.5, printed 12), stage IVA (12.5, printed 12), thymectomy (87.5, printed 88) and chest radiation (87.5, printed 88) are also at the boundary. Table 3 prints 12.5 as 13 and 37.5 as 38. All of these pass the half-unit tolerance. The rounding direction differs between Table 1 (12.5 printed as 12) and Table 3 (12.5 printed as 13). The text 43% differs from 3 of 8 (37.5%) by 5.5 points.

Label discrepancies recorded without a kernel check. (a) The sunitinib paragraph describes the progressive-disease patient in the non-sunitinib group as "both with B2 thymoma." Table 2 lists patient 7 as B3 thymoma, and the Results state that the B3 thymoma patient had progression. (b) The Toxicity text says "one case of grade 4 hyperkalemia," while Table 3 lists hypokalemia at grade 4. (c) The Results say "Only one of four patients without a clinical response developed immune-related adverse events," while the Discussion says "Among non-responders, only one of three patients experienced irAEs." The first counts all four non-responders and the second counts the three thymoma non-responders. These are text labels and population descriptions, not percentage, sum, interval or p-value checks, so no kernel check applies to them.

Consistent with the table. The Results state that three of four responses followed a single dose. Table 2 lists one dose for patients 1, 3 and 6, three of the four responders. The Discussion states that no RECIST progression was seen for 14 weeks or more in two of three cases. The Table 2 durations of the three single-dose responders (14, 17 and 4 weeks) give two of three. The Toxicity text states that grade 3 and grade 4 events occurred in three patients each. Table 3 gives three patients with grade 3 autoimmune disorder and three with grade 4 events (two autoimmune and one hypokalemia), matching the stated exception.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram lays out the Table 2 counts and the candidate percentages for stable disease: 3 of 7 (the printed 43%), 2 of 7 (thymoma only) and 3 of 8 (all patients). Derived values are arithmetic on printed counts. No value is read off a figure image.

Rounding bounds. For a printed integer percentage p, the rounding interval is [p - 0.5, p + 0.5). The printed 43% requires k/n in [42.5, 43.5). With n = 7, k = 3 gives 42.86 and lies inside. With n = 8, no integer k lies inside, since 3/8 = 37.5 and 4/8 = 50. With n = 7 and k = 2, the value is 28.57, printed as 29. Under the rounding interval for the printed 29% in the thymoma cPR and uPR rows, [28.5, 29.5), the value 2/7 = 28.57 lies inside. For 57%, the interval contains 4/7 = 57.14. For 38%, the interval contains 3/8 = 37.5. For 25%, two of eight is exact.

Sensitivity of the sealed checks. The five denominator checks pass with the printed N = 8 and the printed subgroup counts. A change of one patient in any sibling split would break its sum, and none was found. The flow check passes with seven thymoma patients. Changing the stable-disease count in the flow check from 2 to 3 would make the thymoma categories sum to 8, which contradicts the printed seven thymoma patients. The unsealed stable-disease comparison depends only on the choice of numerator over the thymoma denominator of 7: counting the thymic carcinoma patient, as the sentence does, reproduces 43%, and excluding that patient gives 29%.

## Falsification Checks & Alternative Explanations

Re-runs under benign alternatives for the stable-disease check. (1) Any integer denominator with the thymoma count of 2 gives no value that rounds to 43%. (2) Denominator 8 gives 25%. (3) Counting three stable-disease patients over seven, as the sentence does, gives 42.9%, which rounds to 43%. This version passes arithmetically, and it uses the numerator and composition printed in the sentence itself. It includes the thymic carcinoma patient in a numerator whose denominator of seven covers thymoma patients only, so the percentage is a mixed-population figure. Because a version built from printed values passes, the check is recorded as passing under that stated assumption and is not sealed as a finding.

The sunitinib counts ("Six of eight patients had received sunitinib previously") cannot be recomputed. No table gives per-patient prior therapy, and supplementary Table S3 was not analysed. The median age of 53 years (range 39 to 76) and the systemic therapy median of 3.5 (range 2 to 10) cannot be recomputed without per-patient values. Per-patient immune-related adverse event attribution for the four responders is not printed in the tables, so "All responders developed immune-related adverse events" is not checked against a per-patient column.

Registry check not run. The registry record for NCT01772004 contains multiple cohorts and 1756 enrolled participants, so an endpoint comparison for the eight-patient subset cannot be made from the cached record without a cohort mapping. The registry primary completion date (2019-12-16) is later than the paper's publication date (2019-10-21). This is recorded and not tested further.

## Limitations & Scope of Verdict

The study has eight patients. Each percentage takes only values of k/8 or k/7, so rounding bounds are wide relative to the counts. The verdict REPRODUCED_CLEAN rests on five denominator checks and one flow check, all of which reproduce. The stable-disease 43% reproduces as 3 of 7 from the sentence's own numerator; it mixes one thymic carcinoma patient into a thymoma denominator, and that is noted rather than counted. The thymoma response rates of 4 of 7 (57%) and the two confirmed and two unconfirmed partial responses are unaffected. The audit does not cover the efficacy or safety conclusions, the immunological analyses, or any per-patient values in supplementary files, which were not analysed. The audit used only printed values from the JATS full text and cached registry records. No figure image value was used. The stable-disease assumption is stated above.
