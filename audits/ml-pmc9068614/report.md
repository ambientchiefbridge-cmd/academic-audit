# Audit Report: E(3)-equivariant graph neural networks for data-efficient and accurate interatomic potentials.

- Work ID: `ml-pmc9068614`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-022-29939-5`
- PMCID: `PMC9068614`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc9068614` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9068614&retmode=xml` (SHA-256: `4582cbdb445a9d3860db1c57d4cb04e9943053780f4ac1b1e0e8d5ba55eb897d`)

The paper introduces the NequIP interatomic potential, a neural network that predicts energies and forces from atomic positions. The cached JATS XML contains the main text, five tables (Tables 1 to 5), the Methods and the figure captions. Figure images and the Supplementary Information were not retrieved. The audit covers the five printed tables and every numeric statement in the Results and Methods that can be compared with them. The study uses molecular benchmarks (MD-17 and revised MD-17), liquid water and ice, a formate reaction on Cu, amorphous Li4P2O7 and LiPS.

## Audited Claims & Verbatim Quotes

The formate paragraph in the Results reads, in part: "A NequIP model trained on 2,500 structures obtains MAEs in the force components of 19.9 meV/Å, 71.3 meV/Å, 13.0 meV/Å, and 47.6 meV/Å, on the four elements C, O, H, and Cu, respectively. We find from this an average force MAE of 38.4 meV/Å, equally weighted over these four per-species MAEs". The sentence that sets the averaging rule is the basis for the check below.

The Results also state: "Remarkably, we find that NequIP outperforms all other methods." This sentence is compared with Tables 1 and 2 in the falsification section.

The Li diffusivity paragraph reports "a mean diffusivity of 1.25 × 10−5 cm2/s, in excellent agreement with the diffusivity of 1.37 × 10−5 cm2/s computed from AIMD, thus achieving a relative error of as little as 9%."

## Deterministic Forensic Verification

One kernel check was run on the printed formate averages (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`). The four per-element MAEs are entered as subgroups with n = 1 each. The value n = 1 encodes the equal weighting that the paper states; the number of test-set force components per element is not printed. The overall value is 38.4 with one decimal, so the kernel allows a gap of 0.10 between the implied mean and the printed value.

The implied mean is 37.95 (151.8 divided by 4). The kernel reports a discrepancy of 0.45, which exceeds the 0.10 tolerance, and returns RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY. As a control, the same input with 38.0 as the printed value returns no anomaly. The check is sealed as a finding of Tier 2 (table and text arithmetic).

Kernel rows run: 1. Kernel rows failing: 1. Kernel rows passing: 0. Checks sealed: 1.

The following were recomputed by hand, because no kernel mode fits them. Table 4 lists 12 MAE and RMSE pairs, and RMSE is at least MAE in every pair. The Li diffusivity relative error is 8.8% from the printed 1.25 and 1.37, which lies inside the 8.1% to 9.5% range allowed by two-decimal rounding of both values, so the printed 9% is consistent. The statement that 133 structures are "1000x fewer" than the 133,500 DeepMD calculations is consistent, since 133 divided by 133,500 is 0.0996%, below the stated 0.1%. Count-only sums in the water and ice data (1593 = 1303 + 290, and 140,000 = 100,000 + 20,000 + 10,000 + 10,000) are consistent. Table 5 lists force-loss weights of 2,704, 6,889, 43,264 and 36,864 for the formate, LiPS, Li4P2O7 and water systems. These equal the squared atom counts of those cells (52, 83, 208 and 192 atoms), which the text states; this is noted and not tested.

Tables 1, 2 and 3 print model-derived MAE and RMSE values with no counts, standard deviations or intervals. These cannot be recomputed from the printed numbers, so they are listed as untested rather than sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed per-element values are 19.9, 71.3, 13.0 and 47.6 meV/Å, and the printed average is 38.4 meV/Å. The equal-weight mean of the four printed values is 37.95. Because each printed value carries at most 0.05 of rounding, the mean of the exact values lies between 37.9 and 38.0. The printed 38.4 is therefore 0.40 above the highest value the rounding allows.

For the printed average to follow from the four printed values, their sum would have to be 153.6 rather than 151.8. That is a difference of 1.8, while the combined rounding of the four parts can account for at most 0.2. A single transcription error of 1.8 in one printed element would close the gap: for example, 47.6 read as 49.4. The source does not show which value, if any, was mistyped, and the figures that might show it were not retrieved. No value in the printed text was changed to produce these results.

## Falsification Checks & Alternative Explanations

Rounding was tested first. The interval of the mean from the printed parts is 37.9 to 38.0, and 38.4 is outside it, so rounding does not explain the gap.

Unequal weighting was considered next. The paper states that the average is "equally weighted over these four per-species MAEs", so a weighted mean is excluded by the text. The weights that would reproduce 38.4 are not printed in the paper.

Other averaging schemes were run by hand on the same four printed values. The geometric mean is 30.6, the root-mean-square is 44.5 and the median is 33.75. None of them gives 38.4.

The claim that "NequIP outperforms all other methods" is compared with Tables 1 and 2. In Table 1, UNiTE has lower aspirin force MAE than NequIP (l = 3), 6.8 against 8.0 meV/Å. In Table 2, UNiTE has lower aspirin force MAE than NequIP (l = 3), 7.6 against 8.2 meV/Å. In Table 2, ACE and NequIP (l = 3) tie on benzene energy at 0.04 meV. A superiority claim across all methods has no kernel mode, so this statement is listed as inconclusive and not sealed.

The text says that increasing the energy weighting gives "a small increase in force error" in the water and ice data. In Table 3, the liquid-water force RMSE rises from 11.6 meV/Å (model c) to 49.4 meV/Å (model b), a factor of 4.3. Whether that is small is a wording question, so it is listed as inconclusive and not sealed.

The text states that a DeepMD model was trained on 133,500 reference calculations and that the full water and ice data set contains 140,000 frames. The paper does not state how the remaining 6,500 frames were used, so the gap cannot be assigned and is not sealed.

## Limitations & Scope of Verdict

The verdict rests on one arithmetic relation in the results text. It does not test the models, and no model was re-executed. Figures (including Fig. 5, where the text gives RMSE values of 123.3 and 98.3 meV/Å for two data-set sizes) and the Supplementary Information were not retrieved, so statements that depend on them are not tested. The per-element test-set sizes behind the formate averages are not printed, so the check uses the equal weighting the paper states. The verdict does not say whether the trained models are accurate; it says only that the printed average does not follow from the printed per-element values under the stated weighting.
