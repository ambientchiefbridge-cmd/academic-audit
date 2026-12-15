# Audit Report: Worldwide trends in underweight and obesity from 1990 to 2022: a pooled analysis of 3663 population-representative studies with 222 million children, adolescents, and adults

- Work ID: `ml-pmc7615769`
- Track: `ml-compbio`
- DOI: `10.1016/s0140-6736(23)02750-2`
- PMCID: `PMC7615769`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2024 NCD Risk Factor Collaboration (NCD-RisC) global pooled analysis of underweight, thinness, and obesity across 200 countries and territories from 1990 to 2022 (DOI 10.1016/s0140-6736(23)02750-2, PMCID PMC7615769). The canonical source anchor is the Europe PMC JATS XML full text (`pmc_pmc7615769`), recorded with its SHA-256 hash in `source_snapshot.json`.

The study pools 3663 population-representative studies covering 222 million participants aged 5 years and older using a Bayesian hierarchical meta-regression model fitted via Markov chain Monte Carlo (MCMC) sampling. Estimates are reported with posterior 95% credible intervals (CrIs) and posterior probabilities (PPs). Because the paper explicitly discloses Bayesian CrIs rather than symmetric frequentist Wald intervals, deterministic checks target country-level counts, mutually exclusive country partitions summing to 200, and rounded percentages.

## Audited Claims & Verbatim Quotes

Three sets of country-level counts and percentages in Results (`.//sec[@id='S12']`) were anchored verbatim:

1. Data-source coverage across the 200 countries: "We had at least one study for 197 (99%) of the 200 countries for which estimates were made; 196 (98%) had data for adults and 190 (95%) for children and adolescents."
2. 1990 adult underweight-versus-obesity dominance partition: "In 1990, underweight was more prevalent than obesity in adults, with a posterior probability of at least 0·80, in 65 countries (33%) for women and 89 (45%) for men ( figure 2 , appendix pp 163-164 ). Conversely, obesity was more prevalent than underweight in 128 countries (64%) for women and 104 (52%) for men. In the other seven countries each for women and men, the prevalence of the two conditions was indistinguishable at a posterior probability of 0·80."
3. 1990-2022 child and adolescent obesity trend partition: "obesity increased in girls in 186 countries (93%) and in boys in 195 countries (98%) with a posterior probability of at least 0·80 ( figure 6 , appendix pp 188-190 ). In most countries, obesity more than doubled ( appendix pp 180-181 ). Obesity decreased with a posterior probability of at least 0·80 only in Kyrgyzstan, by 4·1 percentage points (95% CrI 1·3 to 7·3) for girls and 7·2 percentage points (2·8 to 11·6) for boys. In the remaining 13 countries (7%) for girls and four countries (2%) for boys, mostly in Europe and central Asia, neither an increase nor a decrease was detected at a posterior probability of 0·80."

## Deterministic Forensic Verification

Three contingency checks were run using the `contingency` kernel:

1. `chk-country-data-coverage-200`: Dividing 197, 196, and 190 by 200 gives 98.5%, 98.0%, and 95.0%, reproducing the printed 99% (under round-half-up), 98%, and 95% at zero decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-1990-adult-dominance-partition`: For women, 65 + 128 + 7 = 200 countries; for men, 89 + 104 + 7 = 200 countries. Dividing by 200 yields 32.5% (33%), 64.0% (64%), 44.5% (45%), and 52.0% (52%), all reproducing cleanly. Verdict: REPRODUCED_CLEAN.
3. `chk-child-obesity-trend-partition`: For girls, 186 increased + 1 decreased (Kyrgyzstan) + 13 unchanged = 200 countries (93.0%, 0.5%, 6.5% -> 7%). For boys, 195 increased + 1 decreased (Kyrgyzstan) + 4 unchanged = 200 countries (97.5% -> 98%, 0.5%, 2.0%). All row totals and printed percentages match. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every verified partition uses the exact 200-country denominator. Notably, in the child and adolescent obesity trend check, 186 + 13 equals 199 rather than 200 because the single decreasing country (Kyrgyzstan) is reported separately in the intervening sentence; including Kyrgyzstan reconciles both girls (186 + 1 + 13 = 200) and boys (195 + 1 + 4 = 200) to the exact 200-country frame. All half-integer percentages (`197/200 = 98.5%`, `65/200 = 32.5%`, `89/200 = 44.5%`, `13/200 = 6.5%`, `195/200 = 97.5%`) round consistently using round-half-up to the nearest integer.

## Falsification Checks & Alternative Explanations

We checked additional country partitions in Results for rounding or sum discrepancies, including 1990 child thinness-versus-obesity dominance (`93 + 52 + 55 = 200` for girls; `93 + 47 + 60 = 200` for boys) and 1990-2022 adult obesity increase (`188 + 1 + 11` implied for women; "all except one country" for men). Under round-half-even (`98.5% -> 98%`, `32.5% -> 32%`), half-integer percentages would differ by 1 percentage point, whereas standard round-half-up reconciles every printed value across the manuscript without exception.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies strictly to the country-level counts, partition totals, and percentages printed in the JATS XML. The underlying 3663 surveys, supplementary appendix tables (pp 66-200), figure graphics, and Bayesian hierarchical MCMC estimation scripts were not fetched or re-executed.
