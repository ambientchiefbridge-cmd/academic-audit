# Audit Report: Peer-assisted learning after onsite, low-dose, high-frequency training and practice on simulators to prevent and treat postpartum hemorrhage and neonatal asphyxia: A pragmatic trial in 12 districts in Uganda.

- Work ID: `clin-pmc6296740`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0207909`
- PMCID: `PMC6296740`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6296740` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6296740&retmode=xml` (SHA-256: `910bd63153dcb2a20205921d11f3b9c956f4a347f999601449872e5703560b70`)
- `ctgov_nct03254628` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03254628` (SHA-256: `bf5a7d6f457e307db1c4a7fe4c22f3d3f39c7167a5b7cf9a3e7fe2a4113935b3`)

The paper reports a pragmatic cluster-randomized trial in 12 Ugandan districts, run from January 2014 to October 2015 at public facilities. Districts were assigned to three arms: a full intervention, a partial intervention and a comparison arm. All arms received facility-based team training in postpartum hemorrhage (BAB module) and newborn resuscitation (HBB module), followed by simulator practice. The two intervention arms also had a Clinical Mentor per facility to lead weekly practice sessions, and the full arm additionally received reminder telephone calls. The primary outcome is the proportion of vaginal births with a uterotonic given in the correct dose within one minute, measured by direct clinical observation at baseline, midline and endline.

The ClinicalTrials.gov record lists the study as interventional, randomized and completed, with a start date of 2014-11-14, a primary completion date of 2016-12-31 and a first submission date of 2017-07-20. The paper states that registration occurred after the study concluded. The registry enrollment count of 3,440 (actual) is not directly comparable to the birth and observation counts in the paper, which are reported in different units.

Supplementary tables S1 and S2 are cited in the Results and listed as DOCX files in the JATS record, but they were not present in the cached source and were not examined. Figures 1 to 7 were not used as a source of numbers; no value in this report was read off a figure image.

## Audited Claims & Verbatim Quotes

The primary inferential claims are the adjusted odds ratios in Table 2 for the uterotonic outcome. The Table 2 comparison and partial-intervention rows read, verbatim: "Comparison 3.8 (1.7, 8.6) .001 10.1 (4.5, 22.6) < .001 Partial Intervention 2.2 (1.0, 4.5) .039 3.1 (1.6, 5.9) .001". The full-intervention rows read: "Full Intervention 6.4 (2.5, 16.4) < .001 14.5 (6.1, 34.5) < .001". The methods state that the models were fitted as "a population-averaged generalized linear model estimated using generalized estimating equations (GEE) with a binomial distribution, logit link and exchangeable correlation structure".

The Results report the full-group uptake as "6% (CI 1%‒10%) at baseline, 31% (CI 23%‒39%) at midline, and 47% (CI 41%‒54%) at endline". The Abstract reports the same full-group outcome as "8% (CI 4%‒12%)" and "50% (CI 42%‒59%)". The Abstract also gives the control group baseline as "11% (5%‒7%)".

## Deterministic Forensic Verification

Six kernel checks were run with the `table_ratio_and_subgroup` check type in its `log_ratio_ci_midpoint` mode, one per primary-outcome row of Table 2 (comparison, partial and full arms at midline and endline). Each check binds the printed odds ratio, lower and upper 95% limits, and p-value to the table cell, and tests whether the printed ratio equals the geometric midpoint of the printed limits and whether the printed p-value follows from the implied standard error. All six returned REPRODUCED_CLEAN and were sealed. A seventh check (`regression_consistency`, interval containment) tests the control-group baseline in the Abstract, printed as 11% (5%‒7%). The estimate lies outside its own interval, and the check is sealed as a finding.

The remaining twelve Table 2 odds ratios (mother-care and newborn-care composites) were run through the same kernel and pass; they were not sealed. For each, the geometric midpoint of the printed limits lies within the rounding bounds of the printed odds ratio. Eleven of the twelve p-values agree with the implied values within rounding, with the printed value "< .001" consistent with each. One does not: the comparison-arm mother-care midline p-value is printed as 0.590, while the printed odds ratio 0.8 (0.4, 1.7) implies a Wald p-value of about 0.55. Both values are non-significant, and the paper does not state the reference distribution used for the GEE p-values, so the magnitude difference is not a deterministic mismatch.

The partial-intervention midline odds ratio, 2.2 (1.0, 4.5), sits close to the threshold of its rounding bound. The geometric midpoint of the printed limits is 2.12, which is below the printed 2.2. Allowing each printed value its half-unit of rounding, the midpoint ranges from 2.06 to 2.19, and the printed 2.2 is within the rounding interval [2.15, 2.25) only at the upper end of that range. The check passed; the margin is narrow and is recorded here so that it can be seen.

Table 1 values were recomputed by hand. Cesarean percentages are 10.41, 3.20 and 12.74, against printed 10.4, 3.2 and 12.7. Birth asphyxia per 1,000 live births is 24.68, 15.95 and 44.34, against printed 24.7, 15.9 and 44.3. Early neonatal deaths per 1,000 live births are 11.18, 16.18 and 9.96, against printed 11.2, 16.2 and 10.0. Fresh stillbirths per 1,000 deliveries are 6.05, 8.68 and 16.46, against printed 6.0, 8.7 and 16.5. Maternal deaths per 1,000 deliveries are 1.10, 0.69 and 1.43, against printed 1.1, 0.7 and 1.4. All of these are derived values and all agree with the printed values within rounding. The cesarean percentage footnote attributes the printed percentage to a 2011/12 district mean from a national report, which the study counts do not establish; the reproduction is noted without a sealed check.

