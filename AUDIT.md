# Audit router errors by channel

## Scope and provenance

Audit of the 60 held-out tickets from the accepted Lesson 11 comparison. Both frozen predictions are reused, not recomputed. Channel is the existing web/mobile metadata, joined once by unique ID with exact text and true-label equality. The held-out bytes matched the accepted Git blob. No training access, retraining, tuning, relabeling or split changes.

Accepted checkpoint: `6061549202d817f51f0d70a0e72b881a90e3fb5d`. Joined payload SHA-256: `4ed9072391903db71a03fb059384a2bd48b03750d0ab61cb570f05726fd7919f`.

## Error rates

Error rate = wrong / total. Overall rate uses summed counts, not the mean of channel rates. Channel delta = 100 × (channel rate − overall rate); gap = 100 × (mobile rate − web rate), in percentage points. Differences use unrounded fractions.

| Router | Channel | Wrong / total | Error rate | Delta (pp) |
|---|---|---:|---:|---:|
| rule | web | 22/39 | 56.41% | -10.26 |
| rule | mobile | 18/21 | 85.71% | +19.05 |
| rule | overall | 40/60 | 66.67% | — |
| bayes | web | 11/39 | 28.21% | -0.13 |
| bayes | mobile | 6/21 | 28.57% | +0.24 |
| bayes | overall | 17/60 | 28.33% | — |

Rule mobile–web gap: +29.30 pp (18/21 versus 22/39). Bayes gap: +0.37 pp (6/21 versus 11/39). The pre-measurement prediction of a larger rule gap is supported. Both groups reconcile to 60 tickets, 40 rule errors and 17 Bayes errors.

## Word-count distributions

Count unique normalized whole words using vectors.tokenize() and a set, preserving the earlier project convention. Population SD divides squared deviations by n before taking the square root. Common inclusive bins have width three; each histogram character represents one ticket.

| Channel | n | Mean | Median | Population SD | Min | Max |
|---|---:|---:|---:|---:|---:|---:|
| web | 39 | 11.2051 | 11 | 2.7752 | 6 | 17 |
| mobile | 21 | 4.8571 | 5 | 1.6413 | 1 | 8 |

### error-rates.txt

```text
Error rates by channel and frozen router
Scale: 0 to 100%; one # represents approximately 2 percentage points.
Bars rounded to nearest character; exact rates from integer counts.
                 0%        20%       40%       60%       80%      100%
web     rule  |############################                      | 22/39 = 56.41%; delta from overall -10.26 pp
web     bayes |##############                                    | 11/39 = 28.21%; delta from overall -0.13 pp
mobile  rule  |###########################################       | 18/21 = 85.71%; delta from overall +19.05 pp
mobile  bayes |##############                                    | 6/21 = 28.57%; delta from overall +0.24 pp
overall rule  |#################################                 | 40/60 = 66.67%
overall bayes |##############                                    | 17/60 = 28.33%
rule: mobile minus web = +29.30 pp
bayes: mobile minus web = +0.37 pp
```

### web-histogram.txt

```text
web held-out word-count histogram (n=39)
Unique normalized words; bins are inclusive, width 3; one # per ticket.
Mean=11.205128; median=11.000000; population SD=2.775160
Minimum=6; maximum=17
  0-2   |  (0)
  3-5   |  (0)
  6-8   | ##### (5)
  9-11  | ################### (19)
 12-14  | ########## (10)
 15-17  | ##### (5)
Histogram total: 39/39
```

### mobile-histogram.txt

```text
mobile held-out word-count histogram (n=21)
Unique normalized words; bins are inclusive, width 3; one # per ticket.
Mean=4.857143; median=5.000000; population SD=1.641304
Minimum=1; maximum=8
  0-2   | # (1)
  3-5   | ############# (13)
  6-8   | ####### (7)
  9-11  |  (0)
 12-14  |  (0)
 15-17  |  (0)
Histogram total: 21/21
```

## Observed facts

All 21 mobile tickets have at most eight unique words; 34 of 39 web tickets have at least nine. Web peaks at 9–11 words (19/39); mobile peaks at 3–5 (13/21). Web has a wider range and greater absolute spread. The only shared occupied bin is 6–8. The mobile histogram has one ticket in 0–2; the web upper bin contains five tickets. These distributions describe length, not causal effects.

Selected retained errors (not new predictions):

