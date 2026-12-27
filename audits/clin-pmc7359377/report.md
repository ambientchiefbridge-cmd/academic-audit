# Audit Report: Survival outcomes and independent response assessment with nivolumab plus ipilimumab versus sunitinib in patients with advanced renal cell carcinoma: 42-month follow-up of a randomized phase 3 clinical trial

- Work ID: `clin-pmc7359377`
- Track: `clinical` (trial reanalysis)
- DOI: `10.1136/jitc-2020-000891`
- PMCID: `PMC7359377`
- Journal: Journal for immunotherapy of cancer (2020; published online 2021-05-03)
- Registry: `NCT02231749` (CheckMate 214)

## Target Work & Canonical Source Anchors

- `pmc_pmc7359377` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7359377&retmode=xml` (SHA-256 recorded in the source snapshot)

The article reports updated survival, response and safety results from CheckMate 214, a randomized open-label phase 3 trial of nivolumab plus ipilimumab (NIVO+IPI) against sunitinib (SUN) in previously untreated advanced renal cell carcinoma. Randomization ran from October 16, 2014 to February 23, 2016, and the database lock was August 7, 2019, giving a minimum follow-up of 42 months. The randomized population is 1096 patients: 550 NIVO+IPI and 546 SUN in the intention-to-treat (ITT) population, split into 425 and 422 intermediate-risk or poor-risk patients and 125 and 124 favorable-risk patients. The primary endpoints are overall survival (OS), progression-free survival (PFS) and objective response rate (ORR) per independent radiology review committee (IRRC) in intermediate-risk or poor-risk patients. The registered primary outcomes on ClinicalTrials.gov are the same three measures.

The cached record contains one table (Table 1, response outcomes), six figures, and the supplementary material, of which only the file list was seen. Supplementary Table S1, Table S2 and Figure 6B were not retrieved. The article carries a correction notice that states it was updated to revise Table S1 and Figure 6B.

## Audited Claims & Verbatim Quotes

Primary efficacy in intermediate-risk or poor-risk patients, from the abstract: "Among intermediate-risk/poor-risk patients, OS (HR, 0.66; 95% CI, 0.55–0.80) and PFS (HR, 0.75; 95% CI, 0.62–0.90) benefits were observed, and ORR was higher (42.1% vs 26.3%) with NIVO+IPI versus SUN."

Table 1 prints the objective response rate as "42.1 (37.4-47.0) 26.3 (22.2-30.8) 39.1 (35.0-43.3) 32.6 (28.7-36.7) 28.8 (21.1-37.6) 54.0 (44.9-63.0)" across the six arm-by-risk columns, with best overall response rows "Complete response 10.1 1.4 10.7 2.4 12.8 5.6" and "Partial response 32.0 24.9 28.4 30.2 16.0 48.4". The denominators are printed in the column header as N=425, 422, 550, 546, 125 and 124.

The ongoing-response rows print counts with percentages: "Ongoing response in complete responders, n (%) N=43 36 (83.7) N=6 6 (100.0) N=59 51 (86.4) N=13 12 (92.3) N=16 15 (93.8) N=7 6 (85.7)" and "Ongoing response in partial responders, n (%) N=136 85 (62.5) N=105 52 (49.5) N=156 95 (60.9) N=165 82 (49.7) N=20 10 (50.0) N=60 30 (50.0)". The Results text repeats two of these: "36/43 (83.7%) responses were ongoing in patients with CR and 85/136 (62.5%) responses were ongoing in patients with partial response".

Methods on the response statistics: "ORR and the exact two-sided 95% CI were computed by Clopper–Pearson method; the two-sided p values were calculated per DerSimonian and Laird." Methods on the hazard ratios: "Stratified Cox proportional HRs and 95% CIs were calculated between treatment arms for OS and PFS (NIVO+IPI over SUN)."

Hazard ratios in the Results: "A separation in the PFS curves was evident after ~24 months (HR, 0.88; 95% CI, 0.75–1.04)" for ITT PFS; "PFS benefits were observed with SUN (HR, 1.65; 95% CI, 1.16–2.35)" for favorable-risk PFS; and "In favorable-risk patients, HR for death was 1.19 (95% CI, 0.77–1.85)" for favorable-risk OS.

Subsequent therapy: "Among all randomized patients, 51.8% (285/550) in the NIVO+IPI arm and 64.1% (350/546) in the SUN arm received subsequent systemic therapy."

## Deterministic Forensic Verification

Nine checks were sealed, and all nine reproduce. Three are contingency checks on printed counts and percentages, and six are log-scale midpoint checks on printed hazard ratios. The verdict is REPRODUCED_CLEAN, with no failing check.

Rows run and sealed, per table and check type. Table 1 has six arm-by-risk columns. Five sets of printed percentages can be checked against printed counts: complete response and partial response (counts taken from the N values in the ongoing-response rows), objective response (CR plus PR, with responder counts taken from the N values in the time-to-response row), ongoing responders, ongoing complete responders and ongoing partial responders. That is 36 printed percentages: 18 in chk-1 and 18 in chk-2. All 36 reproduce at the printed one decimal. The stable disease, progressive disease and unable-to-determine rows carry no counts, so they were not run. The category sums for those rows were not checked in this audit. Subsequent systemic therapy was sealed as chk-3 for the two all-patient percentages; the six arm-specific therapy percentages were recomputed by hand and all reproduce.

The six hazard ratios were run through the log-midpoint kernel as chk-4 to chk-9: OS and PFS in intermediate-risk or poor-risk patients, OS and PFS in ITT, and OS and PFS in favorable-risk patients. All six passed. The duration-of-response ratio given as a range (0.46 to 0.54) has no printed interval per comparison, so it was not run.

Values in this section are of three kinds. Printed values are the counts, denominators, percentages, hazard ratios and interval limits quoted above. Derived values are the recomputed percentages, sums and midpoints. No value was read off a figure image. Two rounding rules were applied: a percentage counts as reproduced if the exact value rounds to the printed value at the printed decimals, and a hazard ratio counts as reproduced if the printed value lies within the kernel's tolerance of the geometric midpoint of its interval.

The percentages that were recomputed by hand and not sealed include the Clopper–Pearson intervals for all six objective response rates. Using the printed counts (179/425, 111/422, 215/550, 178/546, 36/125 and 67/124), the exact limits are 37.38 to 46.97, 22.16 to 30.78, 34.99 to 43.31, 28.68 to 36.71, 21.05 to 37.58 and 44.85 to 63.01. Each rounds to the printed interval at one decimal. No kernel mode checks a single-rate interval, so these were not sealed. The counts used are the responder counts in the time-to-response row, which equal the CR and PR sums in every column.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The verification chain is a set of printed counts and percentages that can be recomputed from one another, and a set of printed hazard ratios whose intervals can be tested for log-scale symmetry. For the contingency checks the mechanism is simple: each printed count divided by its printed denominator gives the printed percentage, and the CR and PR counts sum to the responder count in every column. The sensitivity to rounding is small. A percentage printed to one decimal place admits a window of plus or minus 0.05 points, and at each printed denominator one integer count falls in that window. The smallest step between adjacent counts is 0.18 points (at 546 and 550 patients), so no two counts in Table 1 can be confused under the printed rounding. The largest steps are at the favorable-risk arms (0.80 and 0.81 points per patient at 125 and 124 patients).

For the hazard ratios, the midpoint on the log scale is the geometric mean of the two printed limits. The distances between each printed ratio and its geometric midpoint are 0.0033 (OS, intermediate-risk or poor-risk), 0.0030 (PFS, intermediate-risk or poor-risk), 0.0043 (OS, ITT), 0.0032 (PFS, ITT), 0.0035 (OS, favorable risk) and 0.0011 (PFS, favorable risk). Each is inside the kernel tolerance, which is the larger of 2.5 half-units of the printed decimals and 3% of the ratio, and the kernel records no asymmetry. The largest distance, 0.0043 for ITT OS, is 0.6% of the printed ratio. These checks cannot show that the intervals are Wald intervals; they show only that the printed ratios are consistent with a symmetric interval at the printed precision.

The value that would reproduce a printed p value cannot be given for the response p values, because the method is not reproducible from printed counts (see the next section). The mechanism for those p values therefore has no counterfactual value in this report.

## Falsification Checks & Alternative Explanations

Each sealed check was run with the falsification fields its verdict requires, plus an alternative-explanation field. For chk-1 and chk-2 the alternative considered was that the time-to-response N values denote a subgroup other than responders. The CR plus PR sums equal those N values in every column and reproduce the printed ORR, so that reading is supported, though the paper does not state it. For chk-3 the denominators are the randomized counts printed in the same sentence. For chk-4 to chk-9 the methods quote is the Cox sentence, and the alternative considered was a non-symmetric interval; the Methods state Cox confidence intervals, which are symmetric on the log scale.

The response p values were not sealed. The Methods say the two-sided p values were calculated per DerSimonian and Laird. For the ITT comparison of 215 of 550 with 178 of 546, a two-proportion Wald test gives p of about 0.025 (pooled, 0.0251; unpooled, 0.0247), against the printed 0.0190. The intermediate and favorable p values are consistent with those tests (both are below 0.0001 under the pooled Wald calculation). The DerSimonian and Laird pooling described in the Methods is presumably applied across the randomization strata (IMDC risk and region), and the stratum counts that it needs are not printed. The ITT p value therefore cannot be tested deterministically here, and it is recorded as inconclusive rather than as a finding.

Other items seen and not sealed:

- Progression-free counts at database lock: 48 of 125 favorable-risk NIVO+IPI patients and 67 of 124 SUN patients were progression free, and the 42-month PFS probabilities in the text are 27% and 33%. The text does not state how subsequent therapy is handled in the PFS censoring rule, so the two sets of numbers cannot be compared deterministically. Recorded as inconclusive.
- Registry time frame: the registered primary outcomes name the same three measures but state an assessment window of June 2017 (about 31 months). This report uses data to August 2019 and calls its analysis prespecified. The difference is one of follow-up window, not of measure, and it is recorded as inconclusive.
- Correction notice: the notice states that Table S1 and Figure 6B were updated. Neither is part of the printed Table 1 or the Results text checked here, and the supplementary files were not retrieved, so the correction could not be tested against the current supplement.
- Figure-based survival probabilities (for example 52% vs 39% at 42 months in intermediate-risk or poor-risk patients) were not read from the figures and were not tested.
- Investigator-assessed response (42.4% vs 29.4% ORR; 12.2% vs 1.4% CR) appears only in supplementary table S2, which was not retrieved.
- Quality-of-life hazard ratios (0.64 with intervals 0.54 to 0.77 and 0.55 to 0.74) were consistent with their midpoints by hand but were not sealed.

No text-against-table discrepancy was found. Each ORR and CR or PR value in the abstract and Results matches Table 1 at the printed precision, and the sample sizes in the text (550, 546, 425, 422, 125, 124, 1096) match the table headers.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on the basis of nine sealed checks, all of which reproduce. The scope is the printed abstract, Results, Methods paragraphs and Table 1 in the cached JATS XML. Supplementary Table S1, Table S2 and Figure 6B, and the supplementary study-flow figure, were not retrieved. Statements that depend on them are not tested.

Survival is only partly tested. The hazard ratios were checked for internal consistency with their intervals, but the underlying survival curves, the number of events, the stratified Cox model and the PFS censoring rules are not printed, so the survival estimates cannot be recomputed from data. The response analysis is tested more fully because its counts are printed.

The response p values and the progression-free comparison are recorded as inconclusive for the reasons given above. Those items do not affect the reproduction verdict for the counts and hazard ratios that were sealed, but a reader who relies on the response significance levels should treat them as unverified here.

The verdict does not address whether the trial design, the choice of endpoints, the post hoc subgroup analyses or the safety reporting are appropriate, and it makes no claim about the clinical meaning of the results.
