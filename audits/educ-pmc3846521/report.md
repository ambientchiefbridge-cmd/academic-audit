# Audit Report: What do I want to be with my PhD? The roles of personal values and structural dynamics in shaping the career interests of recent biomedical science PhD graduates

- Work ID: `educ-pmc3846521`
- Track: `education-policy`
- DOI: `10.1187/cbe.13-02-0021`
- PMCID: `PMC3846521`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc3846521` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3846521&retmode=xml` (SHA-256: `ef87b4b3b4a8c9c7d32dd3f999513ab790f141940fe2a2e19a93b2b1f41cd857`)

This audit examines Gibbs and Griffin (2013), a mixed-methods study of career-interest formation among 38 recent biomedical sciences PhD graduates who earned doctorates between 2006 and 2011 across 28 institutions. The authors conducted 11 semistructured focus groups (two to six participants each) paired with a brief demographic and career-interest questionnaire classifying respondents into high interest in a faculty career (rating 4 or 5 on a 5-point Likert scale for research-intensive or teaching-intensive academic tracks) versus low interest (rating 1 to 3 on both academic options). The JATS XML editorial timeline records receipt on 2013-02-04, acceptance on 2013-06-26 (142-day turnaround), and handling editor Vivian Siegel. Quantitative comparisons across high-interest (n = 19) and low-interest (n = 18) subgroups appear in Tables 1 to 3, alongside narrative percentages in Figure 1 and Results.

## Audited Claims & Verbatim Quotes

All checked statements and tables are anchored directly to `pmc_pmc3846521`:

- Cohort size and subgroup split (`.//body` and `.//table-wrap[@id='T1']`): "is found in Table 1 (full information on participants is found in Supplemental Table S1). The cohort included 38 scientists who received their PhDs at 28 different institutions between 2006 and 2011: 36 in the basic" and "Table 1. Characteristics of study participants a Interest in faculty position High ( n = 19) Low ( n = 18) Female 14 9 Male 5 9 URM 7 10".
- Missing demographic questionnaire footnote (`.//table-wrap[@id='T1']`): "institution 12 b 15 Completed postdoctoral training 16 11 Currently a postdoctoral trainee 13 6 a One participant did not complete the demographic questionnaire but self-identified to the investigators as belonging to a URM group. b One participant completed".
- Subgroup percentages in Results (`.//body`): "Eighteen participants (47%) belonged to URM groups (14 African American/black, 4 Hispanic/Latino)" and "Of those completing PhD training in the United States, the majority (73%) received PhDs from one of the top-50 funded research universities."
- Objective performance metrics including h-index (`.//table-wrap[@id='T2']`): "6 (1-19) Mean impact factor, journal publications (range) 5.8 (0.76-36.28) 6.1 (0.73-32.4) Mean h-index (range) 5 (1-11) 4.7 (1-10) Median years to PhD completion (range) 6 (4-8) 5.25 (4-7)".
- PhD advisor relationship contingency table and test claim (`.//table-wrap[@id='T3']` and `.//body`): "Interest in faculty position High ( n = 19) Low ( n = 18) Positive 42% 56% Mixed/negative 47% 28% Not described 11% 16%" and "Differences between two groups were not statistically significant ( p > 0.05, two-tailed t -test)."

## Deterministic Forensic Verification

Five deterministic checks in `proof.json` verified the tabular counts, percentages, integer-mean granularity, and cohort conservation:

