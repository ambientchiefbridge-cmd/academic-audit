# Audit Report: Severe Fatigue and Persistent Symptoms at 3 Months Following Severe Acute Respiratory Syndrome Coronavirus 2 Infections During the Pre-Delta, Delta, and Omicron Time Periods: A Multicenter Prospective Cohort Study.

- Work ID: `nutr-pmc10249989`
- Track: `nutrition-epi`
- DOI: `10.1093/cid/ciad045`
- PMCID: `PMC10249989`
- Journal: Clinical infectious diseases : an official publication of the Infectious Diseases Society of America

## Target Work & Canonical Source Anchors

The audited article is a multicenter prospective cohort study of adults tested for SARS-CoV-2. It compares 3-month fatigue and symptoms across pre-Delta, Delta, and Omicron testing periods, and it reports adjusted odds ratios for COVID-positive and COVID-negative participants. The canonical text is the PMC JATS XML. The linked registry record is ClinicalTrials.gov NCT04610515, read as a JSON record. Both sources are pinned by SHA-256 in the bundle snapshot.

- `pmc_pmc10249989` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10249989&retmode=xml` (SHA-256: `5d711877a4bc173de6a679b8c89709905ce95c4f2c556a34920d3e29e57c3592`)
- `ctgov_nct04610515` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04610515` (SHA-256: `f7785af0d4874118ef0d59224c1e514e22355e6fedf37ecfc7dcd07c8b8a533b`)

Printed participant counts in the Results text are 8,298 screened, 5,475 enrolled and completed a baseline survey, and 3,223 analysed with complete baseline and 3-month data. Table 1 reports N = 2402 SARS-CoV-2 positive participants. The primary outcome is prolonged severe fatigue, defined as a Fatigue Severity Score of 25 or higher at 3 months. The JATS editorial metadata lists a received date of 2022-11-11 and a publication date of 2023-01-27. All of these values are printed in the source.

## Audited Claims & Verbatim Quotes

The Table 1 tobacco-use block reads, verbatim: "Tobacco use j .199 Daily 184 (6.1) 25 (5.6) 74 (6.2) 36 (4.9) Weekly 62 (2.0) 15 (3.3) 24 (2.0) 9 (1.2)", and "Not at all 2605 (85.9) 384 (85.3) 1019 (85.6) 642 (86.9)". The footnote reads: "Missing tobacco use information, n = 23."

The Table 2 severe-fatigue row reads: "Fatigue Severity Score ≥25 302 (12.7) 76 (16.7) 135 (11.5) 91 (12.3) .017". The Results text reads: "(16.7% vs 11.5% vs 12.3%; P = .017; Table 2)".

The Table 3 loss-of-smell row reads: "Loss of smell 305 (12.8) 89 (19.3) 189 (15.9) 27 (3.7) <.001".

The Table 4 rows read: "Any HEENT 0.84 (.65-1.09) 0.53 (.40-.71) 0.63 (.50-.79) 1.38 (.85-2.24) 1.69 (1.04-2.73) 1.22 (.83-1.79)" and "Loss of smell 0.86 (.63-1.17) 0.15 (.09-.25) 0.18 (.12-.28) 4.94 (1.03-23.7) 1.25 (.21-7.51) 0.25 (.08-.82)".

The Methods state, verbatim: "We conducted χ 2 testing to compare the risk of 8 individual fatigue symptoms, severe fatigue", and "We performed multivariable regression to examine differences across the 3 VOC time periods".

## Deterministic Forensic Verification

Every number below is either printed in the source (labelled printed), computed by summing printed cells (labelled derived), or computed from printed counts with a stated test (labelled recomputed).

- chk-1, contingency, Table 1 tobacco block (CONTINGENCY_MARGIN_IMPOSSIBILITY, provisional). The period columns sum to 450 (Pre-Delta), 1190 (Delta), and 739 (Omicron), for 2379 in total (derived). The printed Overall column reads 184, 62, 44, 139, and 2605, for 3034 in total (printed and derived). These do not equal the period sums (135, 48, 36, 115, and 2045, derived). The "Not at all" count of 2605 exceeds the stated overall N of 2402 (printed). The uncorrected Pearson chi-square P from the five-by-three period table is 0.1988 with 8 degrees of freedom (recomputed), which reproduces the printed .199.
- Footnote reconciliation (derived). The printed header denominators 463, 1198, and 741 minus the period tobacco sums 450, 1190, and 739 give 13, 8, and 2. These total 23, which matches the printed footnote count of missing tobacco information.
- chk-2, contingency, Table 2 severe fatigue (REPRODUCED_CLEAN). The period totals 456, 1179, and 738 sum to the printed N of 2373 (derived). The recomputed P is 0.01652, which reproduces the printed .017. The printed percentages 16.7, 11.5, 12.3, and 12.7 reproduce from their counts and denominators.
- chk-3, contingency, Table 3 loss of smell (REPRODUCED_CLEAN). The recomputed P is 1.0 x 10 to the minus 18, which is consistent with the printed P below .001. The printed percentages 19.3, 15.9, 3.7, and 12.8 reproduce.
- chk-4, log-ratio CI midpoint, Table 4 Any HEENT, Omicron versus pre-Delta (REPRODUCED_CLEAN). The geometric midpoint of 0.40 and 0.71 is 0.5329 (derived), which rounds to the printed 0.53.
- chk-5, log-ratio CI midpoint, Table 4 loss of smell, SARS-CoV-2 negative group, Delta versus pre-Delta (REPRODUCED_CLEAN). The geometric midpoint of 1.03 and 23.7 is 4.9407 (derived), which rounds to the printed 4.94.

