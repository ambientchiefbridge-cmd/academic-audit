# Audit Report: ASTHMAXcelED: A Patient-Facing Asthma Mobile Application with High User Acceptance and Improved Clinical Outcomes.

- Work ID: `psyc-pmc13404525`
- Track: `psych-behavior`
- DOI: `10.1055/a-2812-0739`
- PMCID: `PMC13404525`
- Journal: ACI open

## Target Work & Canonical Source Anchors

- `pmc_pmc13404525` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13404525&retmode=xml` (SHA-256: `d9eee0e73b82a47e640a4cc94d36134e546423dad1d9f00a3d049465dc09b416`)
- `ctgov_nct05013073` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05013073` (SHA-256: `4786331ca9b71c0e7fd56a1c1e261eecc94327f4e1f85d0a8affc6bb310340e5`)

The target is a prospective cohort study of an app for adults discharged from two urban emergency departments with an asthma exacerbation, conducted from May 2021 to March 2022. The paper reports 247 patients screened, 149 enrolled, 127 completing the 2-week follow-up and 124 completing the 4-week follow-up. The primary outcome is the Asthma Control Test (ACT) at 4 weeks; secondary outcomes are quality-of-life items, emergency department revisits and hospitalisations, and a UTAUT-based acceptance survey (n = 122 with usable intention scores). The audit used the JATS full text in the canonical source above, with its seven data tables and two figures. The PDF and the figure images were not retrieved, so figure values were not read. The ClinicalTrials.gov record was retrieved in the canonical snapshot; its outcome fields were not compared with the paper's outcome wording in this bundle.

## Audited Claims & Verbatim Quotes

The abstract and results state that the share with good asthma control (ACT > 19) rose from 27% to 54%. The results text gives the counts: "The proportion of participants with good asthma control (ACT score > 19) significantly increased from 27% (34/124) to 54% (67/124), p < 0.01, 4 weeks after discharge." Table 2 prints the same counts. The recomputed values are 34/124 = 27.4% and 67/124 = 54.0%, both reproducing. The Results text reports "After 4 weeks, 9/124 (7%) patients reported having returned to any ED for asthma" (Table 4 prints 9 (7)); 9/124 = 7.3%, which reproduces.

The results text states: "A total of 58/124 (46%) patients were discharged on steroids." This is checked as chk-2 below.

The Table 1 education row for the ACT <= 19 column reads: "Graduate completed 4 (12) 7 (7) 4 (16)". The column header reads "ACT <= 19 ( n = 90)". This is checked as chk-1 below.

The UTAUT Table 5 header reads: "Behavioral intention to use score ( n = 123)", and its strata read "1 ( n = 5) 2 ( n = 1) 3 ( n = 68) 4 ( n = 24) 5 ( n = 24)". This is checked as chk-4 below.

The multivariable Table 6 row reads: "Educational level (y) a 0.92 1.32 -0.26 to 0.08 0.32". This is checked as chk-3 below.

## Deterministic Forensic Verification

Precheck found 7 tables and 0 nhst-scannable statistics, so every table was read and recomputed by hand from the printed counts. Table 1 has 61 non-zero count-and-percentage cells. Of these, 60 reproduce at the printed precision (rounding half-up to whole percent) and one fails: Graduate completed, ACT <= 19, 7 of 90 = 7.78%, printed 7%. Table 2 (34 (27), 67 (54)) and Table 4 (9 (7), 0 (0)) reproduce. Text percentages checked: 27%, 54%, 7%, 0%, 39% (48/122 = 39.3%), 5% (6/122 = 4.9%), 62% (77/124), 61% (76/124), 17%/18%/18%/17%/29% for the 98 non-enrolled patients (each count reproduces), and 46% (58/124), which fails. The 87% Hispanic-or-Black figure in the Discussion reproduces on the 123 patients with a recorded race (107/123 = 87.0%), but not on 124 (86.3%); the race block explains the difference.

Four checks are sealed, all as FINDING_CONFIRMED with a tier 3 or tier 2 severity:

1. chk-1 (contingency): Table 1, ACT <= 19, Graduate completed. Printed 7%; recomputed 7.78%, which rounds to 8%. A printed 7% requires a count between 6.5% and 7.5% of 90, which no integer count gives except 6 (6.67%). The denominator would have to lie between 94 and 107 for the count of 7 to print as 7%.
2. chk-2 (contingency): Results text, "58/124 (46%)". Recomputed 46.77%, which rounds to 47%. The printed 46% is reproduced by 57/124 (45.97%) or by 58/127 (45.67%). The 127 denominator is the 2-week follow-up count stated in the Results, not the 124 analysed population named in the same sentence, so it was not used to clear the check.
3. chk-3 (regression_consistency, CI containment): Table 6, educational level, beta 1.32 with 95% CI -0.26 to 0.08. The point estimate lies outside its own interval. The printed p of 0.32 is consistent with a coefficient near -0.09, the midpoint of the printed interval. The table's odds ratio for this row (0.92) is not exp(1.32) = 3.74; see the unsealed list.
4. chk-4 (supplement_conservation, denominator_conservation): Table 5, header n = 123. The five strata sum to 122 (5 + 1 + 68 + 24 + 24), which matches the 122 used in the text and in Table 7. A header of 122 would close the gap; the paper's stated 124 completers minus the two non-users also gives 122. Declaring the two non-users as missing gives 124, which also does not equal 123.

