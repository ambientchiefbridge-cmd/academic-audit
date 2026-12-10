# Audit Report: ml-pmc6561947

## Target Work & Canonical Source Anchors

This audit evaluates "2DMatPedia, an open computational database of two-dimensional materials from top-down and bottom-up approaches" by Jun Zhou (ORCID 0000-0002-5505-7616), Lei Shen (ORCID 0000-0001-6198-5753), Miguel Dias Costa (ORCID 0000-0001-8859-5763), Kristin A. Persson (ORCID 0000-0003-2495-5509), Shyue Ping Ong (ORCID 0000-0001-5726-2587), Patrick Huck (ORCID 0000-0001-8237-2227), Yunhao Lu (ORCID 0000-0001-6825-7206), Xiaoyang Ma (ORCID 0000-0002-6288-6092), Yiming Chen, Hanmei Tang (ORCID 0000-0003-2659-7768), and Yuan Ping Feng (ORCID 0000-0003-2190-2284), affiliated with the National University of Singapore (ROR 01tgyzw49), University of California, Berkeley (ROR 01an7q238), Lawrence Berkeley National Laboratory (ROR 02jbv0t02), University of California San Diego (ROR 0168r3w48), Zhejiang University (ROR 00a2xv884), and the State Key Laboratory of Silicon Materials (ROR 02dmmay61). Published in Scientific Data (ISSN 2052-4463) on 2019-06-12 (DOI 10.1038/s41597-019-0097-3, PMCID PMC6561947, PMID 31189922, OpenAlex W2952587573), the paper completed peer review in 77 days (received 2019-02-19, accepted 2019-05-07), with no handling editor recorded in the JATS `<front>` metadata (`editors: []`).

Primary claims anchor to the pinned Europe PMC full-text JATS XML (`source_id`: `pmc_pmc6561947`), retrieved at `2026-12-10T07:59:29Z` (`2026-12-10 01:59:29` CST) at SHA-256 `ac79f20825b184a8655f0ad41e2e8a4aaddb3e2e742f8d0222e84846a565696b`. Catalog priority scoring (`priority_score: 18.89`, `cluster:inst(7)`) carried zero prior `confirmed_links`. OpenAlex and JATS `<funding-group>` records match across Singapore Ministry of Education Academic Research Fund Tier 1 (`R-144-000-361-112`), US Department of Energy Basic Energy Sciences Contract `KC23MP`, and National University of Singapore / NSCC computing resources, with zero competing interests reported.

