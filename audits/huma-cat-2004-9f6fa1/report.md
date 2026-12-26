# Audit Report: French subject clitics are not agreement markers

- Work ID: `huma-cat-2004-9f6fa1`
- Track: `humanities`
- DOI: `10.1016/j.lingua.2004.02.002`
- PMCID: ``
- Journal: Lingua

## Target Work & Canonical Source Anchors

The canonical source is the open-access author-produced PDF `pdf_huma-cat-2004-9f6fa1` (`oa_pdf`, `https://eprints.whiterose.ac.uk/id/eprint/10749/2/de_catc1.pdf`, SHA-256 `6dbdb8577c54f8d7046f2ba7da0bc085ce0349ad7482ad5989f070f1b1d25119`). The PDF is 31 pages. Its first page is a repository cover page that cites the published version as De Cat (2005), Lingua 115(9), pp. 1195-1219. Page 2 carries the title "French subject clitics are not agreement markers" and the single author, Cecile De Cat, University of York. These match the cached work title and author.

The article is a theoretical linguistics paper. It tests predictions of a morphological analysis of French subject clitics against three sources of counts: a corpus of adult spoken French (the York and Cat corpora, reported as 108 and 36 half-hour sessions), a judgement elicitation task with 14 native speakers, and a 4,030-clause sample of corpus clauses. The only printed counts that can be recomputed are in Table 2 (inversion of subject clitic and verb in root clauses, six rows) and in the running text of Section 2.4.2.1 (the elicitation results). The corpora, the elicitation recordings and the supplementary material were not retrieved, so no count could be checked against the underlying data.

## Audited Claims & Verbatim Quotes

Table 2 is printed on PDF page 7. Its wh-question block reads: "Belgium 8% (59) 40% (308) 53% (408) 775 Canada 27% (200) 1% (4) 72% (536) 740 France 25% (229) 2% (18) 73% (656) 903". Its yes/no block reads: "Belgium 96% (1900) 2% (45) 2% (38) 1983 Canada 61% (1616) 21% (567) 17% (462) 2645 France 98% (2133) 0% (0) 2% (45) 2178". The three columns are No inversion, Inversion and Locutionary, and the printed totals are the row sums.

The running text states the following claims that carry a number. Section 2.4.2.1 reads: "The option where the XP expressing the subject is resumed by a clitic was accepted only 4.7% of the time (corresponding to 6/126 answers - distractors excluded)". Section 2.2 of the text, on Table 2, says inversion is used "in wh-questions in Belgian French only (in 40% of cases)" and "in yes/no-questions in Canadian French only (in 21% of cases)". Section 2.4.2.2 reports "Out of 28 expected responses (i.e. testing two such sentences), 9 were blank" and "only 1/19 corresponded" to the string under test.

## Deterministic Forensic Verification

Rows run: 18 percentage cells in Table 2 (9 in the wh-question block, 9 in the yes/no block), the 6 row sums that must equal the printed totals, and one percentage in the running text (4.7%). Rows sealed: 3 checks in total. Two are REPRODUCED_CLEAN checks, one for each Table 2 block. One is a CONTINGENCY_MARGIN_IMPOSSIBILITY check for the 4.7% value. Printed values are the counts and totals read from the PDF text layer. Derived values are each count divided by its printed total, multiplied by 100, and rounded half-up to the printed decimals. Each derived value was computed in code, not read from a figure.

Row sums: wh-question rows Belgium 59 + 308 + 408 = 775, Canada 200 + 4 + 536 = 740, France 229 + 18 + 656 = 903. Yes/no rows Belgium 1900 + 45 + 38 = 1983, Canada 1616 + 567 + 462 = 2645, France 2133 + 0 + 45 = 2178. All six sums equal their printed totals.

Percentages: all 18 Table 2 cells reproduce at the printed integer precision. Two cells sit close to a rounding boundary and still round to the printed value: Canada yes/no No inversion 17% (462) is derived as 17.47, 0.03 below the 17.5 boundary, and Canada yes/no Inversion 21% (567) is derived as 21.44, 0.06 below the 21.5 boundary. France wh-question Locutionary 73% (656) is derived as 72.65, 0.15 above the 72.5 boundary, and it rounds up. No other cell is within 0.15 of a boundary.

