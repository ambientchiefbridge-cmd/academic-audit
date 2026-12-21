# Audit Report: Short- and long-term outcome evaluation of a university-based opioid overdose education and naloxone distribution (OEND) program

- Work ID: `psyc-pmc13778107`
- Track: `psych-behavior`
- DOI: `10.3389/fpubh.2026.1957589`
- PMCID: `PMC13778107`
- Journal: Frontiers in public health

## Target Work & Canonical Source Anchors

- `pmc_pmc13778107` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13778107&retmode=xml` (SHA-256: `9a76fb016820f5c568f385fa31edc4832accadf5c4fcc3893347e2727fd8b003`)

The target reports a long-term outcome evaluation of an undergraduate opioid overdose education and naloxone distribution program. Trainees completed baseline, two-week and six-month surveys. The article analyses seven outcomes with linear mixed-effects models, comparing pre-COVID and during-COVID training contexts. The JATS metadata give receipt on 2026-08-03, acceptance on 2026-10-05 and publication on 2026-11-04. The audited tables are Table 1 (outcome measures, text only), Table 2 (baseline characteristics, N = 532) and Table 3 (adjusted marginal means with 95% confidence intervals, and p values). The article carries eight figures and a supplement with Supplementary Tables 1 and 2. The supplement was not retrieved.

## Audited Claims & Verbatim Quotes

The audited items are the baseline counts and percentages in Table 2, the printed p values for time, training context and their interaction in Table 3, and the text summary of those p values. The Results text states, for example, that knowledge changed over time "(p < 0.001, Table 3)" and that the intention outcome decreased between two weeks and six months "(p = 0.006, Table 3, Figure 8)". The Table 2 base is stated as "Training context and participant characteristics at baseline ( N = 532)", with a footnote stating that percentages for race, ethnicity and age "are based on 528 non-missing observations", and that personal experience is "based on 531 non-missing observations." Locators for each count row are stored in `proof.json`.

## Deterministic Forensic Verification

Nine substantive checks were run and sealed, one for each count block of Table 2: training context, prior naloxone training, personal overdose experience, priority student group, class, gender, race, ethnicity and age. Each check is a denominator conservation check: the subgroup counts are compared with the stated base, and the base is bound to the printed caption or footnote. All nine blocks sum exactly to their bases (532, 531 or 528). Because every sibling block in the table was run, no failure was found in the table. Race, ethnicity and age use the 528 base printed in the footnote, so the four trainees outside that base are accounted for by the printed footnote and do not create a shortfall in this check.

The printed percentages were recomputed by hand for all 27 cells. Each reproduces to one decimal. For example, 385 of 532 is 72.37 percent (printed 72.4), 147 of 532 is 27.63 percent (printed 27.6), 399 of 531 is 75.14 percent (printed 75.1), and 268 of 528 is 50.76 percent (printed 50.8). The verdict for the nine sealed checks is REPRODUCED_CLEAN.

The Table 3 means were compared with their intervals. For all 40 printed intervals the interval midpoint lies within 0.005 of the printed mean, so the intervals are symmetric within rounding. No test statistic or standard error is printed for these models, so no kernel check binds them, and they are listed as untested.

The text p values were compared with Table 3 by hand. The knowledge, beliefs and policy-support time effects, the comfort and policy training-context effects (p = 0.028 and p = 0.046), the confidence interaction, the liability interaction (p = 0.001) and the intention time effect (p = 0.006) all agree with the table.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path from the printed counts and footnote bases through the denominator checks to the verdict. Sensitivity to the base is the only material parameter. Using the caption base of 532 for the race, ethnicity and age rows would give 50.4 percent for White trainees (printed 50.8), 84.4 percent for non-Hispanic trainees (printed 85.0), 14.8 percent for Hispanic trainees (printed 15.0) and 59.0 percent for the 314 trainees aged 20 or younger (printed 59.5). The printed percentages match the 528 base instead, so the footnote base is the one reproduced. For personal experience, the 531 base reproduces the printed 75.1 and 24.9 percent, while a base of 532 would give 75.0 and 24.8 percent. No printed value would need to change for the verdict to hold.

## Falsification Checks & Alternative Explanations

The alternative explanation for a sum that does not match a stated base is a different denominator. Each block was tested against both the caption base of 532 and the footnote bases of 528 and 531. The footnote bases are the bases that reproduce the printed percentages, so they are the ones used. Alternative explanations for the Table 3 intervals, such as a different interval method, cannot be tested without the model output, which is in the unretrieved supplement.

The printed figures contain a presentation point. In Table 3 the training-context p value for confidence is 0.006, which is below 0.01, but it carries no asterisk, while the table footnote defines two asterisks for p at or below 0.01. This is a presentation point only, and it does not change any computed result. The Results text does not discuss the training-context main effect for confidence, so the missing asterisk does not affect any sentence of the text.

The Results also state that the baseline willingness score was 4.45 (SD 0.53), and that 97.6 percent of the 532 trainees took the kit. Neither figure appears in a printed table. A 97.6 percent rate corresponds to 519 of 532, but 519 is not printed, so this statement is untested.

## Limitations & Scope of Verdict

The verdict covers the nine Table 2 denominator checks and the printed content of the article's JATS XML. It does not cover the figures, the supplementary tables, the raw survey data, the trial or program registration, or the model specification beyond what the article prints. The Table 3 model estimates, standard errors and degrees of freedom are not printed, so the adjusted means and intervals are checked for internal symmetry only. The verdict makes no claim about whether the program changes behaviour; it describes what the printed counts and values reproduce. The statements above describe printed numbers and their arithmetic, and they do not characterise the authors or the program.
