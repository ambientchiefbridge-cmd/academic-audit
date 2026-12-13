# Audit Report: Developing a Test of Scientific Literacy Skills (TOSLS): measuring undergraduates' evaluation of scientific information and arguments

- Work ID: `educ-pmc3516792`
- Track: `education-policy`
- DOI: `10.1187/cbe.12-03-0026`
- PMCID: `PMC3516792`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

This audit examines Gormally, Brickman, and Lutz (2012), *Developing a Test of Scientific Literacy Skills (TOSLS): Measuring Undergraduates' Evaluation of Scientific Information and Arguments*, published in *CBE—Life Sciences Education* (Vol. 11, Issue 4, pp. 364–377). The canonical primary source is the PubMed Central JATS XML snapshot (`pmc_pmc3516792`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3516792&retmode=xml` (SHA-256: `824ad66c9f08711062463bfe1a9855218cd02369950b3325d33470718fc04ad1`).

The paper develops and validates a 28-item multiple-choice instrument across nine scientific literacy skills. Validation data include a national faculty survey ($n = 188$, with $n = 167$ teaching general education courses), external biology educator evaluations ($n = 18$), student cognitive interviews ($n = 16$), and Fall 2011 pre- and postsemester testing across five undergraduate biology courses at three institutions: project-based nonmajors ($n = 290$), traditional nonmajors ($n = 296$), and biology majors ($n = 544$) at a public research university; environmental biology nonmajors at a private research university ($n = 50$); and nonmajors at a midsized state college ($n = 80$). Peer-review metadata record receipt on 2012-03-14 and acceptance on 2012-07-19 (127-day turnaround), handled by Monitoring Editor Elisa Stone.

## Audited Claims & Verbatim Quotes

All numerical claims audited in `proof.json` were anchored verbatim against `pmc_pmc3516792`:

- **Table 6 (Midsized state college male share, $n = 80$)**:
  > "Midsized state college nonmajors n 290 296 544 50 80 Male (% of sample) 38.3 26.4 40.1 32 28.78% GPA 3.49 (0.472) 3.53 (0.415) 3.27 (0.452) 3.62 (0.42) Not reported Major (% of sample) Social"
- **Table 5 & Table 4 (Biology experts score, $n = 18$, 28 items)**:
  > "Biology experts N/A 91.43 (0.98) N/A N/A N/A"
  > "Table 4. Summary of expert responses to the three queries about the 28 TOSLS questions Agreement of experts ( n = 18) ... Number of questions ( n = 28)"
  > "education, external to the project, were recruited by email to evaluate the assessment during Summer 2011 ( n = 18)."
  > "The instrument consists of 28 multiple-choice questions that are contextualized around real-world problems"
- **ANCOVA across public research university classes ($N = 1,130$)**:
  > "Results from the ANCOVA yielded a significant main effect for class ( F = 11.380, p < 0.001)."
- **Table 5 paired $t$-tests and internal consistency**:
  > "Project-based nonmajors at public research university 61.71 (1.05) 70.76 (0.96) 10.51* 0.83 0.734 0.758 Traditional nonmajors at public research university 58.33 (0.99) 65.45 (0.92) 9.65* 0.48 0.718 0.713 Private research university 84.63 (1.30) 84.95 (1.34) 0.32 0.03 0.581 0.632 Midsized state college 44.29 (1.70) 42.50 (1.56) 1.22 0.12 N/A N/A Biology majors at public research university 61.72 (0.71) 67.13 (0.75) 7.65* 0.33 0.682 0.761"
- **Text reliability claim vs. Table 5**:
  > "The internal reliability of the TOSLS was 0.731and 0.748 on the pretest and posttest, respectively ( Table 5 )."

## Deterministic Forensic Verification

Twelve deterministic kernel checks were executed against `pmc_pmc3516792`. Ten checks reproduced cleanly:

1. **NHST Recomputations (`nhst`, 6 checks, `REPRODUCED_CLEAN`)**: The ANCOVA test $F(2, 1126) = 11.380$ for $N = 290 + 296 + 544 = 1,130$ yields $p = 1.279 \times 10^{-5} < 0.001$. All five paired $t$-tests in Table 5 match their reported significance designations: project-based $t(289) = 10.51$ ($p < 10^{-15}$), traditional $t(295) = 9.65$ ($p < 10^{-15}$), biology majors $t(543) = 7.65$ ($p = 9.24 \times 10^{-14}$), private research university $t(49) = 0.32$ ($p = 0.7503$), and midsized state college $t(79) = 1.22$ ($p = 0.2261$).
2. **Evidential Fragility (`evidential_fragility`, `p_curve`, `REPRODUCED_CLEAN`)**: Across the four significant focal tests ($F = 11.380$, $t = 10.51$, $t = 9.65$, $t = 7.65$), Simonsohn $p$-curve shows strong right-skew ($p < 0.0001$), zero left-skew ($p = 1.0$), and zero 33%-power inadequacy ($p = 1.0$).
3. **Psychometric Bounds, Review Timeline, and LLM Residue (3 checks, `REPRODUCED_CLEAN`)**: Reported KR-20 coefficients ($0.581$ to $0.761$ across 28 items) lie strictly within $[0, 1]$, the JATS editorial timeline spans 127 days without inversion, and full-text screening shows zero LLM boilerplate hits.

Two GRIM granularity checks confirmed arithmetic impossibilities (`ARITHMETIC_IMPOSSIBILITY`):