Failing value: the running text prints 4.7% for 6 of 126 answers. Derived, 6/126 is 4.762%. At one decimal, half-up and half-even rounding both give 4.8. The printed 4.7 differs from 4.762 by 0.062, which is outside the 0.05 half-unit at one decimal. The printed value equals 4.762 truncated to one decimal. This row is sealed as a finding.

Consistency with the running text: 40% (308 of 775, derived 39.7, rounds to 40) and 21% (567 of 2645, derived 21.4, rounds to 21) match the Table 2 cells they cite. The printed 28 expected responses minus the 9 blanks gives 19, which matches the printed denominator of 1/19. The printed 14 informants times 9 test conditions gives 126, which matches the printed denominator.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed value and the stated count are 6 and 126. Under standard rounding, that pair gives 4.8, not 4.7. The printed 4.7 is what truncation gives. For half-up rounding of 6 divided by some denominator to give 4.7, the denominator would need to be 127, 128 or 129 (derived values 4.72, 4.69 and 4.65). None of these is printed, and the design gives 126. Changing the numerator does not help: 5/126 gives 3.97 and 7/126 gives 5.56.

The size of the discrepancy is 0.062 percentage points against a rounding tolerance of 0.05. Read against the printed quantity, the statement that the option was "accepted only" 4.7% of the time is unchanged at either 4.7 or 4.8. The sealed impact rating is tier 3 (minor rounding), with no effect on the headline claim, which concerns the presence of inversion and clitic doubling in corpus and elicitation data rather than this percentage.

## Falsification Checks & Alternative Explanations

For the two Table 2 blocks, the claim is that the printed counts and percentages are internally consistent. The methods statement in the paper says Table 2 "gives an overview of the distribution of subject clitic-verb inversion in matrix clauses in yes/no questions and wh-questions across dialects", and that non-root clauses and certain wh-questions were excluded before counting, with est-ce que questions kept in a separate column. The exclusions are applied before the printed totals, so each row's total is the count after exclusion. The row sums reproduce, so no unprinted exclusion is needed to explain them.

For the 4.7% value, the benign alternatives were rerun in code. The paper prints the denominator 126, so a different denominator is only a hypothesis. The values 127, 128 and 129 would reproduce the printed 4.7, but none is supported by the text. The paper's footnote 12 on the same page concerns informants choosing more than one option and states no different denominator. A different count (5 or 7) does not reproduce the printed value. No correction or averaging scheme applies to a single proportion. The rerun therefore does not clear the value, and it remains a finding.

Text claims that the inversion pattern is used "in Belgian French only" (wh-questions) and "in Canadian French only" (yes/no questions) are not sealed. The printed Table 2 counts show non-zero inversion in other dialects: 4 in Canadian and 18 in French wh-questions, and 45 in Belgian yes/no questions. The paper describes the patterns as productive, which is an interpretive term that no kernel check tests, so the conflict between "only" and these printed counts is recorded here as an unsealed observation, with the reason stated.

Unsealed items: the 4,030-clause sample and the 1/19 elicitation response are reported only as printed. No percentage or total is printed for either that could be recomputed. The 108 and 36 corpus sessions are printed counts with no total to reconcile.

## Limitations & Scope of Verdict

The verdict covers only the printed numbers in the author-produced PDF. The published Lingua version was not retrieved, so the check cannot establish whether the 4.7% value was corrected in print. The corpus data and the elicitation responses were not retrieved, so no count in Table 2 was checked against underlying transcriptions. Statements that inversion is productive, that a clitic is obligatory with individual-level predicates, and that the morphological analysis is untenable are theoretical arguments, and no deterministic check applies to them.

The verdict is FINDING_CONFIRMED on one tier 3 rounding discrepancy in running text. Two Table 2 checks reproduce. The scope of the result is the printed numbers listed above, and nothing else in the article was tested.