![Forensic verification diagram for ml-pmc6561947](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Three deterministic contingency and combinatorial checks verify benchmark sample counts, validation percentages, and element-substitution rules directly against canonical JATS XML quotes:

1. JARVIS convergence agreement (`c1_jarvis_convergence_overlap`, `//body/sec[4]/sec[1]/p[2]`): "Among the 383 data collected, 93% of them have an exfoliation energy difference smaller than 10 meV/atom."
2. Experimental 2D decomposition-energy stability (`c2_experimental_2d_stability`, `//body/sec[4]/sec[2]/p[2]`): "Figure 5 shows the calculated decomposition energy for the 59 experimentally grown 2D materials 28 , 31 , 32 , 53 - 99 . It is noted that 53 of them have decomposition energies of less than 100 meV/atom and 39 compounds within 10 meV/atom."
3. Bottom-up BN chemical substitution count (`c3_bn_substitution_combinatorics`, `//body/sec[2]/sec[3]/p[1]`): "For instance, 24 new materials can be generated from BN by all the possible combination of the first element from group [B, Al, Ga, In, Tl] and second one from [N, P, As, Sb, Bi]."

## Deterministic Forensic Verification

All three anchored contingency checks pass with zero arithmetic discrepancies (`REPRODUCED_CLEAN`):

1. JARVIS convergence benchmark (`c1_jarvis_convergence_overlap`): For `N = 383` paired structures shared between 2DMatPedia and NIST JARVIS-DFT, a `93%` integer-rounded agreement rate (`[92.5%, 93.5%)`) is reproduced cleanly by integer counts `355` through `358` (`356 / 383 = 92.9504%`, rounding to `93%`), with complement `27` compounds outside `10 meV/atom` (`0` anomalies).
2. Experimental stability stratification (`c2_experimental_2d_stability`): Across the `59` experimentally synthesized benchmark compounds, nested cumulative stability counts conserve cleanly across three ordered bands: `39` within `10 meV/atom`, `14` in `[10, 100) meV/atom` (summing to `39 + 14 = 53 < 100 meV/atom`), and `6` at `>= 100 meV/atom` (including the `4` listed compounds above `150 meV/atom`, `2D WO3`, `T'-MoS2`, `Ge`, and `Si`), summing identically to `59`.
3. Substitution combinatorics (`c3_bn_substitution_combinatorics`): Pairing `5` Group-III elements (`[B, Al, Ga, In, Tl]`) with `5` Group-V elements (`[N, P, As, Sb, Bi]`) produces `5 x 5 = 25` candidate stoichiometries; excluding the parent seed `BN` yields exactly `24` new materials (`[[24, 1]]`, `0` anomalies).

## Counterfactual Mechanism & Sensitivity Analysis

To cross-check the manuscript against the archived dataset cited in Reference 49 (`10.6084/m9.figshare.7699910.v3`), we inspected the public Figshare JSON distribution (`2Dmatpedia.json`, `29,366,621` bytes, MD5 `4b201c32a308010d5024f44c3d6709fa`, SHA-256 `9f50c37356e11e4afc27119cd3f5c71a49ef4b8092be270e404c709135fd1ead`, Versions 1 through 3 sharing identical payload bytes). Direct enumeration confirms `6,351` monolayer structures in total (`> 6,000` claimed in the Abstract, Background, and Usage Notes), partitioned into `2,940` `top-down`, `3,409` `bottom-up`, and `2` `from-literature` entries (`Fe3GeTe2` and `Si2BN`). Applying the stability cutoff (`decomposition_energy_per_atom < 0.1 eV/atom`, i.e., `100 meV/atom`) directly reproduces the paper's threshold statements: `1,589` top-down structures (`> 1,500` claimed) and `934` bottom-up structures (`around 900` claimed). Under the `< 0.6 eV/atom` band-gap screening subset (`N = 5,405` in Figshare v3), `59.42%` of unary compounds are metallic (`> 45%` claimed) and `44.32%` of quaternary compounds exhibit wide band gaps `> 2 eV` (`around 45%` claimed). Separately, the Section 2.7 density-of-states grid (`E_F - 10 eV` to `E_F + 10 eV`, `20 eV` width over `2,000` intervals) implies an exact `0.01 eV` step size.

## Falsification Checks & Alternative Explanations

Four potential discrepancies observed between prose numbers and the public Figshare dump were tested and resolved without supporting a `FINDING_CONFIRMED` defect:

1. Earlier snapshot subset (`2,884`, `2,927`, and `4,328`): Sections 4.2 and 4.3 analyze `2,884` top-down plus `2,927` bottom-up structures (`5,811` total, with `4,328` below `0.6 eV/atom`), whereas `2Dmatpedia.json` contains `6,351` entries (`5,405` below `0.6 eV/atom`, created December 14 to 17, 2018 across `round2highcri2`, `new-relax`, `unary-relax`, and two `from-literature` additions). Usage Notes explicitly describes ongoing additions from literature and alloy substitutions, explaining why the final >6,000-entry Figshare archive exceeds the validation-plot subset (`5,811`) while preserving every qualitative trend (`44.32%` vs `45%` quaternary wide-gap).
2. Textual energy unit typo (`1800 eV/atom`): Section 4.2 writes `"almost vanishes at 1600 meV/atom ... even at 1800 eV/atom"`, an obvious unit abbreviation omission of `m` in `meV/atom` comparing upper tails of Figure 4 rather than an empirical statistic.
3. Table 1 JSON schema layout: Table 1 lists flattened portal keys (`point_group`, `is_gap_direct`, `is_metal`, string `nelements`), whereas the Figshare MongoDB JSON dump nests `point_group` under `spacegroup`, nests `is_gap_direct` and `is_metal` under `bandstructure`, and stores `nelements` as an integer.
4. Optional DFT nulls: In `2Dmatpedia.json`, `exfoliation_energy_per_atom` is null for `1,824` entries (`1,234` bottom-up, matching Section 2.8 notes on unstacked bottom-up structures without bulk counterparts).

## Limitations & Scope of Verdict

This audit establishes deterministic internal consistency (`REPRODUCED_CLEAN`) across anchored XML counts, benchmark partitions, combinatorial substitution logic, funding/COI disclosures, and distributional statistics of the Figshare `2Dmatpedia.json` release. Re-executing raw VASP DFT wavefunctions (`PAW_PBE`, `vdW-optB88`, `520 eV` plane-wave cutoff) across all `6,351` structures or parsing raster coordinates from Figures 3 through 6 lies beyond lightweight JATS/JSON verification scope.

## License & AI-Assistance Disclosure

Data, structured checks, and SVG diagram are dedicated under CC0-1.0, and executable verification components are licensed under Apache-2.0. This audit was authored and verified using model `antigravity-hourly` against locally cached Europe PMC XML (`PMC6561947`), `tools/forensics/stat_consistency.py`, OpenAlex and Crossref APIs, and Figshare dataset `10.6084/m9.figshare.7699910.v3`.
