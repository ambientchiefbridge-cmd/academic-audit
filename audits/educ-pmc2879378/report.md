# Audit Report: Promoting undergraduate interest, preparedness, and professional pursuit in the sciences: An outcomes evaluation of the SURE program at Emory University

- Work ID: `educ-pmc2879378`
- Track: `education-policy`
- DOI: `10.1187/cbe.09-08-0057`
- PMCID: `PMC2879378`
- Journal: CBE life sciences education (2010)

## Target Work & Canonical Source Anchors

- `pmc_pmc2879378` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2879378&retmode=xml` (SHA-256: `791d2640a8c6e8357c60019b203ff9146493cf92806418df15dcd920ee2afa18`)

Junge et al. (2010) evaluate the Emory University Summer Undergraduate Research Experience (SURE) program across two primary empirical components: (1) an online follow-up survey (OFS) of 250 alumni out of 743 contacted from the 1990–2004 cohorts (Tables 2–5), and (2) an institutional transcript analysis of 21,364 Emory undergraduates who entered in fall 1987 or later and graduated within four years through spring 2008, comparing 475 SURE participants against 20,889 nonparticipants (Tables 6–8), alongside an admissions subsample (`n = 5,065` in Tables 6 and 8; `n = 5,073` in Methods prose; `n = 5,063` in Table 7). Additional sections summarize 2007–2009 SURE II–III survey averages (Figure 1) and 2002–2009 internal exit surveys.

## Audited Claims & Verbatim Quotes

All audited numerical claims are anchored directly to the canonical PMC JATS XML (`PMC2879378_fullText.xml`).

In Table 6 (`.//table-wrap[@id='T6']`), complete-sample counts and senior-year outcome means are stated for all 21,364 students:

> "work/performance ( n = 21,364) Characteristic Status n % SURE participant? Yes 475 2.2 No 20,889 97.8 Gender Female 11,648 54.5 Male 9716 45.5 Ethnic minority Yes 2356 11.0 No 19,008 89.0"

> "min./max 3.52 0/4 SAT score, math Mean, min./max 645 0/800 SAT score, verbal Mean, min./max 623 0/800 Complete sample ( n = 21,364) No. of science classes, senior year Any level 0.78 Advanced"

> "0.49 GPA, all courses Senior year 3.90 GPA, science courses Freshman year 1.90 Senior year 1.19"

> "Subsample: admissions office data available ( n = 5065) SURE participant? Yes 114 2.2 No 4951 97.8"

In the Methods section (`.//body`), the authors explicitly define how missing senior-year science coursework was coded:

> "For students who did not take any science classes during their senior or freshman year, science GPA for that year was coded as zero, rather than as missing. We believe the resulting adjusted science GPA (aGPA) captures course work choice (a real-time science interest indicator) and allows us to retain these students in our sample."

In Table 8 (`.//table-wrap[@id='T8']`), subgroup means, mean differences, counts, percentages, and significance values are reported for the full sample (`n = 21,364`) and admissions subsample (`n = 5,065`):

> "classes a 1.58 0.47 1.16 <0.01 Senior-year advanced-level science classes a 1.92 0.76 1.11 <0.01 Senior-year science aGPA a 2.80 1.12 1.11 <0.01"

> "n = 5065) High school GPA a 3.67 3.51 0.16 0.020 SAT Math a 683 645 38 0.010 SAT Verbal a 663 622 41 0.005"

> "Other control variables Gender b Female 245 51.6 11,403 53.4 1.8 0.193 Male 230 48.4 9486 46.6 1.8 Ethnic minority? b Yes 58 12.2 2,298 10.8 1.4 0.690 No 417 87.8 18,591 89.2 1.4"

> "a Two-sample t test (continuous variables; compares means of participants vs. nonparticipants). b Mantel-Haenszel chi-square test (categorical variables; linear relationship baseline and exit proportions of response categories)."

In Table 7 (`.//table-wrap[@id='T7']`), bivariate and multivariate OLS regression estimates are reported:

> "21,364) b 1.16 (0.02) 1.11 (0.04) 1.65 (0.07) Multivariate (OLS) regression ( n = 21,364) c 0.97 (0.05) 0.92 (0.04) 1.38 (0.07)"

## Deterministic Forensic Verification

Eight deterministic checks were executed against the canonical JATS XML in `proof.json`. Five checks confirmed arithmetic and statistical conservation errors in Table 8 relative to Tables 6 and 7 (`chk-1` through `chk-5`), while three control checks reproduced cleanly (`chk-6` through `chk-8`):

