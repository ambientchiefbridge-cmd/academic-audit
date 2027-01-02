# Audit Report: A phase I study of niclosamide in combination with enzalutamide in men with castration-resistant prostate cancer

- Work ID: `clin-pmc5983471`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0198389`
- PMCID: `PMC5983471`
- Journal: PLoS ONE (2018)

## Target Work & Canonical Source Anchors

The audited text is the PMC JATS XML of the article (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5983471&retmode=xml`, SHA-256 `c4c1cd7c05ae9e41f0c69c4b78ce4d9da0d6e2bd0021d62b2bd1d259121bd563`). The registry anchors are the five ClinicalTrials.gov records cited in the paper (NCT02519582, NCT02532114, NCT02687009, NCT02807805, NCT03123978). This is an open-label Phase I dose-escalation study: five men with metastatic castration-resistant prostate cancer were enrolled from 20 screened patients, and oral niclosamide was given at 500, 1000 or 1500 mg three times daily with enzalutamide. The statistics are descriptive: counts, percentages, adverse-event grades, and pharmacokinetic parameters in Tables 1 to 4.

A published correction notice (PMC6093693, dated 2018-08-15, DOI 10.1371/journal.pone.0202709) is recorded in the prior-scrutiny field. The correction changes the abstract maximum plasma concentration range to 35.7 to 182 ng/mL. This audit covers the original article text as cached. The supplementary files (TREND checklist and clinical protocol) were not retrieved.

## Audited Claims & Verbatim Quotes

The abstract states that “The maximum plasma concentration ranged from 35.7-82 ng/mL and was not consistently above the minimum effective concentration in preclinical studies.” The Results state that “The maximum observed plasma concentration ranged from 35.7 to 182 ng/mL”, and Table 4 lists Cmax values of 182, 35.7, 88.3, 182 and 149 ng/mL.

The Results state that “13(65%) patients had detectable CTCs, but only one was AR-V+”, with 20 patients screened.

## Deterministic Forensic Verification

Two kernel checks were run and sealed. Each binding names the printed cell it came from.

Check chk-1 (`claim_consistency`, matched mode): the abstract upper end of the Cmax range (82 ng/mL) was compared with the Results upper end (182 ng/mL). Both statements concern the same quantity, the maximum observed plasma concentration in enrolled patients, with the same unstated time and no adjustment. The comparison fails by 100 ng/mL, far beyond the rounding tolerance of 1 ng/mL. The kernel verdict is CLAIM_CONSISTENCY_MISMATCH.

Extrapolated share for patient 19, not sealed. Table 4 prints a first-dose AUC0-tau of 676, an AUC0-inf of 1060 and an extrapolated share of 36.0%. Taken as exact, 384 / 1060 is 36.2%. The table prints its pharmacokinetic values to three significant figures (for example 35.7, 6.92, 0.363, 90.0), so 1060 can stand for any value from 1055 to 1065. Across that range the share runs from 35.9% to 36.6%, which contains 36.0%. The cell is inside rounding.

Check chk-3 (`contingency`, detectable CTCs): 13 of 20 is 65.0%, matching the printed 65%. The kernel verdict is REPRODUCED_CLEAN.

Rows run: 2 kernel checks. Rows passed: 1 (chk-3). Rows sealed as discrepancy: 1 (chk-1). Checks sealed in total: 2.

Recomputed values that were not sealed. For Table 4, the percentage extrapolated for patients 1, 17, 18 and 20 lies inside the range obtained from the printed integer AUC values (patient 1: exact 26.54, range 26.45 to 26.63, printed 26.6; patient 17: exact 13.89, range 13.37 to 14.40, printed 13.7; patient 18: exact 16.87, range 16.49 to 17.25, printed 17.2; patient 20: exact 36.21, range 36.12 to 36.29, printed 36.2). The Cmax-to-dose ratios for patients 1 and 19 (0.363 and 0.182) are consistent with their printed Cmax and dose at printed precision. For patient 17, 35.7 divided by 500 is 0.0714, and the printed Cmax interval gives 0.0713 to 0.0715, which rounds to 0.071 except at the exact boundary; the printed 0.072 does not fit at three decimals. No kernel tests a ratio of two printed values, so this is recorded here and not sealed.