4. **Table 6 Midsized State College Male Percentage (`chk_grim_table6_midsized_male`)**: For $n = 80$, any integer count of male students $k$ produces a proportion $k/80$ that is an exact multiple of $0.0125$ ($1.25\%$). The nearest feasible values to `0.2878` (`28.78%`) are `0.2750` ($22/80$), `0.2875` ($23/80$), and `0.3000` ($24/80$), leaving a gap of $0.0003$ ($0.03$ percentage points).
5. **Table 5 Biology Experts Mean Score (`chk_grim_table5_experts_score`)**: For $n = 18$ experts answering 28 binary-scored items (`effective_denominator = 504`), the nearest feasible proportions to `0.9143` (`91.43%`) are `0.912698` ($460/504 = 91.27\%$) and `0.914683` ($461/504 = 91.47\%$), leaving a minimum gap of $0.000383$ ($0.0383$ percentage points).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 6, the midsized state college column uses $n = 80$ as the denominator across major categories (`12/80 = 15%`, `3/80 = 3.75% -> 3.8`, `17/80 = 21.25% -> 21.3`, `10/80 = 12.5%`, `14/80 = 17.5%`, `5/80 = 6.25%`), which sums to $80.15\%$ ($64/80$ with reported majors). Thus, `28.78%` likely reflects a transcription error from `28.75%` ($23/80$) or an undisclosed subgroup denominator with truncation (`19/66 = 28.7878%`, which truncates rather than rounds to `28.78%`).

In Table 5, `91.43%` equals the reduced fraction $32/35 = 0.9142857$. Because $28 = 4 \times 7$, a 28-item test can only produce denominator $35$ when total item responses are divisible by $5$, such as $n = 15$ experts ($384/420 = 91.43\%$) or $490$ answered item slots ($448/490 = 91.43\%$). Pre-rounding each expert's 28-item percentage to two decimals shifts any individual score by at most $0.0043$ percentage points, which cannot bridge the $0.0383$-point gap at $n = 18$.

Beyond the GRIM checks, Table 5 exhibits two secondary numeric discrepancies documented for completeness. First, for project-based nonmajors ($n = 290$), the text defines Cohen's $d = t \sqrt{2(1 - r)/n}$. From the reported means ($61.71$ pre, $70.76$ post), SEs ($1.05$, $0.96$), and paired $t = 10.51$, the exact pre-post correlation is uniquely determined as $r = (1.05^2 + 0.96^2 - (9.05/10.51)^2) / (2 \times 1.05 \times 0.96) = 0.6362$. Substituting $r = 0.6362$ and $n = 290$ gives $d = 0.5264$ (and pooled-SD $d = 9.05 / 17.13 = 0.5283$), whereas Table 5 reports $d = 0.83$, crossing Cohen's $0.80$ large-effect threshold described in the text. Reproducing $d = 0.83$ from $t = 10.51$ at $n = 290$ would require $r = 0.0957$, or $n = 116.7$ at $r = 0.6362$. Second, the Statistical Characterization text cites Table 5 for KR-20 reliabilities of `0.731` and `0.748`, whereas Table 5 reports `0.718` and `0.713` for traditional nonmajors and `0.734` and `0.758` for project-based nonmajors.

## Falsification Checks & Alternative Explanations

Every apparent anomaly across Tables 4–6 was tested against benign explanations before classification:

- **Public research university majors ($n = 544$, Table 6)**: Individual percentages (`0.3%`, `0.8%`) fail GRIM for $n = 544$ and sum to $89.7\%$. However, dividing counts summing to $543$ by a total enrollment denominator of $N = 606$ ($543/606 = 89.6\%$) reproduces every single percentage in that column (`21/606 = 3.5%`, `7/606 = 1.2%`, `473/606 = 78.1%`, `2/606 = 0.3%`, `5/606 = 0.8%`, `1/606 = 0.2%`, `6/606 = 1.0%`, `28/606 = 4.6%`). Because an enrollment-vs-completer denominator difference explains all eight cells simultaneously, Table 6 majors was not classified as a confirmed error.
- **Traditional nonmajors posttest ($65.45\%$, $n = 296$) and Private research university ($84.63\%$/$84.95\%$, $n = 50$)**: Although $65.45\%$ fails GRIM at $n = 296$ by $0.006$ percentage points, dropping a single student ($n = 295$) makes $65.45\%$ feasible. Similarly, at the private research university, $84.63\%$ is feasible at $n = 46$ ($1090/1288$) and $84.95\%$ at $n = 47$ (though no single $n \le 50$ fits both). Because modest undisclosed pre-vs-post attrition can explain those means, they were excluded from `proof.json` defect claims.
- **Project-based nonmajors Table 6 ($n = 290$)**: Values `29.6`, `12.0`, and `6.5` match floor truncation of $86/290 = 29.655\%$, $35/290 = 12.069\%$, and $19/290 = 6.552\%$, so they were treated as benign truncation.
- **Midsized state college male share (`28.78%`, $n = 80$)**: No integer $m \le 80$ yields $0.2878$ under standard rounding, and the same column demonstrates both half-up rounding (`3.75% -> 3.8`, `21.25% -> 21.3`) and denominator $80$ (`5/80 = 6.25`), ruling out standard rounding or weighting artifacts.

## Limitations & Scope of Verdict

This audit is restricted to the open-access JATS XML text and embedded Tables 1–6 in `PMC3516792`. Raw student-level item response files, the Supplemental Material PDF (`supp_11.4.364_CombinedSupMats.pdf`, containing the full 28-item test and faculty survey), and exact pre-post correlation matrices were not bundled in the canonical XML snapshot. Consequently, the audit cannot determine whether the `28.78%` male share and `91.43%` expert score stem from typographical slips, unstated partial-response denominators, or scoring exclusions, nor can it inspect the source of the `d = 0.83` calculation beyond algebraic bounds. Consistent with neutral evidentiary reporting, these findings document exact mathematical discrepancies between reported summary figures and their stated sample parameters without inferring intent.