Wider scan, not sealed as checks. The Table 2 and Table 3 P values (39 in total) were recomputed as uncorrected Pearson chi-square tests from printed counts and period denominators. 35 of 39 match at printed precision. Four do not: Table 3 joint pain (printed below .001, recomputed 0.0040), Table 3 runny nose (printed .047, recomputed 0.04648), Table 3 hair (printed .277, recomputed 0.27648), and Table 2 sleep disturbance (printed .163, recomputed 0.16245). The significance decision at alpha .05 is unchanged for all four. The period counts in every row of Tables 2 and 3 sum to the printed overall counts. The other Table 1 rows that were spot-checked also reconcile. All 172 parsed odds-ratio cells in Table 4 pass the log-scale midpoint test at two-decimal rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the Overall column were divided by the stated N of 2402, the derived percentages would be 7.7, 2.6, 1.8, 5.8, and 108.5, and none of the printed values would reproduce. If the Overall column were divided by the period-sum denominator of 2379, the derived percentages would be 5.7, 2.0, 1.5, 4.8, and 86.0, against printed values 6.1, 2.0, 1.5, 4.6, and 85.9. Using the kernel tolerance, a row flags only when the derived and printed values differ by more than two half-units, which is 0.10 percentage point here. Under that rule the Daily row (0.43 point) and the Less than monthly row (0.23 point) would flag, while Weekly, Monthly, and Not at all would not.

The only denominator under which all five printed percentages reproduce is 3034, which equals the printed column total (derived: 6.06, 2.04, 1.45, 4.58, and 85.86). The paper does not state 3034 as a denominator. Printed integer counts carry no rounding bound. The printed percentages carry a half-unit bound of 0.05 point, and the derived values above are computed without any assertion of a bound.

## Falsification Checks & Alternative Explanations

A single mistyped cell does not account for the pattern, because all five Overall counts differ from their period sums, and the "Not at all" count exceeds the stated N. A different population or denominator is not disclosed: the table header states N = 2402, and the missing-data footnote (23) matches the period gaps. A multiple-response coding would not produce percentages that sum to about 100 (printed Overall percentages sum to 100.1 with rounding), which argues against that explanation. The period columns alone reproduce the printed P value, so the test used for the printed P is consistent with those columns.

Discrepancies seen but not counted: Table 3 joint pain and the three other rows listed above, where the recomputed P differs from the printed P without changing the decision at alpha .05. The Results text reports 1158 of 5475 as 21.1 percent, but 1158/5475 is 21.15 percent, which rounds to 21.2 at one decimal. That is a difference of 0.05 point, within the 0.2-point tolerance. The registry record lists an actual enrollment of 6000, while the paper reports 5475 enrolled. The registry primary outcome is worded as medium and long-term sequelae with an 18-month time frame, while the paper's primary outcome is 3-month severe fatigue. The current registry record was read, but historical snapshots were not searched, so amendment disclosure was not checked. The registry start date of 2020-12-15 is four days after the paper's pre-Delta window opens on 11 December 2020. The registry first-submission date of 2020-10-28 precedes both dates.

## Limitations & Scope of Verdict

This audit used only the printed content of the JATS XML (tables, Results, and Methods text) and the current ClinicalTrials.gov JSON. Supplementary appendices, including the sensitivity analyses, the model 2 estimates quoted in the text, and the COVID-negative tables, were not retrieved. The COVID-negative percentages and P values quoted in the Results text were therefore not checked. Figure 1 and Figure 2 were not read.

The finding in chk-1 is provisional. It rests on printed values only, and the individual-level data needed to confirm it against source records were not available. The verdict describes internal consistency of the printed table and does not characterize how the discrepancy arose. The remaining checks confirm consistency of the printed values for the rows listed and make no claim about the study's conclusions.
