# Audit Report: Teaching a neural network to attach and detach electrons from molecules.

- Work ID: `ml-pmc8357920`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-021-24904-0`
- PMCID: `PMC8357920`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc8357920` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8357920&retmode=xml` (SHA-256: `6ecb1f812e6d0aad17763e33c247638629661021c32b3b4e2fb2224f2df6494b`)

The paper introduces AIMNet-NSE, a neural network potential that predicts molecular energies, vertical ionization potentials (IP), electron affinities (EA) and atomic spin charges for neutral, cationic and anionic organic molecules. Training used about 6.4 million structures with up to 12 heavy atoms (Ions-12). The main test set has 295 thousand structures with 13 to 16 heavy atoms (Ions-16). A separate set of 800 drug-like ChEMBL molecules with 13 to 20 heavy atoms (ChEMBL-20) was built from equilibrium conformations. A second part applies a random forest to electrophilic aromatic substitution (EAS) regioselectivity. The source is the PMC JATS XML of the published article. The supplement, Supplementary Table 1 and the supplementary figures were not retrieved, so the composition of the data sets could not be checked against printed counts.

## Audited Claims & Verbatim Quotes

Three text claims were sealed as checks against printed table values.

1. Results, ChEMBL-20 paragraph: "compared to AIMNet-NSE errors of 2.7 and 2.4 kcal/mol, respectively", after "the RMSE of IPEA-xTB EA and IP". Table 1 prints, for the row "ChEMBL-20 (ens5)" of the AIMNet-NSE model, "4.0 3.4 3.8 2.7 2.4" under the column header "Cation Neutral Anion IP EA". The text therefore pairs 2.7 with EA and 2.4 with IP, while the table pairs 2.7 with IP and 2.4 with EA (checks chk-1 and chk-2).
2. Results, RF classifier paragraph: "displays an excellent performance of 90% on the validation set and 85% on the test set". Table 2 prints "AIM vector RF (present work) 0.906 0.850" (check chk-3 for the validation value).

Two further text claims were matched by hand to Table 2 at the printed precision and were not sealed: the 85% test accuracy against 0.850, and the 93% RegioSQM-combined value against 0.931 (with WLNN "approaching 90%" against 0.895). These are recorded as untested in the examination inventory.

## Deterministic Forensic Verification

Rows run: six text-to-table comparisons (EA and IP for ChEMBL-20; validation and test accuracy for the random forest; the RegioSQM and WLNN values) plus the derived quantities listed below. Rows sealed: three, all as claim_consistency matched checks. Each check uses the tolerance from the kernel, which is the sum of the half-units of the two printed values.

- chk-1 (EA): text 2.7 against Table 1 2.4. Gap 0.3 kcal/mol; tolerance 0.05 + 0.05 = 0.1 kcal/mol. Fails.
- chk-2 (IP): text 2.4 against Table 1 2.7. Gap 0.3 kcal/mol; tolerance 0.1 kcal/mol. Fails.
- chk-3 (validation accuracy): text 90% read as 0.90 (decimals 2, half-unit 0.005) against Table 2 0.906 (decimals 3, half-unit 0.0005). Gap 0.006; tolerance 0.0055. Fails by 0.0005. In whole percent, 90.6% rounds to 91%.

Values that were not sealed, with the reason for each:

- Ions-16 composition is printed as 48%, 24% and 26%, which total 98%. Rounding three shares to whole percentages can move their total by at most 1.5 points, so the unrounded shares total between 96.5% and 99.5% and cannot reach 100%. The main text prints no counts for these categories, and no kernel mode tests a percentage partition without counts. Supplementary Table 1 was not retrieved. Reported here as an observed inconsistency, not sealed.
- The text states that IP and EA errors "approach 0.1 eV for optimized structures and ... 0.15 eV for off-equilibrium geometries", and the Discussion gives "0.10-0.15 eV". Table 1 gives, for Ions-16, IP 4.1 kcal/mol and EA 3.6 kcal/mol. Converting with 1 eV = 23.06 kcal/mol gives 0.178 eV for IP (range 0.176 to 0.180 at the printed rounding) and 0.156 eV for EA (range 0.154 to 0.158). The IP value lies above the stated 0.15 eV. Unit conversion is not a kernel binding, so this is listed as unsealed with both printed values.
- The abstract gives energy errors of "about 2-3 kcal/mol". The word "about" gives no deterministic bound, and Table 1 AIMNet-NSE energy RMSEs range from 2.5 to 4.0 kcal/mol. Inconclusive.
- The text states that ensembling gives "a performance boost of 0.5 kcal/mol for all energy-based quantities". For Ions-16 the differences between individual and ensemble rows are 0.5, 0.6, 0.5, 0.6 and 0.6 kcal/mol (mean 0.56). Each printed value carries rounding of up to 0.05, so the mean is not fixed to one decimal. Inconclusive.
- Methods state up to 70 single-point DFT calculations per molecule. Recomputed by hand: 10 snapshots (500 ps at 50 ps intervals) times 2 (anion-run charges), 3 (neutral-run charges) and 2 (cation-run charges) gives 70. Consistent with the text; not a printed-statistic check.

Checks sealed: 3 (chk-1, chk-2, chk-3). Substantive checks counted toward a clean verdict: not applicable, since the verdict is a finding.

Sealed checks are provisional. Before sealing the rounding miss (chk-3), the rerun under truncation instead of rounding gives 90.6 to 90, which agrees with the text. The paper states no rounding convention, and truncation is not a listed non-finding, so the check is retained with that assumption stated in its counterfactual summary.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism in the diagram is a single matched comparison: the same quantity, model and data set printed in two places with different values. For chk-1 and chk-2 the two values are the same pair, 2.7 and 2.4 kcal/mol. The text assigns them to EA then IP. The table assigns them to IP then EA. Each check fails by 0.3 kcal/mol against a tolerance of 0.1 kcal/mol. If the text values were given in the reverse order (2.4 for EA and 2.7 for IP), both checks would pass, so a swapped pair in one of the two places is the simplest explanation. The text names "EA and IP" in that order and says "respectively", while the table header prints IP before EA, so as printed the two places disagree on which value belongs to which quantity.

For chk-3 the printed text value is a whole percentage (90%) and the table value is three decimals (0.906). The counterfactual that clears the check is a truncated rather than rounded text value. Under rounding the text would need to print 91%. Under whole-percent rounding, the text value 90% would need a table value below 0.905, which is 0.001 below the printed 0.906.

Sensitivity of the headline. The abstract and the Discussion describe IP and EA errors of about 0.10 to 0.15 eV. The sealed mismatches concern the two ChEMBL-20 values, both 2.4 and 2.7 kcal/mol, which are about 0.10 and 0.12 eV. Under either reading the magnitudes stay in the stated range, so the sealed checks are marked as not affecting the headline. The Ions-16 IP value that lies above 0.15 eV is not sealed for the unit reason above; if it were confirmed, it would affect the stated range and is noted for that reason.

## Falsification Checks & Alternative Explanations

Each sealed check states the context tests and the alternatives checked.

For chk-1 and chk-2 the two sides are the same model (AIMNet-NSE), data set (ChEMBL-20 equilibrium conformations), units (kcal/mol) and quantity type (EA or IP RMSE). The table row is the only ChEMBL-20 AIMNet-NSE row, and it is labelled ens5. The text gives no ensemble label, but no other ChEMBL-20 AIMNet-NSE value is printed, so the two sides are the only candidate values for the same quantity. The alternative that the Table 1 columns are transposed is not supported, since the header prints "IP EA" in that order. The alternative that the text uses IP-then-EA order contradicts its own "EA and IP" wording.

For chk-3 the two sides are the validation accuracy of the random forest with AIMNet-NSE-derived descriptors. The table row lists the descriptors omega, omega_a^- and AIM vector, which match the text. The ref. 60 random forest row (0.899) uses different descriptors and is labelled as a reference result, so it is not the same quantity. The only alternative that clears the check is truncation, which the paper does not state.

The verdict is limited to the sealed checks. No REPRODUCED_CLEAN claim is made for the untested text-table matches.

## Limitations & Scope of Verdict

The verdict covers the text and the printed tables of the PMC JATS XML. It does not cover the supplement, the figures, the code repository, or the training data, none of which were retrieved or recomputed. The RMSE values in Table 1 cannot be recomputed from the printed data, because only the summary errors are printed. Accuracy values in Table 2 cannot be recomputed without the underlying predictions. The sealed checks show that the printed values in the text and tables disagree in three places. They do not show which printed value is correct, and they do not test the methods, the model performance or the regioselectivity results. All three sealed checks are marked as not affecting the headline, so the finding is limited to the specific numbers named in the checks.
