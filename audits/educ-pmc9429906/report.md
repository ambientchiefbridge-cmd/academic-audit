# Storytelling as a Tool to Enhance Conceptual Knowledge in Cell Biology

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC9429906/) published in Journal of microbiology & biology education (2022, [DOI 10.1128/jmbe.00308-21](https://doi.org/10.1128/jmbe.00308-21)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The course used stories to connect cell biology concepts. Students rated their confidence and answered content questions before and after each of three modules. The distinction between the two outcomes matters because the abstract characterizes both gains and supplies a different probability bound for each. The results paragraph repeats the accuracy comparison, so the abstract and body describe one test.

## Audited Claims & Verbatim Quotes

The central comparison checked here is Knowledge accuracy before and after. The article gives “F (1,12) = 14.5, P < 0.002].”. The following 3 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- Confidence before and after the assignment. F(1, 13) = 47.8, reported p <0.001, calculated p 1.063e-05. Compatible.
- Knowledge accuracy before and after. F(1, 12) = 14.5, reported p <0.002, calculated p 0.0024938. Outside rounding (0.0024642 to 0.0025238).
- Change in accuracy by module. F(2, 24) = 1.5, reported p >0.25, calculated p 0.24332. Compatible.

## Deterministic Forensic Verification

For each F statistic I used the upper tail with the numerator and denominator degrees of freedom in their reported order. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

The accuracy statistic has one numerator and twelve denominator degrees of freedom. Squaring a two-sided t statistic with twelve degrees of freedom gives the same reference distribution. Taking the square root of 14.5 gives about 3.81. The resulting probability exceeds the stated limit even though it represents strong evidence of change under this model.

## Counterfactual Mechanism & Sensitivity Analysis

The article uses a strict inequality. Rounding the probability to three decimal places leads to a displayed value of 0.002, which could explain the text if the number were intended as an equality. Replacing the upper bound with 0.003 accommodates the full rounding interval. The analogous confidence calculation remains below 0.001.

The reported accuracy bound is too strong. The probability still falls below 0.01 and the evidence of a pre-post gain remains. A within-course gain by itself does not isolate a causal effect of storytelling.

## Falsification Checks & Alternative Explanations

The methods describe repeated measurements with module and time within participants and year between participants. The paired tests by module analyze a different set of contrasts. Correcting for multiple comparisons could raise the probability but cannot justify a tighter upper bound. The repeated accuracy statement in the abstract and results was counted once. The printed module interaction bound is consistent with its F statistic.

## Limitations & Scope of Verdict

Table 3 gives individual module t statistics without their row-specific degrees of freedom. The pooled tests supply both degrees of freedom explicitly and are the ones used here. The separate attitude survey and the supplementary instructional materials were outside this statistical comparison. Without paired responses and the pattern of missing scores, the changes in the two outcomes cannot be reconstructed student by student.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.
