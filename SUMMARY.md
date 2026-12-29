# AI101 — Course summary and next steps

## From consumer to builder
I moved from using AI outputs to constructing explicit decision logic, representing text numerically, learning from labeled examples, measuring errors and auditing consequences. The fictional support task routes messages to billing, technical, account or other. The deterministic chatbot illustrates explicit conversational rules; maze search illustrates state-space reasoning. The rule router uses ordered word conditions and a fallback. The learned Bayes classifier uses category priors and smoothed word-presence likelihoods; vectors, probability and error minimization provide the mathematical foundations. The hybrid qualifies rules on fit data, uses Bayes for unmatched or unqualified rules and defers low-score cases for review.

## Measured results
The frozen comparison used 60 held-out tickets after development on 240 labeled tickets. The rule router correctly routed 20/60 = 33.33%; Bayes correctly routed 43/60 = 71.67%. Their errors were 40/60 = 66.67% and 17/60 = 28.33%, respectively. Bayes yielded 23 more correct routes on this population.

| System | Web errors | Mobile errors | Mobile minus web (pp) |
|---|---|---|---:|
| Rules | 22/39 = 56.41% | 18/21 = 85.71% | 29.30 |
| Bayes | 11/39 = 28.21% | 6/21 = 28.57% | 0.37 |
| Hybrid (automatic only) | 9/38 = 23.68% | 10/19 = 52.63% | 28.95 |

Hybrid fit/tune split: 180/60, seed 101. Billing and technical rules qualified with 23/23 and 10/10 correct fit matches. Cutoffs 0.4, 0.6, 0.8 and 1.0 produced classifier-error-plus-review objectives 15+1=16, 7+20=27, 2+34=36 and 0+51=51. The unique minimum was 0.4. The single final hybrid evaluation retained the 180-record fit: eight correct rule routes, 30 correct classifier routes, 19 incorrect classifier routes and three reviews. Automatic accuracy 38/57 = 66.67%; automatic error 19/57 = 33.33%; population automatic error 19/60 = 31.67%; review rate 3/60 = 5.00%. Web reviews 1/39 = 2.56%; mobile reviews 2/21 = 9.52%. Reviews are unresolved, not assumed corrections. All eight rule routes were web tickets. Different fitting populations and reuse of the historical held-out population prevent a clean causal architecture comparison. These fictional samples do not guarantee future performance.

## What auditing revealed
Rules are inspectable and enforce explicit conditions but miss alternative wording. Learning captures patterns from labeled examples, but can still make errors and depends on representative data. Mobile messages averaged 4.86 unique words versus 11.21 for web. Keyword coverage and shorter context are hypotheses, not proven causes. Compare matched categories and lengths on independent data. Unequal errors may delay mobile customers; the hybrid's larger observed gap warrants caution rather than deployment. Privacy screening found account references in 25/240 training tickets, not confirmed disclosures. Redact detectable email and long digit patterns, retain records and test seeded identifiers; other inference risks remain. T025's rule fallback and Bayes technical score 0.5031 illustrate inspectability without calibrated correctness or causal explanation. Provide accessible appeals and human review; the deploying organization remains accountable. Automation may replace routine sorting and change staff duties toward exceptions and oversight; paid training and measured proficiency are proposed mitigations, not observed outcomes. See AUDIT.md, IMPACT.md and CHOICES.md for detailed evidence and success criteria. Mandatory injury escalation in a future incident system must not depend on model confidence.

## Final timeline and classification
Historical associations are illustrative, not exclusive invention dates. Search and rules are symbolic approaches; statistical learning and neural language modeling are distinct learned approaches. Hybrid methods span eras.

| Historical association | System | Evidence and capability limit |
|---|---|---|
| 1950s–1960s symbolic search | Maze BFS/DFS | Explicit states, legal moves and goal; BFS finds a shortest equal-cost route, DFS need not. Narrow: fixed search problem, no learned general skills. |
| 1960s pattern-matching conversation | Deterministic chatbot | Explicit conversational rules; narrow: bounded responses, not general understanding. |
| 1970s–1980s knowledge-based AI | Rule router | Ordered conditions and fallback; narrow: four support categories, no learning. |
| 1990s–2000s statistical ML adoption | Bayes classifier | Labeled examples, priors and smoothed likelihoods; narrow: defined classification task, no general problem-solving guarantee. |
| 2010s–present neural language modeling | Modern large language models | Learned language patterns support generation and many related tasks; broad-purpose but not established general AI. Fluency is not proof of reliable understanding, truth or unrestricted general intelligence. |
| Contemporary hybrid engineering | Hybrid router | Explicit qualified rules, learned scores and human review; narrow: bounded routing workflow, not general intelligence. |

## Next steps
AI102 is a future study path building on vectors, probabilities and error minimization, extending toward problem framing, data understanding and a standard machine-learning workflow. AI103 is a future study path building on language-model and evidence-analysis foundations, extending toward modern language-model methods and applications. Neither is claimed completed here.

## What I will carry forward
Separate fitting, tuning and measurement; retain exact numerators, denominators and reproducible evidence; report unfavorable outcomes; preserve accepted baselines; distinguish observations from hypotheses; test group effects, privacy, contestability and worker impacts. Choose rules for inspectable requirements, learning for variable patterns and human review where uncertainty or safety demands it. Independent validation and accountable oversight must precede deployment. This wrap-up matches retained measurements rather than rerunning the held-out evaluation.