| ID | Channel | Unique words | Wording | Expected | Rule | Bayes |
|---|---|---:|---|---|---|---|
| T040 | mobile | 6 | switched plans and got hit twice | billing | other | billing |
| T277 | mobile | 3 | cancel pro asap | billing | other | billing |
| T256 | mobile | 6 | paid for pro, still shows free | billing | other | billing |
| T010 | mobile | 3 | attachments wont download | technical | other | other |
| T185 | mobile | 4 | google button doesnt work | account | other | technical |
| T002 | web | 15 | Can I pay for the Team plan by bank transfer instead of a credit card? | billing | other | billing |
| T232 | web | 13 | How do I set a new password if I originally signed up with Google? | account | account | other |

## Hypotheses and confirming tests

**Keyword coverage.** T040 uses “got hit twice” for billing; T277 uses “cancel pro asap”; T256 uses “paid for pro”. All three are mobile billing tickets routed to other by rules but correctly by Bayes. This is consistent with keyword coverage favoring more explicit web-style wording, not proof of how the rules were designed. T002 shows that longer web wording can also miss rule vocabulary. Confirming test: on retained texts, inspect frozen rule conditions and count applicable category-specific patterns by channel within true categories, including fallback and correct cases. Compare coverage and errors without executing or changing the router.

**Shorter or abbreviated messages.** T010 and T185 contain three and four unique words respectively; both systems miss the true category. Less context could reduce informative statistical evidence. However Bayes errors are 6/21 mobile versus 11/39 web, so the aggregate data do not establish a meaningful mobile disadvantage for Bayes. T232 is a longer web error for Bayes despite the correct rule prediction. Confirming test: compare retained errors within the shared 6–8 word bin and matched true categories; report denominators and sparse cells. A separately collected independent evaluation could improve coverage of matched lengths. No new evaluation is performed here.

Neither hypothesis proves causation or intentional bias. Unequal channel sizes and possible category composition differences limit inference; small groups alone do not explain the observed gap.

## Validation and preservation

Phase A recorded 238/238 baseline tests, 24/24 synthetic audit tests and 262/262 full regression tests. Guarded tests opened neither dataset. The single authorized metadata read opened held-out data once and training data zero times. Both frozen predictions and all original 32 tracked files were preserved. Phase B uses retained artifacts only and does not rerun tests or classifiers.

Commands for reviewing retained evidence from the repository root:

```bash
(cd outputs/unit-04/lesson-01 && shasum -a 256 -c SHA256SUMS)
cat outputs/unit-04/lesson-01/dataset-access-audit.txt
cat outputs/unit-04/lesson-01/error-rates.txt
cat outputs/unit-04/lesson-01/web-histogram.txt
cat outputs/unit-04/lesson-01/mobile-histogram.txt
```

The generated charts and joined artifact are retained in `outputs/unit-04/lesson-01/`; chart contents are embedded above for review. Required commit message: `Audit router errors by channel`. Commit and push require separate CTS Stamp 2.

## Risks

### Bias risk

Mobile users bear likely delays from incorrect routing: rule mobile 18/21 (85.71%), web 22/39 (56.41%), gap 29.30 percentage points. Keyword coverage is a hypothesis, not proven causation. Gender Shades reported up to 34.7% error for darker-skinned women versus 0.8% for lighter-skinned men (33.9 pp); incorrect classification may disproportionately harm the former group. Amazon reportedly penalized resumes containing “women’s”, potentially reducing interview opportunities. Historical male-dominated training data is a hypothesis; inspect training composition and compare otherwise identical resumes with and without the wording.

Proposed mitigation: use the existing Bayes classifier rather than the rule router. Retained Bayes results: mobile 6/21 (28.57%), web 11/39 (28.21%), gap 0.37 pp. On independent future data require lower mobile error, smaller absolute channel gap and no increase in web error relative to rules on the same evaluation population. No new evaluation or deployment occurred.

### Privacy risk

Samsung engineers reportedly submitted confidential code to an external chatbot. Code can directly disclose proprietary information and permit inference of internal architecture when combined with other sources. This does not establish public release or unauthorized access.

The course tickets are fictional. An email-shaped string or long digit run is a signal, not proof of a real identity or breach. Joining ticket details with account records could reveal identity and account activity. No such join was performed.

Training-only inspection: 240 unique tickets; accepted Git blob verified. Counts below are affected tickets, not occurrences. Long digit run means seven or more consecutive decimal digits.

| Signal | Before | After in-memory redaction |
|---|---:|---:|
| at | 0/240 | 0/240 |
| email | 0/240 | 0/240 |
| digits | 0/240 | 0/240 |
| union | 0/240 | 0/240 |

Automated contextual screening (affected tickets, not confirmed disclosures):

- account identity reference: 25/240.
- credential reference: 10/240.
- financial reference: 24/240.
- business sensitive reference: 6/240.
- possible explicit secret: 0/240.
- possible phone: 0/240.
- possible name or address: 0/240.

