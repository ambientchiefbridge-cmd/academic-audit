# Audit Report: Reproducible Research Practices and Transparency across the Biomedical Literature.

- Work ID: `clin-pmc4699702`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pbio.1002333`
- PMCID: `PMC4699702`
- Journal: PLoS biology

## Target Work & Canonical Source Anchors

- `pmc_pmc4699702` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4699702&retmode=xml` (SHA-256: `8b8fcb547645b21dc02fc002094026680a2cfb965d0d34cc5007df9423bf43df`)
- `pmc_s005_sas_code` (`oa_pdf`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC4699702.1/pbio.1002333.s005.pdf` (SHA-256: `9f5272359e02509b4b8d018f8ed1969fb73d880c23743264cb0cdfaf9b4d6b4c`)

Iqbal et al. (2016) conducted a cross-sectional meta-research survey of reproducibility and transparency indicators across a random sample of biomedical articles published between 2000 and 2014. Starting from 750 randomly generated PubMed identifiers (PMIDs 10,000,000 to 25,000,000), the authors screened 742 PMIDs to obtain 500 eligible English-language articles (242 excluded: 54 unassigned, 100 pre-2000, 35 non-English, and 53 both non-English and pre-2000), and excluded 59 articles outside biomedicine, leaving 441 biomedical articles (211 in clinical medicine journals and 230 in other biomedical fields). Among these 441 articles, 304 contained empirical data, 268 remained after excluding case reports/series for protocol and data-sharing assessments, and 259 remained after excluding systematic reviews, meta-analyses, and cost-effectiveness analyses for replication and citation tracking. The JATS editorial record logs receipt on 2015-10-13, acceptance on 2015-11-19 (a 37-day review turnaround), and publication on 2016-01-04 under academic editor David L. Vaux. No ClinicalTrials.gov NCT identifiers are associated with the study itself.

## Audited Claims & Verbatim Quotes

In Materials and Methods (`sec015`), the authors report testing whether the 500 sampled articles matched the overall 2000-2014 PubMed English-article publication-year distribution:

> "overall distribution of PMID numbers by year for English articles. The sample was found to be representative of the overall distribution (χ2 (df = 14), p > 0.05). This sample size was chosen because given 500 articles and assuming"

In the official supplementary analysis script (`S1 SAS Code`, `pbio.1002333.s005.pdf`, pp. 18-19, lines 951-980), the authors specify the exact annual counts and expected PubMed percentages for that test:

> "DATA a; 952 INPUT year count expect; 953 CARDS;"
> "TABLES year / NOCUM CHISQ TESTP=(4.4050748 4.5316944 4.6830884"

In Results (`sec002`, "Reporting of Conflicts of Interest"), the text summarizes conflict-of-interest declarations across all 441 articles as follows:

> "articles had no conflict of interest statement (305 [69.2%]). Of the remaining, 110 (24.9%) did not report any conflicts of interest and 26 (5.9%) reported conflicts of interest. For the 15 randomized controlled trials, eight"

In `S1 SAS Code` (p. 4, lines 211-214), the format mapping for `Conflicts` defines code `1` as conflicts present and code `2` as no conflicts:

> "211 VALUE Conflictsf 0=\"No Statement\" 212 1=\"Statement Exists, Conflicts 213 Present\" 214 2=\"Statement Exists, No Conflicts\""

By contrast, Table 2 (`pbio.1002333.t002`) reverses those two row labels relative to the numeric counts (`15` + `11` = `26` [5.9%] vs. `58` + `52` = `110` [24.9%]):

> "Article, Data Excluded 1 (0.9) 2 (1.3) At Least One Citing Article, Data Included 8 (7.3) 8 (5.4) Statement of Conflict n = 211 n = 230 0.2397 No Statement 138 (65.4) 167 (72.6) Statement, No Conflict Exists 15"
> "(7.1) 11 (4.8) Statement, Conflict Exists 58 (27.5) 52 (22.6) PMCID n = 211 n = 230 0.0025 Articles with PMCID 28 (13.3) 57 (24.8)"

Additional Table 2 blocks verified verbatim include Funding (`142/211` [67.3%], `9/211` [4.3%], `17/211` [8.1%], `13/211` [6.2%], `12/211` [5.7%], `18/211` [8.5%] vs. `86/230` [37.4%], `3/230` [1.3%], `69/230` [30.0%], `6/230` [2.6%], `16/230` [7.0%], `50/230` [21.7%]; p < 0.0001) and Replication of Index Study (`105/110` [95.4%], `5/110` [4.6%] vs. `146/149` [98.0%], `3/149` [2.0%]; p = 0.2903).

## Deterministic Forensic Verification

Seven deterministic checks were executed against the canonical JATS XML and `S1 SAS Code` PDF:

1. **`chk_methods_year_gof_nhst` (`nhst` -> `DECISION_P_MISMATCH`)**: Extracting the 15 annual observed counts (`[19, 30, 36, 30, 31, 37, 34, 23, 32, 31, 27, 49, 55, 34, 32]`, sum = `500`) and expected PubMed percentages (`TESTP` summing to `100.0000%`, matching `expect` summing to `500.0000`) from `S1 SAS Code` lines 955-977 gives a one-way Pearson goodness-of-fit statistic of `chi2 = 29.606642` (`df = 14`). Recomputing the exact upper-tail probability in `verify_nhst` yields `p = 0.008642` (`p < 0.01`), directly flipping the paper's `p > 0.05` representativeness claim (`abs_p_delta = 0.041358`).
2. **`chk_table2_funding_contingency` (`contingency` -> `REPRODUCED_CLEAN`)**: All six Funding rows sum exactly to `211` and `230` (`441` total), all 12 reported percentages match exact 1-decimal rounding, and Pearson `chi2 = 65.7088` (`p < 0.0001`) matches the reported `<0.0001`.
3. **`chk_table2_replication_citing_contingency` (`contingency` -> `REPRODUCED_CLEAN`)**: For `[[105, 146], [5, 3]]`, columns sum to `110` and `149`, and the two-sided Fisher exact test gives `p = 0.290299`, matching `0.2903`.
4. **`chk_table2_pmcid_contingency` (`contingency` -> `REPRODUCED_CLEAN`)**: For `[[28, 57], [183, 173]]`, `28/211 = 13.3%`, `57/230 = 24.8%`, and two-sided Fisher exact `p = 0.002454` rounds to `0.0025`.
5. **`chk_table2_coi_contingency` (`contingency` -> `REPRODUCED_CLEAN` on numeric margins)**: For `[[138, 167], [15, 11], [58, 52]]`, column totals (`211`, `230`) and all six percentages (`65.4%`, `72.6%`, `7.1%`, `4.8%`, `27.5%`, `22.6%`) conserve arithmetic, and Monte Carlo Fisher-Freeman-Halton simulation (`200,000` draws) yields `p = 0.23928` (reported `0.2397`). However, cross-checking the row labels against Results (`110 [24.9%]` no conflicts; `26 [5.9%]` conflicts), Discussion (`only 5.9%`), `S1 SAS Code` (`Conflictsf`), and the `S1 Dataset` (`pbio.1002333.s001.sas7bdat`) confirms that the two non-missing rows in Table 2 are inverted.
6. **`chk_editorial_timeline` (`editorial_and_cartel_forensics` -> `REPRODUCED_CLEAN`)**: Receipt (`2015-10-13`) to acceptance (`2015-11-19`) is 37 days, with publication on `2016-01-04`.
7. **`chk_llm_residue` (`llm_and_reference_forensics` -> `REPRODUCED_CLEAN`)**: Automated scan of the 2016 XML returned zero conversational AI residue hits.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Methods representativeness test, the observed sample deviates noticeably from expected PubMed annual counts in several years, including 2002 (`36` vs. `23.42`, chi-square contribution `6.76`), 2010 (`27` vs. `40.44`, contribution `4.46`), and 2013 (`34` vs. `49.62`, contribution `4.92`), producing `chi2 = 29.6066` (`p = 0.008642`). To obtain `p > 0.05` at `df = 14`, the Pearson statistic would have had to remain below the critical value `23.6848`. Two simple analytical mis-specifications reproduce a `p > 0.05` result from the exact same `DATA a` table: treating `count` (`n = 500`) and `expect` (`n = 500`) as two independent groups in a 2x15 contingency table yields `chi2 = 14.9194` (`df = 14`, `p = 0.383688`), and omitting the `WEIGHT count;` statement in SAS `PROC FREQ` evaluates `n = 15` (`chi2 = 1.0223`, `p = 0.999999`).

For Table 2's `Statement of Conflict` block, SAS `PROC FREQ` orders formatted levels by their underlying numeric codes (`0 = No Statement`, `1 = Conflicts Present`, `2 = No Conflicts`). When transcribing the `3 x 2` frequency table into Table 2, the numeric counts for codes `1` (`15` Clinical Medicine, `11` Other; total `26`, `5.9%`) and `2` (`58` Clinical Medicine, `52` Other; total `110`, `24.9%`) remained in `0, 1, 2` row order while the labels `Statement, No Conflict Exists` and `Statement, Conflict Exists` were transposed.

## Falsification Checks & Alternative Explanations

Every plausible benign explanation for `chk_methods_year_gof_nhst` was tested and excluded:

- **Alternative test statistic or rounding**: Computing the likelihood-ratio G-test on the same 15 counts yields `G2 = 29.7630` (`df = 14`, `p = 0.008226 < 0.01`). Using exact `expect / 500` proportions instead of the 7-decimal `TESTP` percentages changes `chi2` by less than `0.0001` (`29.606642`, `p = 0.008642`).
- **Tailedness and covariates**: One-way Pearson chi-square goodness-of-fit (`Pr > ChiSq`) is inherently upper-tail with no covariate adjustment, continuity correction, or two-tailed variant.
- **Unweighted vs. weighted SAS specification**: Omitting `WEIGHT count` produces `p = 0.999999`, but `S1 SAS Code` explicitly includes `WEIGHT count;` on line 978, and `S1 Protocol` (`pbio.1002333.s004.pdf`, p. 2) repeats the same `p > 0.05` statement.
- **Table 1/2 minor rounding adjustments**: Across Table 1 and Table 2, `85/441` (`19.27%` reported as `19.2%`), `12/304` (`3.95%` reported as `4.0%`), `60/110` (`54.55%` reported as `54.6%`), and `105/110` vs. `5/110` (`95.45%` and `4.55%` reported as `95.4%` and `4.6%`) reflect minor column-sum rounding to 100.0% rather than arithmetic errors.

## Limitations & Scope of Verdict

This audit verified the published JATS XML (`PMC4699702`), supplementary SAS code (`pbio.1002333.s005.pdf`), supplementary protocol (`pbio.1002333.s004.pdf`), and the intact first 449 of 501 records in the supplementary SAS binary (`pbio.1002333.s001.sas7bdat`, which truncates at 917,504 bytes on page 5 before the highest PMIDs in 2013-2014). Independent verification of `400` `Medfield = 1` records in `s001.sas7bdat` confirms the `Conflicts` coding (`0`: 287, `1`: 20, `2`: 93) and exact RCT counts (`8` no conflicts, `4` no statement, `3` conflicts present), while the remaining 41 `Medfield = 1` records reside in the truncated tail of the S1 binary. Individual article coding judgments across the 441 sampled papers were not re-adjudicated from external full texts. The confirmed statistical discrepancy is confined to the Methods sampling-representativeness goodness-of-fit p-value (`chi2 = 29.61`, `df = 14`, `p = 0.0086` vs. reported `p > 0.05`) alongside the Table 2 conflict-of-interest row-label inversion, while all remaining Table 2 contingency calculations and editorial metadata reproduce cleanly.