For Table 3, the percentage change in PSA from Day 1 to Day 29 was recomputed from the printed values. Patient 19 reproduces against Day 1 (1492.36 to 3009.49 gives 101.7%, printed 101.7%). Three rows do not reproduce against Day 1: patient 1 (70.77 to 78.54 gives 11.0%, printed 9.9%), patient 17 (63.66 to 114.77 gives 80.3%, printed 44.5%), and patient 18 (100.99 to 188.80 gives 87.0%, printed 46.5%). All three reproduce exactly when the same change is divided by the Day 29 value instead (9.9%, 44.5% and 46.5%). The column therefore appears to use two different denominators, and the three 500 mg rows understate the rise from baseline. The paper does not state a denominator. No kernel accepts a percent change computed from decimal PSA values, so these rows are not sealed and are listed here as discrepancies found by hand.

The adverse-event grades in the text agree with Table 3: one of three patients at 500 mg had grade 1 nausea, anorexia and weight loss, and the two patients at 1000 mg had grade 3 events that were dose-limiting (patient 19 with nausea, vomiting and diarrhea, patient 20 with colitis). The counts of patients with detectable CTCs (13 of 20) and the AR-V rate (1 of 20, stated as 5%) agree with the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, the mechanism is a single dropped digit. Removing the leading “1” from “182” gives “82”, which is the printed abstract value. The Results text and Table 4 both print 182 ng/mL, and the journal correction states that 182 is the correct upper end. With 82 as the maximum, no patient would reach the 163.5 ng/mL threshold used in the Discussion, whereas with 182 one of three patients at 500 mg and one of two at 1000 mg reach it. The qualitative conclusion, that concentrations were not consistently above the threshold, holds under both readings, so the discrepancy is recorded as not affecting the headline.

For the PSA column, dividing by Day 1 throughout would print 11.0%, 80.3%, 87.0% and 101.7%. Every patient's PSA still rises under either denominator, so the paper's statement that no PSA decline was seen is unchanged.

## Falsification Checks & Alternative Explanations

For chk-1, the alternative explanations tested were: a different time point or population (ruled out, since both sentences describe the same enrolled population and neither gives a time); a different quantity (ruled out, both describe the upper end of the maximum concentration range); and a typographical drop of one digit (consistent with the printed Table 4 value and with the correction notice). The journal correction confirms the abstract is the misprinted location.

For the patient 19 extrapolated share, reading 1060 as exact to the unit would give a gap of 0.2 points. The three-significant-figure format of the table removes that gap, so it is a rounding matter and not a finding.

For chk-3, the percentage reproduces without alternatives. The statement that 13 of 20 patients had detectable CTCs is consistent with the Table 2 screening data, which the paper prints as per-patient marks.

Not sealed, and the reasons. The PSA percentage discrepancies in Table 3 (patients 1, 17 and 18) have no kernel that takes decimal PSA values, so no check was run. The patient 17 Cmax-to-dose ratio has no kernel. The extrapolated percentages for all five patients in Table 4 reproduce within the rounding of their printed inputs and are therefore not findings. The Table 3 PSA rows are the largest gaps in this paper (up to 40.5 percentage points), and they are recorded as unsealed discrepancies so that a reader can check them against the source.

Descriptive text-level observations: the recruitment period is given as October 2015 to November 2017 in Methods and December 2015 to October 2017 in Results. The two ranges may describe different stages (opening versus first screening) and are not sealed. Two cross-references to Table 2 and Table 3 carry a dagger footnote that could not be mapped to a patient row in the cached XML.

## Limitations & Scope of Verdict

The verdict covers the text, Tables 1 to 4 and the two footnotes as printed in the original article text cached for this audit. Five patients is a very small sample, so no percentage in this paper supports a population-level estimate, and the audit does not test any such estimate. Case-level values not printed in the article, the supplementary TREND checklist and clinical protocol, and the correction’s full text beyond its summary were not retrieved. Registry records for the five NCT numbers were cached; archived historical versions were not retrieved, and no registry comparison check was run. The one sealed discrepancy is recorded as FINDING_CONFIRMED with tier 2 severity and no headline impact; the journal corrected it in August 2018. The unsealed PSA and ratio discrepancies are recorded by hand and are not counted as verified checks.
