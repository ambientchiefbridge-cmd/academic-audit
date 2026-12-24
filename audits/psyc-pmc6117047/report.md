# Audit Report: 'We pledge to improve the health of our entire community': Improving health worker motivation and performance in Bihar, India through teamwork, recognition, and non-financial incentives.

- Work ID: `psyc-pmc6117047`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0203265`
- PMCID: `PMC6117047`
- Journal: PLoS ONE (2018)

## Target Work & Canonical Source Anchors

This audit covers a 2018 PLoS ONE article on a teamwork, recognition and non-financial incentive intervention for frontline health workers (FLHWs: ASHAs and AWWs) and their ANM supervisors in Begusarai district, Bihar. The study is a follow-on to a cluster randomized trial: 76 health subcenters were randomly assigned to 38 intervention and 38 control subcenters, and the authors then interviewed all FLHWs and supervisors in those subcenters.

The canonical source is the PMC JATS XML, `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6117047&retmode=xml`, SHA-256 `8d10074a5c768d23acc24f73cfc5591534ceedc0fce7904d331e8f958ac3112f`. The article has four tables (Table 1 service delivery targets; Table 2 sample characteristics; Table 3 FLHW outcomes; Table 4 supervisor outcomes) and four figures in the main text. The PMC S3 manifest lists four supplementary files, none of which were opened in this audit. The ClinicalTrials.gov record for the parent trial (NCT03561012) is cached, but this follow-on study is not the registered trial.

The text reports a census total of 885 ASHAs and AWWs and 98 ANMs. Precheck found no retraction notice and no prior-scrutiny notice for this article. Precheck also reported `nhst_scanned=0`, so the test statistics were read directly from the tables rather than from the automated scan. The tables hold counts, percentages, p-values and means, so the paper was not released at the precheck step.

## Audited Claims & Verbatim Quotes

Claim 1, Table 3 header: "Intervention (N = 428) Control (N = 475)". The control arm N of 475 is the subject of chk-1.

Claim 2, census paragraph: "with all of the ASHAs and AWWs (n = 885) and ANMs (n = 98) across all 76 HSCs". This is the reference total for chk-1.

Claim 3, Table 2 header: "FLHW Supervisor Intervention (N = 428) Control (N = 457)". Table 2 prints 457 for the control FLHW arm.

Claim 4, Table 2 caste rows: "Caste General Caste including others 156 36.5 150 32.8 0.004" (chk-4 and chk-5).

Claim 5, Table 2 age row: "≥ 31 yrs and ≤ 40 yrs 260 60.8 243 53.2" (chk-2).

Claim 6, Table 2 marital row: "Marital status Married 399 93.2 423 92.6 0.585" (chk-6).

Claim 7, Table 2 supervisor length row: "29 55.8 25 54.4" (chk-8).

Claim 8, Methods: "We used chi-square and Fisher’s exact test to assess differences in socio-demographic characteristics between treatment and control groups". This sentence is the test description used for every p-value check.

All quotes were extracted with `desk.py quote` against the cached JATS XML. The article is CC BY licensed, and the quotes are short.

## Deterministic Forensic Verification

Rows run: 13 sealed checks (1 flow count check and 12 contingency checks on Table 2 and the census). Rows sealed: 13. Of these, 7 are finding checks (chk-1, 2, 4, 5, 6, 7, 8) and 6 reproduce cleanly (chk-3, 9, 10, 11, 12, 13).

Printed versus recomputed values, with the kernel output that sealed each check:

- Table 3 control arm N: printed 475. The census total of 885 minus intervention N 428 gives 457, the value printed in Table 2. The printed arms sum to 903, which is 18 above 885. Kernel: CLAIM_CONSISTENCY_MISMATCH (flow).
- FLHW age, 60.8 percent for 260 of 428: exact 60.748, which rounds to 60.7. The printed value is 0.052 above the exact value, beyond the ±0.05 tolerance of one decimal place. No integer denominator reproduces 60.8. Kernel: CONTINGENCY_MARGIN_IMPOSSIBILITY (chk-2).
- FLHW caste, 36.5 percent for 156 of 428: exact 36.449, which rounds to 36.4. The printed value is 0.051 above the exact value. Kernel: CONTINGENCY_MARGIN_IMPOSSIBILITY (chk-4).
- FLHW caste p = 0.004: uncorrected Pearson chi-square on the 2 × 3 counts gives p = 0.2015. Kernel: DECISION_P_MISMATCH (chk-5). The printed value is significant at 0.05; the recomputed value is not.
- FLHW marital p = 0.585: uncorrected chi-square gives 0.7010, Yates-corrected 0.8001, and Fisher exact 0.7939. Kernel: CONTINGENCY_MARGIN_IMPOSSIBILITY (chk-6).
- Supervisor marital, 3.9 percent for 2 of 52: exact 3.846, which rounds to 3.8. The printed value is 0.054 above the exact value. Kernel: CONTINGENCY_MARGIN_IMPOSSIBILITY (chk-7).
- Supervisor length of service, 54.4 percent for 25 of 46: exact 54.348, which rounds to 54.3. The printed value is 0.052 above the exact value. No integer denominator reproduces 54.4. Kernel: CONTINGENCY_MARGIN_IMPOSSIBILITY (chk-8).

Reproduced checks (kernel verdict REPRODUCED_CLEAN): FLHW age p = 0.061 (recomputed 0.0612, chk-3); FLHW education p = 0.412 (0.4123, chk-9); FLHW length of service p = 0.012 (0.0125, chk-10); FLHW cadre p = 0.655 (0.6546, uncorrected chi-square, chk-11); supervisor caste Fisher p = 0.837 (0.8366, chk-12); supervisor marital Fisher p = 0.248 (0.2478, chk-13).

Count rows (hand-added, not substantive): every count row in Table 2 sums to its arm total. FLHW blocks: 428 and 457 for cadre, age, education, caste, marital and length of service. Supervisor blocks: 52 and 46. Table 4 supervisor Ns (52 and 46) match Table 2 and the census of 98.

Not sealed, with reasons. (a) Supervisor age (p = 0.951), education (p = 0.318) and length of service (p = 0.902) are labelled Fisher exact on 3 × 2 tables. The kernel computes Fisher only for 2 × 2 tables. The uncorrected chi-square values (0.944, 0.310, 0.854) are a different test, so no check was sealed. A separate exact enumeration of the 3 × 2 tables gives 0.951, 0.318 and 0.902 (derived), which match the printed values. (b) The Table 3 and Table 4 p-values depend on a Student's t test whose pooled SD and cluster handling are not printed. A hand approximation from the Teamwork CIs (z of about 11) is consistent with its printed p < 0.0001; the other rows were not checked, and the approximation is not deterministic, so nothing was sealed. (c) Table 1 lists targets, not results. (d) In Table 3, the intervention mean for frequency of meetings attended is 9.66 with an interval of 9.63 to 9.82. A symmetric t interval would be centered on 9.725 (derived), so one of the three values appears inconsistent. No kernel check tests the midpoint of an interval for a mean without a printed SE, so this is reported as an open observation.

Sibling-split and weighted-mean rules do not apply: no weighted means or covariate-adjusted means are printed in these tables.

Near or failing rows: the four percentage misses (chk-2, 4, 7, 8) sit 0.051 to 0.054 from the exact value, at the tolerance boundary. The FLHW age p of 0.061 is close to 0.05 but reproduces. The two p-value misses (chk-5, chk-6) are not near their printed values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 3 control N. If the control arm is 457, as the census and Table 2 both imply, the printed arms of Table 3 would sum to 885, matching the census. The 18-person gap is 3.8 percent of 475 (18 / 475 = 0.0379). The paper does not state how the Table 3 outcome analysis sample was formed, so the effect of 18 respondents on the Table 3 means and p-values cannot be bounded. The SDs are not printed, so no sensitivity to the means is computed.

Percentage misses. Each flagged percentage sits 0.051 to 0.054 from its exact value. Alternative denominators: 427 reproduces 36.5 for the caste cell (156 / 427 = 36.53), and 51 reproduces 3.9 for the supervisor marital cell (2 / 51 = 3.92). Both are incompatible with the printed row totals, since the printed caste cells sum to 428 and the printed supervisor cells sum to 52. No integer denominator reproduces 60.8 or 54.4.

Caste p-value. The printed p = 0.004 would be significant at 0.05. The recomputed uncorrected chi-square gives 0.201, so the significance decision changes. The text describes the FLHW caste differences as "relatively small", but it also says "there were a few significant demographic differences in the two groups of FLHWs" and names caste as one of them. The recomputed p-value does not support that statement for caste.

Headline impact. The Table 2 p-values and percentages describe sample characteristics. The efficacy claims rest on Table 3 and Table 4, which are not recomputable from the printed values. The headline impact is therefore recorded as unclear, pending a reviewer who can confirm the Table 3 control N.

## Falsification Checks & Alternative Explanations

Table footnotes. The JATS XML contains no table footnote elements for Table 2 or Table 3. This is recorded as checked.

Which test was used. The Methods say only that chi-square and Fisher exact tests were used. The Table 2 column headers are more specific: "Chi 2 P Value" for FLHWs and "Fisher exact P Value" for supervisors. The caste and marital rows for FLHWs therefore fall under a chi-square test. For each 2 × 2 row the kernel computed uncorrected chi-square, Yates-corrected chi-square and two-sided Fisher exact. For the caste row, the printed p = 0.004 is not reproduced by any tested test on the full 2 × 3 table (uncorrected 0.201). Collapsing to 2 × 2 by pairing the caste categories gives: general against backward caste, 0.133 uncorrected, 0.153 Yates, 0.138 Fisher; general against all others, 0.257, 0.288, 0.259; backward against all others, 0.076, 0.088, 0.081. None reproduces 0.004. For the marital row, none of the three 2 × 2 tests gives 0.585. The cadre row reproduces only under the uncorrected chi-square (0.6546), not Yates (0.7040), so the uncorrected test is treated as the printed one for that row.

Model adjustment. No adjustment for clustering by subcenter or for covariates is described for Table 2. The recomputations therefore use the independent-observation tests the Methods describe. A different model could give a different p-value, but the paper does not state one, so no alternative model was run.

Table 3 control N. Three explanations were checked. (1) The Methods describe a census of all FLHWs and do not describe a separate outcome sample, so no analysis subset is documented. (2) No extra 18 FLHWs outside the census are described. (3) The printed 457 and 475 differ by a transposition of the tens and units digits. The printed data cannot establish which value is correct. The transposition is the simplest explanation, but it is not confirmed by the paper.

Missing data. The census sentence says all FLHWs and supervisors in the 76 subcenters were interviewed. No missing-data footnote is printed. The recomputations use the printed counts as given.

## Limitations & Scope of Verdict

The verdict covers the main-text Tables 1 to 4, the census paragraph, and the Methods test description. The four supplementary files, the four figures and the registration were not examined. Table 3 and Table 4 p-values cannot be recomputed from the printed values, so the outcome results are outside the scope of the verdict. Three supervisor Fisher p-values on 3 × 2 tables are not computed by the kernel; they reproduce by separate enumeration and are not sealed.

The verdict is FINDING_CONFIRMED at severity tier 2 (table arithmetic). Each finding is provisional. The 18-person Table 3 control-N discrepancy and the two p-value mismatches are not resolved by any alternative tested here. The four percentage misses are within 0.054 of the exact value and do not change any printed count. The headline impact is recorded as unclear, because the audit cannot establish from the printed values which control N the outcome analyses used. This audit does not state why the printed values differ from the recomputed ones.