1. **Check `chk-1` (`table_ratio_and_subgroup`, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`) — Senior-year science classes**: Using Table 8 subgroup means (`1.58` for `n = 475` SURE participants; `0.47` for `n = 20,889` nonparticipants), the exact weighted mean across `N = 21,364` is `0.49468` (`0.495`), which diverges from the Table 6 overall mean of `0.78` by `0.28532` (exceeding the `0.01` rounding tolerance by more than 28-fold). Within Table 8 itself, `1.58 - 0.47 = 1.11`, whereas the printed `Mean difference` column is `1.16`.
2. **Check `chk-2` (`table_ratio_and_subgroup`, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`) — Senior-year advanced-level science classes**: Using Table 8 subgroup means (`1.92` for `n = 475`; `0.76` for `n = 20,889`), the exact weighted mean is `0.78579` (`0.786`), diverging from Table 6's reported `0.49` by `0.29579`. Internally, `1.92 - 0.76 = 1.16`, whereas the printed `Mean difference` column is `1.11`. Moreover, advanced-level science classes are a strict subset of all science classes, yet Table 8 reports more advanced-level classes than total science classes in both groups (`1.92 > 1.58` and `0.76 > 0.47`).
3. **Check `chk-3` (`table_ratio_and_subgroup`, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`) — Senior-year science aGPA**: Using Table 8 subgroup means (`2.80` for `n = 475`; `1.12` for `n = 20,889`), the weighted mean is `1.15735` (`1.157`), compared to Table 6's reported `1.19` (discrepancy `0.03265 > 0.01`). Table 8 also prints `Mean difference = 1.11`, whereas `2.80 - 1.12 = 1.68` and Table 7 reports a bivariate coefficient of `1.65 (0.07)`.
4. **Check `chk-4` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`) — Table 8 Gender 2x2 table**: The counts `[[245, 230], [11403, 9486]]` sum cleanly to row totals `[475, 20889]` and column totals `[11648, 9716]` (`N = 21,364`), and Pearson chi-square yields `p = 0.1927` (`0.193`, matching the table). However, nonparticipant percentages are printed as `53.4%` Female and `46.6%` Male, whereas the exact row percentages out of `20,889` are `54.589%` (`54.6%`) and `45.411%` (`45.4%`).
5. **Check `chk-5` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`) — Table 8 Ethnic minority 2x2 table**: The counts `[[58, 417], [2298, 18591]]` sum cleanly to `[475, 20889]` and `[2356, 19008]`, but nonparticipant percentages are printed as `10.8%` Yes and `89.2%` No instead of `2,298 / 20,889 = 11.001%` (`11.0%`) and `18,591 / 20,889 = 88.999%` (`89.0%`). Furthermore, the printed `Significance` value of `0.690` does not match any standard 2x2 p-value (`chi2_uncorrected p = 0.4053`, Mantel-Haenszel `p = 0.4053`, Yates `p = 0.4484`, Fisher exact `p = 0.4148`).
6. **Clean control checks (`chk-6`, `chk-7`, `chk-8`, `REPRODUCED_CLEAN`)**: In the admissions subsample (`n = 5,065`), Table 8 `SAT Verbal` (`663` for `n = 114`; `622` for `n = 4,951`) yields a weighted mean of `622.923`, rounding to Table 6's `623`. In Table 7, the multivariate OLS estimate `beta = 0.97`, `SE = 0.05` (`t = 19.4`, `df = 21,358`) is algebraically consistent with `p < 0.01`. Full-text scanning detected zero LLM generation residue artifacts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each Table 8 discrepancy traces to a concrete, reproducible arithmetic mechanism:

- **Row transposition in Table 8 course counts (`chk-1`, `chk-2`)**: Swapping the `Yes mean` and `No mean` entries between row 1 (`1.58`, `0.47`) and row 2 (`1.92`, `0.76`) resolves four contradictions simultaneously. Under the swapped assignment, total senior-year science classes (`1.92` vs `0.76`) yield a difference of `1.16` (matching Table 8's printed `1.16` and Table 7's `1.16 (0.02)`) and a weighted mean of `0.7858` (matching Table 6's `0.78` within `0.006`, or `0.79` rounding), while advanced-level classes (`1.58` vs `0.47`) yield a difference of `1.11` (matching Table 8's `1.11` and Table 7's `1.11 (0.04)`) and a weighted mean of `0.4947` (matching Table 6's `0.49`). It also restores subset monotonicity (`1.58 <= 1.92` and `0.47 <= 0.76`).
- **Repeated difference entry and GPA gap (`chk-3`)**: In row 3 (`Senior-year science aGPA`), `1.11` appears to be duplicated from the row directly above (`1.11`), replacing either `1.68` (`2.80 - 1.12`) or `1.65` (Table 7). Reconciling the weighted mean (`1.157`) to Table 6 (`1.19`) would require either a nonparticipant mean near `1.153` or omission of ~600 zero-coded records from Table 6, neither of which is disclosed.
- **Total-N denominator in nonparticipant percentages (`chk-4`, `chk-5`)**: Dividing `11,403` and `2,298` by the grand total `21,364` instead of the nonparticipant row total `20,889` yields `11,403 / 21,364 = 53.375%` (`53.4%`) and `2,298 / 21,364 = 10.756%` (`10.8%`). Subtracting each from `100%` produces `46.6%` and `89.2%` and shifts `% Difference` from `-3.0` to `1.8` (Gender) and from `1.2` to `1.4` (Ethnic minority).
- **Test statistic in the Significance column (`chk-5`)**: For `[[58, 417], [2298, 18591]]`, the uncorrected Pearson chi-square statistic is `0.69248` (and Mantel-Haenszel chi-square is `0.69245`), matching the printed `0.690` to two decimals, whereas the associated `p`-value is `0.4053`. Neither `0.405` nor `0.690` crosses `alpha = 0.05`, so the qualitative inference of no demographic imbalance holds.

## Falsification Checks & Alternative Explanations

Before finalizing any verdict, alternative explanations and automated precheck artifacts were tested and ruled out:

- **Automated precheck GRIM false positives**: Automated pre-screening flagged three `grim` leads on Table 7 (`mean = 0.82, 0.83, 1.15`, `n = 5`). Inspection of the XML confirms the regex truncated `n = 5,063` at the comma (`n = 5`) and misparsed OLS regression `β (SE)` entries as sample `Mean (SD)`. Those precheck leads are false positives.
- **Missingness or zero-exclusion in aGPA**: Because Methods explicitly states that students taking zero science classes were coded as `0` rather than treated as missing (`n = 21,364` in both Table 6 and Table 8), undisclosed missingness cannot explain the `0.03265` weighted-mean discrepancy in senior-year science aGPA or the `0.285` and `0.296` discrepancies in course counts.
- **Yates or Fisher adjustment on Ethnic minority**: Neither Yates continuity correction (`p = 0.4484`), Fisher exact (`p = 0.4148`), nor Mantel-Haenszel (`p = 0.4053`) explains `0.690`.
- **Additional unmodeled minor inconsistencies**: Secondary clerical discrepancies were noted in the text outside the formal checks: Table 6 prose states `54.5 vs. 44.5%` for gender (Table 6 prints `45.5%` male); Table 7 footnote `a` and Methods refer to OLS `β (SE)` estimates as "odds ratios"; Results prose for Table 4 cites `86.5%` of graduate degrees in science (`70 / 79 = 88.6%`), `15.4%` Master's (`39 / 250 = 15.6%`), and `141` non-completers (`250 - 79 = 171`), while Table 4 `Graduate degree fields` sum to `92` (`1` missing field out of `93` degrees); Discussion prose cites `44.6%` for academic employment instead of Table 5's `48.9%`; and admissions subsample `n` varies across Methods (`5,073`), Tables 6 and 8 (`5,065`), and Table 7 (`5,063`). In Table 5, item nonresponse explains reduced denominators (`n = 101`, `90`, `123`).

## Limitations & Scope of Verdict

This audit relies solely on published aggregate statistics, tables, and prose in the canonical PMC JATS XML (`PMC2879378`). Individual-level student transcripts, OFS survey responses, and Lopatto SURE II–III raw records (Figure 1) are not publicly deposited, precluding microdata re-execution of the Table 7 regression models or Table 2–3 paired Mantel-Haenszel tests. Accordingly, this audit establishes verifiable arithmetic, denominator, row-transposition, and test-statistic reporting inconsistencies in Tables 6–8 without implying intent or invalidating the broader directional association reported in Table 7 (`beta = 0.82` to `1.65`, `p < 0.01`).