1. `chk_table1_contingency` (`contingency`, `REPRODUCED_CLEAN`): Table 1 sex-by-interest counts `[[14, 9], [5, 9]]` sum to column totals `19` and `18` (`37` questionnaire respondents out of `N = 38` total subjects). Reported main-text shares `18/38 = 47.37%` (reported `47%`) and `27/37 = 72.97%` (reported `73%` for U.S.-trained participants) match exact rounding, with uncorrected chi-square p = 0.1376 and two-sided Fisher exact p = 0.1837.
2. `chk_table2_grim_low_hindex` (`grim`, `REPRODUCED_CLEAN`): For integer-valued `h-index` in Table 2, the Low-interest subgroup (`n = 18`, reported range `1-10`) has reported mean `4.7`. GRIM confirms feasibility for integer sums `84` (`84/18 = 4.6667`) and `85` (`85/18 = 4.7222`), both rounding to `4.7`.
3. `chk_table2_grim_high_hindex` (`grim`, `REPRODUCED_CLEAN`): For the High-interest subgroup (`n = 19`, reported range `1-11`), reported mean `5` (zero decimals) is feasible across integer sums `86` through `104`, including `95` (`95/19 = 5.0000`).
4. `chk_table3_contingency` (`contingency`, `REPRODUCED_CLEAN`): From Table 3 percentages and column denominators (`n = 19` and `n = 18`), the unique integer contingency matrix is `[[8, 10], [9, 5], [2, 3]]` (row sums `18, 14, 5`; column sums `19, 18`). Exact contingency analysis yields uncorrected chi-square `1.5392` (`p = 0.4632`), consistent with the reported non-significant threshold `p > 0.05`.
5. `chk_cohort_conservation` (`supplement_conservation`, `REPRODUCED_CLEAN`): The Table 1 subgroup split (`19 + 18 = 37`) plus `1` declared missing demographic questionnaire (Footnote `a`) conserves `N = 38` with zero unexplained gap.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under rounding sensitivity checks, Table 3 percentages map uniquely to integer counts because `1/19` increments by `5.26` percentage points and `1/18` increments by `5.56` percentage points. In the Low-interest column (`n = 18`), `10/18 = 55.56%` rounds to `56%`, `5/18 = 27.78%` rounds to `28%`, and `3/18 = 16.67%` would round to `17%` independently (`56 + 28 + 17 = 101%`), so reporting `16%` reflects standard largest-remainder rounding to enforce a `100%` column sum rather than a count error. Similarly, for Table 2 GRIM bounds at `n = 18` and one decimal place, every `0.0556` step in the mean corresponds to one unit in the total `h-index` sum; the nearest counterfactual sums below and above `84-85` are `83` (`4.6111 -> 4.6`) and `86` (`4.7778 -> 4.8`), leaving no ambiguity around `4.7`. For Figure 1A (`N = 38`), narrative percentages (`55.2%`, `26.3%`, `10.5%`, `5.3%`, plus one undescribed respondent at `2.6%`) correspond to integer counts `21 + 10 + 4 + 2 + 1 = 38`, with `21/38 = 55.26%` truncated by `0.06` percentage points to `55.2%`. Figure 1B (`57.1%`, `17.9%`, `10.7%`) corresponds to `16`, `5`, and `3` out of `28` postdoctoral trainees (`38 - 10` non-postdocs).

## Falsification Checks & Alternative Explanations

Before finalizing clean reproduction, candidate edge cases were tested against alternative explanations. First, the apparent mismatch between `N = 38` in the text and `19 + 18 = 37` in Tables 1 to 3 is explicitly resolved by Table 1 Footnote `a`, which documents one URM participant who did not complete the demographic questionnaire (and whose `h-index` is likewise marked unknown in Supplemental Table S1). Second, the `73%` top-50 U.S. institution share reflects `27 / 37 = 72.97%` using the `37` U.S.-trained participants (`38 - 1` overseas participant, Judy), rather than `27 / 36 = 75.0%`. Third, inspection of the publisher-hosted Supplemental Table S1 PDF (`supp_12.4.711_CombinedSupMats1.pdf`) confirms the exact integer sums (`h-index` sums `95` for High and `84` for Low; advisor counts `8, 9, 2` and `10, 5, 3`) and verifies that independent-samples t-tests on first-author publications (`p = 0.137`), total publications (`p = 0.331`), `h-index` (`p = 0.713`), and years to PhD (`p = 0.767`) all remain well above `p = 0.05`. Two minor non-decision-affecting discrepancies were observed in Supplemental Table S1 outside the main-text deterministic checks: for Low-interest years to PhD (`n = 18`), the 9th sorted value is `5.25` and the 10th is `6.0` (true midpoint `5.625`, whereas Table 2 lists `5.25`), and `14` High-interest participants are coded as `Postdoc` at focus group time in Table S1 versus `13` in Table 1 (consistent with one participant having already accepted a liberal arts faculty offer). Neither nuance alters any statistical threshold or qualitative conclusion.

## Limitations & Scope of Verdict

This audit verifies the canonical JATS XML record (`pmc_pmc3846521`), Tables 1 to 3, Figure 1 narrative percentages, and cohort conservation through five deterministic checks (`contingency`, `grim`, and `supplement_conservation`). Because the article reports two-tailed t-test results only as inequality bounds (`p > 0.05`) without printing test statistics, degrees of freedom, or standard deviations in the main text, direct NHST p-value recomputation from printed t-values and GRIMMER variance checks were not applicable. Primary focus-group transcripts, qualitative coding memos, and external citation-retraction snapshots were not bundled in `source_snapshot.json` and remain outside the scope of this deterministic verification.