Rows run and sealed: Table 1 (61 non-zero cells recomputed, 60 reproduce, 1 sealed as chk-1); Table 2 (2 cells, both reproduce); Table 4 (2 cells, both reproduce); text percentages (listed above, 1 sealed as chk-2); Table 6 (6 rows: containment and OR-versus-beta arithmetic, 1 containment failure sealed as chk-3); Table 5 header (1 sealed as chk-4); Table 7 and Table 3 (no printed n or test statistic that the kernel can recompute, not sealed). Total checks in the bundle: 4.

Table 6 p-values. For performance expectancy, effort expectancy and social influences, the standard error implied by the printed interval (width / 3.92) gives two-sided p values of 0.020, 0.0015 and 0.0058, which round to the printed 0.02, 0.002 and 0.006. These pass, but the kernel tests them only as containment, so they are not counted as substantive checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for each sealed check is a single printed value that does not equal its own printed inputs. For chk-1, the printed 7% would need the count to be 6 (6.67%) or the denominator to lie between 94 and 107 (7 out of 94 to 107 rounds to 7%). The printed education column sums to 90, which agrees with the column header, so the denominator is not the explanation for this cell. For chk-2, the printed 46% would be reproduced by a count of 57 out of 124 (45.97%). The sentence names 124 as the analysed population, so the count of 58 and the denominator of 124 are both printed and both used. For chk-4, the header value 123 would become 122 if one digit were changed. The bundle records the one-digit change as a possible explanation; the paper does not state which value is correct.

The arithmetic used in this report is derived from printed counts, not from figure images. The CI-derived standard errors for Table 6 are derived from the printed bounds, not printed by the paper. The rounding bounds of each printed percentage were applied at half-unit precision. The Discussion's 87% Hispanic-or-Black figure was not treated as a finding: it reproduces on the 123 patients with a recorded race (107/123 = 87.0%).

Table 6 odds ratios do not correspond to the printed coefficients for three rows. For performance expectancy, effort expectancy and social influences, exp(beta) equals the printed odds ratio within rounding (6.82 against 6.85, 11.25 against 11.22, 10.07 against 10.05). For age, exp(0.03) = 1.03 but the printed odds ratio is 10.3, a factor of ten. For educational level, exp(1.32) = 3.74 is the printed odds ratio of the sex row, and the printed odds ratio of 0.92 corresponds to a coefficient of about -0.08, close to the sex row's printed -0.09. This pattern could reflect a row-alignment error in the table, but the paper does not say so, and no kernel mode tests odds ratios against exp(beta). These rows are reported as unsealed.

## Falsification Checks & Alternative Explanations

The denominator alternatives tested for each sealed check were: for chk-1, the block sum (90), the column header (90) and the overall analysed N (7 of 124 would be 5.6%, which also does not reproduce 7%); the block sum and header agree, so they do not explain the printed 7%. For chk-2, the 127 two-week denominator reproduces 46%; this is recorded as an alternative, not as a clearance, because the sentence states 124 and the paper does not give a steroid count for 127. For chk-3, the regression row was tested against the printed interval only; an unstated correction would not move an estimate outside its own interval, so the containment failure stands. For chk-4, the printed non-user count of two (text) and the imputation sentence were tested: neither makes the header total 123 given the five strata. The imputation of missing UTAUT responses is stated, but the paper does not say the strata include imputed values, so the explanation was not accepted.

Table 1 has three blocks where the printed counts do not sum to the column n. These are unsealed, because the paper prints no missing-data count or block total that would rule out unanswered items. Race in the ACT <= 19 column sums to 89 of 90 (the printed percentages reproduce on 90). Smoking status in the ACT <= 19 column sums to 85 of 90 (percentages reproduce on 90). Education in the lost-to-follow-up column sums to 24 of 25. The completers' race counts sum to 123 of 124. These are survey items that participants can leave unanswered, so the shortfalls are listed here and not sealed.

Further unsealed items: the McNemar p < 0.01 for the change in the proportion with good control (Table 2) cannot be recomputed without the discordant pair counts. The quality-of-life means and SDs in Table 3 and the ACT-change means in Table 7 have no printed group n, so they cannot be tested. The Sex row of Table 6 prints only one bound of its interval (-3.62), so containment cannot be tested. The Table 5 Spearman coefficients (rho 0.69 to 0.80) with p < 0.001 are consistent with n = 122 by a t test, but the rho values have no printed test statistic, so they were not sealed. Wording: the results text says performance and effort expectancy "remained positively associated with BI (p < 0.02)", but performance expectancy is printed at p = 0.02 and social influence, also significant at p = 0.006, is omitted from that sentence. The Clinical Relevance Statement says "more than doubling" of good control; 67/34 = 1.97, so the ratio is below two. These are noted as wording issues without a kernel check.

## Limitations & Scope of Verdict

The verdict rests on printed counts and percentages in the JATS full text. Individual participant data were not available, so no check tests the analyses themselves, only whether the printed numbers agree with each other and with the text. The PDF table layout and the figure images were not used. Several statistics (McNemar, Wilcoxon, the multivariable model's sample size, the Spearman tests) print no inputs that would allow recomputation. The four sealed discrepancies are small in size and do not change the paper's primary ACT proportion or its healthcare-use counts; they affect the education and steroid statements and one group size. The verdict does not evaluate causal claims, the nonrandomised design, or the generalisability limits the authors state.