Several count and interpretation mismatches were found and are recorded here with the reason no kernel check was sealed for each. First, vaginal births plus cesarean sections do not equal deliveries in Table 1: the differences are -31 (comparison), +68 (partial) and -15 (full). The paper does not state that these categories partition deliveries, so the sum is not treated as a conservation check. No single-digit change to one cell closes the partial-group gap; closing it would require a vaginal count of 4,239 instead of 4,307. Second, the Results describe fresh stillbirths of 92, 38 and 33 as "per 1,000 live births", but these are counts; Table 1 gives 16.5, 8.7 and 6.0 per 1,000 deliveries. Third, the Results give 938 full-group births (169, 317 and 452) that reconcile with the sum by time point, but the stated mean of observations per provider (3.05, 3.19 and 3.92 for 41, 92 and 103 providers) cannot be reproduced from births per provider (4.12, 3.45 and 4.39), and the paper does not define an observation.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the design of the audited comparison. The outcome is the adjusted odds ratio for correct uterotonic use relative to baseline in each arm. The log-scale midpoint of a symmetric Wald interval equals the printed ratio, so each sealed check tests whether the printed ratio, limits and p-value are mutually consistent. A failure would indicate that at least one printed value cannot have come from the printed interval.

For the rounding bounds, each printed value was treated as exact to its last printed digit, with a half-unit tolerance. For the six sealed rows, the midpoint of the printed limits, recomputed at the extremes of the rounding bounds, overlaps the printed ratio in every case. The partial-intervention midline row has the narrowest margin, described above.

The Abstract and Results disagree on the full-group uptake at baseline (8% versus 6%) and endline (50% versus 47%). The paper does not state whether the Abstract figures are adjusted predictions or crude proportions. If the Abstract figures are crude proportions and the Results figures are model predictions, the difference is expected and the comparison is not a contradiction. The raw birth data needed to check this were not available in the cached source, so the comparison is left open.

A sensitivity question for the control arm is whether the Abstract's printed interval for the baseline proportion, 5% to 7%, would contain the 11% estimate under any rounding. It cannot: 11% lies outside 5% to 7% even at the upper rounding bound of 7.5%. This is the sealed finding. An interval centred on 11% with a lower limit of 5% would end at 17%, so a dropped digit is a likely explanation, but the paper does not print that value.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for the Table 2 checks is a different variance or interval method, such as a profile-likelihood or robust-variance interval, which would produce asymmetric limits on the log scale. The paper states Wald-type symmetric limits through the GEE model with Huber-White variance and reports no asymmetry, so the symmetric check is the appropriate test. A different degrees-of-freedom or small-cluster correction would change the p-values slightly but not the sign of any association or the significance decision for the six sealed rows.

For the Table 1 count mismatches, the benign explanations are that vaginal and cesarean births are not exhaustive categories, that deliveries and births are counted on different bases, or that transfers or referrals were counted separately. None is stated. The partition check was therefore not sealed, and the mismatch is recorded instead.

For the Abstract figures that differ from the Results, the benign explanation is an estimand difference between crude and adjusted proportions, which the paper does not state, so the contexts cannot be matched. For the control baseline interval, a typesetting error is likely. That would explain the printed interval but does not make it valid, and no interval method places an estimate outside its own limits, so the finding stands.

The non-inferiority margin is described as -0.10 in the sample-size section and as an upper limit below 0.1 in the methods, and the paper does not say which test and sign convention govern the conclusion. Applied to midline minus endline, as the paper reports the printed difference (-0.16, 95% CI -0.28 to -0.05), the methods rule is met because the upper limit of -0.05 is below 0.1. Applied to endline minus midline (+0.16, 95% CI 0.05 to 0.28), the same rule is not met because the upper limit of 0.28 exceeds 0.1. A lower-limit test against the sample-size margin of -0.10 is met under either convention. The non-inferiority statement therefore depends on the test and sign used, which the paper does not state, and it is recorded as inconclusive rather than confirmed.

The Abstract's 1,716 births across 44 facilities differs from the 42 facilities selected for direct observation and the 1,546 observations of care in the Results. The Results also state that 125 facilities were analysed in the register data. These differences may reflect separate populations for observation and register data; the paper does not say so explicitly.

Registration timing was checked against the registry record. The first submission (2017-07-20) came 979 days after the start date and 201 days after the completion date, and the paper discloses that registration followed completion. This disclosure resolves the timing question, so no registration finding is raised. The registry primary outcome, the change in correct oxytocin use within a timeframe of baseline, midline and endline, matches the paper's primary outcome in substance.

## Limitations & Scope of Verdict

The FINDING_CONFIRMED verdict rests on one interval in the Abstract that does not contain its own estimate, the control-group baseline of 11% (5%‒7%). It does not affect the main results. The reproduced checks cover the internal arithmetic consistency of six printed adjusted odds ratios and their printed confidence intervals and p-values in Table 2, plus the hand recomputation of Table 1 rates. The audit does not assess the randomization, the choice of the GEE model, the handling of clustering, the sample size calculation, the non-inferiority conclusion beyond its arithmetic, or whether the intervention caused the observed changes. The authors state that the secular trend could explain part of the declines in health outcomes, and that the trial was not powered to detect differences in health outcomes across groups; neither point is tested here.

The supplementary tables were unavailable, so the individual-provider and register data behind the Table 2 and Table 1 figures could not be checked. Figure-based estimates in Figures 3 to 7 were not read. The Abstract and Results disagreements remain unresolved because the estimand of the Abstract figures is not stated. The count mismatches in Table 1 and the observation-per-provider mismatch remain open because the paper does not define the partition or the observation unit.

Within these limits, the six sealed odds-ratio rows agree with their printed limits and p-values, and the Table 1 rates reproduce from the printed counts. The other differences described above depend on definitions or methods the paper does not state.