These categories identify references or possible explicit details, not verified personal identities or confidential business facts. The email and digit counts establish only detectable patterns. No exhaustive human contextual review was performed; names, addresses, secrets and business details may be missed or falsely flagged. No raw examples retained.

Proposed privacy mitigation: redact email-shaped strings and long digit runs before external AI processing. Require zero detectable email patterns and zero long digit runs after filtering, with all 240 tickets preserved. The in-memory demonstration does not eliminate all identifiers or inference risks. Original data unchanged; no external transmission.

Validation: synthetic worksheet passed; 262 existing regression tests passed under dataset guard. Original attempt opened training once but failed at terminal review; authorized recovery opened training once more. Total training opens: two; held-out opens: zero. Original regression evidence reused. Required commit: `Add bias and privacy risks`.

## Transparency, accountability and work risks

### Decision evidence

Selection: lowest retained mobile ID for which the rule router was wrong and Bayes correct. This is a deliberately illustrative disagreement, not a random sample or new evaluation. Fictional ticket T025: 'keeps closing on iphone'. Expected: technical.

Exact `route_with_trace` output: `('other', ['other_default'])`.

Exact `bayes_classify` output: `{'prediction': 'technical', 'confidence': {'account': 0.07333031711791835, 'billing': 0.3585842530152314, 'other': 0.06502462260698458, 'technical': 0.5030608072598658}}`.

The rule trace exposes successful rule identifiers in firing order. Source inspection explains priority and fallback; the trace alone does not list all rejected conditions or matched words. Here the fallback indicates no earlier rule returned a category. Bayes exposes a prediction and normalized model scores, derived from category priors and smoothed presence likelihoods for known distinct query words. Unknown words are ignored. These scores are inspectable numerical evidence, not calibrated correctness probabilities or a complete causal explanation. Both outputs reproduce retained predictions. A trace shows the computation, not whether the label, rules, training population or decision are fair or correct.

Prior audit preserved: mobile mean unique words 4.86 versus web 11.21; mobile wording is shorter and may be abbreviated. Rule errors: mobile 18/21 (85.71%), web 22/39 (56.41%), gap 29.30 pp. Bayes: mobile 6/21 (28.57%), web 11/39 (28.21%), gap 0.37 pp. Less mobile evidence is a plausible explanation for uncertainty, not proven cause of the smaller gap. No aggregate classifier evaluation repeated.

### Contestability and accountability

A misrouted customer may face delay. The service should disclose the assigned team, original message and relevant rule or score evidence in understandable form, without exposing other customers' data. The customer needs the intended category criteria and a way to correct wording or challenge routing. Provide a reachable human support contact, a tracked review request, reassignment and notice of the outcome. The deploying organization investigates, corrects the decision and makes amends for harm; the software is not accountable.

Moffatt v. Air Canada, 2024 BCCRT 149: the chatbot incorrectly advised that a bereavement discount could be requested after travel. The customer relied on that advice, paid regular fares and was refused a partial refund. The customer retained a screenshot and correspondence; the applicable fare policy and receipts were relevant evidence. A human review should reconcile the conflicting advice, correct the fare and explain the outcome. The customer pursued the airline and ultimately the British Columbia Civil Resolution Tribunal. The tribunal found negligent misrepresentation by Air Canada and awarded CAD 650.88 in damages, plus interest and fees. Air Canada, not its chatbot, was responsible. Source: https://www.canlii.org/en/bc/bccrt/doc/2024/2024bccrt149/2024bccrt149.html (paras. 13–32, 40–43).

### Work risk: Klarna

Klarna reported on February 27, 2024 that its assistant handled 2.3 million conversations, about two-thirds of service chats, with workload equivalent to 700 full-time agents and resolution time under two minutes versus 11 previously. These are company claims, not independent measurements or proof of 700 layoffs.

Task replacement: routine customer questions and standard refund/return support handled end-to-end by automation instead of human agents. Task change: remaining agents may handle more complex disputes, escalations, checking and correcting AI responses, requiring more judgment and different skills. These are plausible changes, not independently verified worker outcomes.

Worker mitigation: paid training and supported reassignment to exception handling. Assess the same cohort before training and within 60 days afterward using a fixed ten-case rubric; proficiency means at least nine correct resolutions including required escalations. Success requires at least 90% of all enrolled workers meeting proficiency afterward and improvement over baseline; missing assessments count as not proficient. Record numerator, denominator and both rates. This is a proposed check, not an observed result.

Source: https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/ ; task examples: https://openai.com/index/klarna/ .

Validation: 262 existing regression tests passed; existing audit report reproduced from retained evidence; one controlled training read and zero held-out reads by diagnostic code. No router, dataset or evaluation logic changed.
