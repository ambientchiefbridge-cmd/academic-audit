# Audit Report: Effective combinatorial immunotherapy for castration-resistant prostate cancer.

- Work ID: `appl-pmc5374023`
- Track: `applied-econ`
- DOI: `10.1038/nature21676`
- PMCID: `PMC5374023`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc5374023` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5374023&retmode=xml` (SHA-256: `7f0ad5f3c3aa02b10c3d76a71a0872cb40b9fe37aab4247dca7791f78cd6212a`)
- `ctgov_nct02601014` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02601014` (SHA-256: `84265f99c58624d1d77ff740215ade4f8efa8cc2d6894524210e9750eb83a3bb`)

The canonical source is the PMC JATS XML record listed above, with its SHA-256 digest in the source snapshot. The second anchor is the ClinicalTrials.gov record for NCT02601014, which the paper cites as a Phase II trial of a combined anti-CTLA4 and anti-PD1 regimen in metastatic castration-resistant prostate cancer. The paper is a preclinical mouse study. It uses a chimeric model built from embryonic stem cell clones that carry Pten, p53, and Smad4 loss, and it randomizes chimeras with established prostate tumors to targeted agents (dasatinib, cabozantinib, BEZ235, and others), immune checkpoint blockade, or combinations. Endpoints are tumor weight, lymph node and lung metastasis scores, and immunocyte profiles by CyTOF. The paper also reports the synthesis and characterization of the CXCR1/2 antagonist SX-682.

The audit used the printed Extended Data Table 1a, the SX-682 characterization sentence in the Methods (elemental analysis and high-resolution mass spectrometry), and the synthesis amounts and yields in the Methods. Figure images, the CyTOF and flow data, the survival data, and the Extended Data figure panels were not available as numeric inputs, and no figure image was inspected.

## Audited Claims & Verbatim Quotes

The audit tested three claims that can be recomputed from printed values.

1. Claim A: the four coat-color chimerism bins in Extended Data Table 1a (56, 35, 14, 10) sum to the printed total of 115. The table total row reads "TOTAL 115 100".
2. Claim B: the printed carbon, hydrogen, nitrogen, and sulfur analysis for SX-682 agrees with the formula given in the same sentence. The sentence reads "C (48.84, 48.91), H (3.02, 3.20), N (8.99, 8.99), S (6.86, 6.73)".
3. Claim C: the printed high-resolution mass for the SX-682 ion matches the printed formula. The Methods read "found, 468.0803" after the calculated value "468.0807".

Derived arithmetic on printed values is reported in the verification section and is not counted as a formal check.

## Deterministic Forensic Verification

Three formal checks were run.

- Check chk-1 (Claim A, supplement conservation, denominator mode): the four bins are mutually exclusive, and they sum to 115, equal to the printed total with no declared exclusions. Result: consistent. The Extended Data Table 1a percentages (48.7, 30.4, 12.2, and 8.7) equal the counts divided by 115 (48.70, 30.43, 12.17, and 8.70), derived in this audit.
- Check chk-2 (Claim B, chemical stoichiometry and elemental analysis): using the formula C19H14BF4N3O4S, the molecular weight from standard atomic weights is 467.20. The found values (C 48.91, H 3.20, N 8.99, S 6.73) differ from the formula-derived percentages by at most 0.18 percentage points (hydrogen). The tolerance of 0.45 percentage points is the audit kernel default, not a value stated in the paper. Result: consistent.
- Check chk-3 (Claim C, HRMS): the printed calculated value 468.0807 reproduces, to 0.01 ppm, as the protonated ion [M+H]+ of the formula C19H14BF4N3O4S. It also reproduces as the cation written in the paper's own HRMS line, C19H15BF4N3O4S with the label [M]+. Result: consistent when the formula is taken as the paper prints it in that line.

Derived arithmetic, not counted as checks, using molecular weights computed from the formulas named in the text and the kernel's standard atomic weights:

- Reagent amounts: 3.16 g of the chloropyrimidine acid is 19.93 mmol (printed 20 mmol); 3.30 g of oxalyl chloride is 26.00 mmol (printed 26); 4.05 g of triethylamine is 40.02 mmol (printed 40); 1.22 g of sodium hydrogen sulfide is 21.76 mmol (printed 21.8); 2.52 g of the chloro amide is 10.01 mmol (printed 10.0); 5.66 g of compound 3 is 10.30 mmol (printed 10.3); 3.85 g of the bromomethyl boronate ester is 10.11 mmol (printed 10.1).
- Yields: step 1, 3.44 g from 20 mmol gives 68.35 percent (printed 68 percent); step 2, 2.3 g from 10.0 mmol gives 92.27 percent (printed 92 percent; range 90.3 to 94.3 percent for 2.25 to 2.35 g); final deprotection, 3.87 g from 10.3 mmol gives 80.42 percent (printed 80 percent).
- Mass-based recheck of step 3 is recorded below as an observation.

Observations recorded but not counted:

- The 4-fluoroaniline entry reads "2.44 g, 2.2 mmol". Its molar mass gives 21.96 mmol, about ten times the printed amount. The other reagent entries match their printed millimole values, so this entry is the only one that does not.
- Step 3 reports "5.7 g (98%)". From 2.32 g (9.31 mmol) of the thio amide and compound 3 at 549.3 g/mol, the theoretical mass is 5.11 g, so 5.7 g corresponds to 110.5 to 112.4 percent (range from the printed rounding of 5.7 g). Using the bromo reagent (10.1 mmol) as the limiting basis gives 102.7 percent. The printed 98 percent does not follow from either basis. The paper notes residual DMF in the NMR, which would add mass; this is a possible explanation, not verified.
- The HRMS line labels the ion "[M]+" but gives the formula C19H15. Entering the elemental-analysis formula C19H14 with the label [M]+ gives a deviation of about 2,158 ppm from the printed value, because the printed m/z corresponds to the protonated form. This is recorded as a labeling inconsistency. It was not counted as a formal finding because the printed HRMS formula reproduces the printed m/z.
- The text says cabozantinib dosing is "1.4X higher than used in COMET-1 and COMET-2". The printed conversion gives 2.4 mg/kg/day for the mouse dose (30 mg/kg divided by 12.3), and the printed COMET dose of 60 mg/day for a 60 kg human gives 1.0 mg/kg/day. The printed figures give a ratio of about 2.4, not 1.4. The COMET dosing source is not in the cache.
- Table 1c lists ten patient identifiers. The Results text describes "12 fresh fine needle biopsy samples from 10 treatment-naive PCa tumors". The table does not state the sample count, so the two are not in conflict as printed, but the twelve samples are not itemized.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism assessed here is the path from the chimera cohort to the characterized compound. The chimera denominators are fixed by the coat-color bins, which the paper uses to describe chimera contribution. Within those bins, 91 of 115 chimeras (56 plus 35) fall in the two highest bins, which is 79.1 percent (derived). The paper defines positivity as more than 75 percent coat-color contribution, so the boundary used by the bins at 75 percent is not stated for the cut between the 75 to 90 and 50 to 75 bins. The denominators are therefore consistent with the printed total, but the positivity cut-point is not fully specified.

For the compound, the sensitivity of the elemental analysis is bounded by the tolerance. With 0.45 percentage points as the tolerance, the carbon, nitrogen, and sulfur found values lie within 0.07, 0.004, and 0.13 points of the formula values, and the hydrogen value lies within 0.18 points. These bounds come from the printed two-decimal values, so the rounding of the printed percentages adds at most 0.005 points per element (derived).

Printed experimental counts used in the text can be checked by division. Mice enrolled from 86 of 107 chimeras is 80.37 percent, printed as 80.4 percent (derived). The necropsy count of 4 of 8 mice is 50 percent (derived). Enzalutamide at 50 mg per kg of diet, with 5 g of food per day and a 25 g body weight, gives 10 mg per kg per day, which matches the printed value (derived).

Quantitative endpoints in the figures, including tumor weights, metastasis scores, survival, IC50 values, and CyTOF frequencies, were not recomputed. No value in this report was read from a figure image.

## Falsification Checks & Alternative Explanations

The methods quotes recorded for the three checks are "In chimeric modeling, >75% coat color contributed by injected mESCs is defined as positivity for chimera." (Extended Data Figure 1 legend, which defines the coat-color basis for Table 1a), "C (48.84, 48.91), H (3.02, 3.20), N (8.99, 8.99), S (6.86, 6.73)" (Methods, SX-682 characterization), and "found, 468.0803" (Methods, HRMS line).

For check chk-1, the bins could sum to the total by construction, so the check tests only arithmetic consistency, not the coat-color assignment. For check chk-2, the agreement of found values with the formula is consistent with a correctly assigned formula, but it would also be consistent with a different formula whose percentages fall within the same tolerance. For check chk-3, the match of the m/z to the protonated form of C19H14 is one explanation for the label, and it is consistent with the labeling observation above. An alternative explanation, that the printed formula C19H15 denotes a different species, is not supported by the elemental analysis, which uses C19H14.

The step 3 yield exceeds the stoichiometric maximum on both printed bases. Possible explanations include residual DMF, which the paper reports in the NMR, and imprecise reporting of the mass or the yield basis. The printed data do not allow these to be separated, so the observation is recorded without a conclusion about cause.

The 4-fluoroaniline entry could be a transcription error for 22 mmol, which the printed mass supports. The printed data do not establish this, and the value is recorded as printed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the three checks above: the chimera bin denominators, the SX-682 elemental analysis against its formula, and the HRMS mass against the printed formula. It does not assess the efficacy, survival, immunological, or mechanistic conclusions of the paper, which depend on tumor, flow, cytokine, and survival data not available as numeric inputs.

Not reproduced: the mouse survival analyses, the tumor weight and metastasis comparisons, the cytokine array results, the CyTOF frequencies, the IC50 curves, and the Student's t-test and Mann-Whitney results cited in the legends. The legends report sample sizes such as n equal to 3, 4, 5, 13, 40, and 18, but the underlying values are not printed in the text, so no test could be recomputed. The ClinicalTrials.gov record was not used as a numeric input for any check.

The synthesis observations above depend on molecular weights computed from the formulas named in the text, using standard atomic weights. The reagent formula for the bromomethyl boronate ester is inferred from its name, and it reproduces the printed 10.1 mmol. Figure images were not inspected, so no value in this report was read from a figure.
