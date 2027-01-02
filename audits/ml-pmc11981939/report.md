# Audit Report: Functional connectomics spanning multiple areas of mouse visual cortex.

- Work ID: `ml-pmc11981939`
- Track: `ml-compbio`
- DOI: `10.1038/s41586-025-08790-w`
- PMCID: `PMC11981939`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc11981939` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11981939&retmode=xml` (SHA-256: `65a4efcc8be74dc7b2a5270e7e4ee622b076586eedaa62c530b70d21abb220f1`)

The paper presents a public dataset that combines two-photon calcium imaging with electron microscopy of about one cubic millimetre of visual cortex from a single mouse. It is a resource paper: it prints few statistics, and no p value, t, F or chi-square was found in the text. The audit used the cached full text (main text, Methods and figure legends). Extended Data Tables 1 to 3 appear in that text only as images. Those images were not retrieved, so nothing in the tables was read or tested. No value was read from a figure.

## Audited Claims & Verbatim Quotes

- Fiducials, main text: "a set of 2,934 expert-matched fiducials between the EM volume and the 2P structural dataset (1,994 somata and 942 blood vessels, mostly branch points". The Methods repeat it: "We initially manually matched 2,934 fiducials" with the same breakdown.
- Example neuron, main text: "74.5% (1,053 out of 1,412 synapses) are onto objects with a single nucleus", followed by "The remainder (25.4% 359 out of 1.412 synapses) are onto orphan fragments".
- Synapse detection, Extended Data Fig. 1 legend: "combined precision (96%), recall (89%), and F1 scores (92%)".

## Deterministic Forensic Verification

Three checks are sealed: two findings and one clean recomputation.

1. `claim_consistency` (flow) on the fiducials. The two printed kinds sum to 1,994 + 942 = 2,936 (derived). The printed total is 2,934. The gap is 2. Verdict CLAIM_CONSISTENCY_MISMATCH.
2. `contingency` on the single-nucleus percentage. 1,053 / 1,412 = 74.576% (derived), which rounds to 74.6%, not the printed 74.5%. Verdict CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. `stem_metrics_forensics` on the F1 score. The harmonic mean of 96 and 89 is 92.37 (derived), which rounds to the printed 92. Verdict REPRODUCED_CLEAN.

Recomputed by hand and consistent, not sealed: 359 / 1,412 = 25.425%, printed 25.4%; 275 + 662 + 116 = 1,053; 1,053 + 359 = 1,412; 11 + 2 + 1 = 14 scans; and 69,957 + 12,290 = 82,247 neurons. The five stimulus blocks of 10, 24, 30, 10 and 10 minutes sum to the stated 84 minutes.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Fiducials. The counts are whole numbers, so no rounding applies. A total of 2,936, a soma count of 1,992 or a vessel count of 940 would each close the gap, and each changes one printed digit. The paper does not show which number differs.

Percentage. The printed 74.5% covers 74.45 to 74.55, and the exact value lies 0.026 points above that range. A count of 1,052 would give 74.504%. A denominator of 1,413 or 1,414 would also round to 74.5%. The correctly rounded pair, 74.6 and 25.4, adds to 100.0, while the printed pair adds to 99.9.

Neither finding touches the main claims of the paper, which concern the size, content and availability of the dataset. A gap of 2 fiducials in 2,934 is under 0.1 percent.

## Falsification Checks & Alternative Explanations

Fiducials. The breakdown sits in parentheses after the total and describes the same set. An unlisted third kind would make the gap larger, because the two listed kinds already exceed the total. Neither passage calls the counts approximate, mentions exclusions, or describes landmarks counted as both kinds.

Percentage. The sentence prints its own count and denominator, and the next sentence accounts for every remaining synapse, so no smaller denominator applies. Cutting decimals off instead of rounding would give 74.5% and 25.4%, but the paper does not state that it does so.

Seen and left unsealed, with reasons:

- Leave-one-out transforms. The Methods say "We created 2,933 3D transforms, each time leaving out one fiducial". One transform per fiducial would give 2,934 on the printed total. The sentence does not say that every fiducial was left out once, and a gap of 1 is inside the tolerance of the matched comparison for whole numbers.
- Masks. The Methods give "exclusion of 8.1% of masks". The main text gives 125,413 masks, of which 115,372 were somatic, which implies 8.006%. The Methods sentence prints no counts and does not say whether the figure is pooled or averaged over scans, so the two are not shown to be the same quantity.
- Sections. The printed ranges (7,931 to 14,815 and 14,816 to 27,904) give 34.47% and 65.53%. The text says "approximately 35%" and "65%". The split is worded as approximate.
- Synaptic clefts. 186 million plus 337 million is 523 million, printed as 524 million. Rounding to whole millions allows this gap.
- Timeline. The structural stack is dated 21 March 2018 (P83), after the perfusion on 16 March 2018 (P87). Counting from the printed birth date of 19 December 2017, 21 March is P92 and P83 is 12 March. The other four dates match their ages. No kernel check tests dates against ages.
- Imaging end. The main text gives scans up to P81 and the timeline ends imaging at P80. The one-day gap is inside the tolerance of the matched comparison for whole numbers.
- Denominator "1.412". The second synapse sentence prints a decimal point where the first prints 1,412. This is a typographic difference with no separate value to test.

## Limitations & Scope of Verdict

The verdict covers arithmetic on numbers printed in the text and one figure legend. It does not cover Extended Data Tables 1 to 3, the supplementary files, the figures or the released data, none of which were retrieved. Estimates such as the number of unique imaged neurons and the accuracy of the cell matching depend on data that are not printed. The two findings show that printed numbers disagree with each other. They do not establish which number is correct or why, and they do not bear on the quality of the dataset.
