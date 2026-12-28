# AI101 - Encoding Knowledge as If-Then Rules

Author: Matthew Catania
Course: Introduction to AI Concepts & Math Foundations
Project: Support Ticket Triage
Branch: my-work
Starting version: v1.0

## 1. Understanding Rule-Based AI

With a rule-based AI system, the human establishes the
boundaries and defines the rules the system must follow
to produce the expected results.

These rules represent explicit human-written knowledge.
Instead of learning patterns from training examples,
the system follows predefined conditions and conclusions.

## 2. Conditions and Conclusions

An IF-THEN rule connects a condition to a conclusion.

For example, if the ticket text contains "refund," then
categorize the ticket as "billing."

The condition is the presence of the word "refund"
in the ticket text. The conclusion is the assignment
of the billing category.

## 3. Category Signals from Training Tickets

Only the training tickets were used to identify
the following signals.

### Billing

Selected signal: refund

Supporting tickets: T028, T110, T154, T164

Ticket T110:
"I'd like a refund for the annual plan. I bought it
yesterday by mistake."

The customer is requesting money back from a previous
purchase. This is a financial matter that should be
handled by the billing department.

Ambiguity:
A customer could request their money back without
using the word "refund." The current rule would not
recognize that wording.

### Technical

Selected signal: crash

Supporting tickets: T071, T157

Ticket T071:
"keeps crashing when i open a notebook"

The application is not functioning as expected.
The substring "crash" also matches variations such
as "crashes" and "crashing."

Ambiguity:
A customer could describe the application closing
unexpectedly without using the word "crash."
The current rule would miss that description.

### Account

Selected signal: password

Supporting tickets: T095, T117, T142, T199

Ticket T117:
"I forgot my password and the reset email never arrives."

Passwords are directly associated with authentication
and access to a customer's account.

Ambiguity:
Some customers abbreviate password as "pw," as seen
in training ticket T132. The current rule would not
recognize that abbreviation.

### Other

Supporting tickets: T013, T072, T177

Ticket T177:
"Can you add a word count to the editor?"

This is a feature request that does not contain any
of the selected category signals.

## 4. Plain-English Routing Rules

Rule 1:
IF the ticket text contains "refund,"
THEN return "billing."

Rule 2:
IF the ticket text contains "crash,"
THEN return "technical."

Rule 3:
IF the ticket text contains "password,"
THEN return "account."

Default rule:
IF none of the supported conditions match,
THEN return "other."

## 5. Input Normalization

The router converts incoming ticket text to lowercase
before checking the conditions.

This allows the same rule to recognize differences
in capitalization without requiring separate rules
for each variation.

## 6. Default Rule

The default rule ensures that the function returns
a category even when none of the predefined
conditions match.

An unmatched ticket returns "other."

This does not necessarily mean the ticket belongs
in that category. It means the current rules did
not identify a supported category.

## 7. Logic Errors and Python Exceptions

A program that successfully executes but returns
the wrong category can have a logic error.

The function executes, but its decision logic is
not configured correctly. The incorrect rule must
be identified and corrected.

For example, returning "technical" when the text
contains "refund" would be a logic error.

A Python exception occurs when the program encounters
a problem during execution that can cause it to stop
if the exception is not handled.

For example, misspelling the lower() method as
lowwer() would raise an AttributeError.

The cause of the exception must be investigated
and corrected before verifying the program again.

## 8. Manual Functional Verification

The following inputs and outputs were observed
during manual execution of the router.

### Test 1 - Lowercase billing

Input: i need a refund for my subscription
Expected: billing
Observed: billing
Result: PASS

### Test 2 - Uppercase billing

Input: I NEED A REFUND FOR MY SUBSCRIPTION
Expected: billing
Observed: billing
Result: PASS

### Test 3 - Technical

Input: My app keeps crashing when I open a note
Expected: technical
Observed: technical
Result: PASS

### Test 4 - Account

Input: I forgot my password
Expected: account
Observed: account
Result: PASS

### Test 5 - Default fallback

Input: Can you add more notebook colors?
Expected: other
Observed: other
Result: PASS

All five manual checks completed without exceptions.
Each input returned exactly one category.

The first two checks demonstrated that capitalization
did not change the classification.

## 9. Limitations of the Rule-Based System

The limitation is that the system matches predefined
patterns rather than interpreting human intent.

For example, a customer might submit the following
ticket:

"I want my money back for my subscription."

A human would recognize this as a billing request.
However, the current system would return "other"
because the message does not contain the predefined
keyword "refund" or another supported signal.

The router matches surface text rather than
understanding the meaning behind the message.

## 10. Development and Verification

The implementation uses plain substring conditions
and lowercase normalization.

Individual held-out test tickets were not inspected
or used to develop the routing rules.

The manual checks verify the intended behavior of
the implemented rules. They do not establish the
overall classification accuracy of the system.

## Ordering Rules and Checking Coverage

### Explicit Priority

The first matching rule wins:

1. Billing
2. Technical
3. Account
4. Other (fallback)

The existing order was retained intentionally after inspecting
all 240 training tickets.

Billing takes precedence when payment or charge problems also
mention technical errors or account information. Technical
precedence over account remains unchanged to preserve established
routing behavior.

### Observed Training Conflicts

| Ticket | Matching rules | Current winner | Decision |
|---|---|---|---|
| T147 | billing, account | billing | Unexpected charge |
| T230 | billing, technical | billing | Payment method problem |
| T272 | billing, account | billing | Charge transfer request |

Moving account ahead of billing would change the first and third
conflicts. Moving technical ahead of billing would change T230.

No technical-versus-account conflict was observed in the training
dataset. No rule reordering was necessary.

### Rule Reachability

| Rule | Matches | First-match wins | Preempted |
|---|---:|---:|---:|
| Billing | 29 | 29 | 0 |
| Technical | 14 | 13 | 1 |
| Account | 38 | 36 | 2 |

Each named category produced at least one result on the training
data. No named category rule was observed to be unreachable.

Broad keywords such as account and error can overlap with billing
signals. The three observed conflicts support retaining billing
precedence.

The authentication-code condition matched two training tickets
without existing account keywords. Both routed to account.
No cross-category compound overlap was observed.

### Coverage Measurement

Run:

    python3 -B router.py

The reporting entry point loads only the training split and
calls the existing route() function for each ticket.

collections.Counter records the routing outcomes.

The measurement-only marker other-default represents tickets
returned as other. It does not change the public router output.

Pre-implementation audit results:

| Outcome | Count |
|---|---:|
| Billing | 29 |
| Technical | 13 |
| Account | 36 |
| Other-default | 162 |
| Total | 240 |

Expected post-implementation counts remain identical because the
classification conditions and rule order are unchanged.

Fallback examples include T005, which describes a discount-code
problem without a supported billing keyword.

The fallback demonstrates that the existing rules do not recognize
every possible way a customer describes a request.

Coverage describes routing outcomes and does not measure
classification accuracy.

Held-out evaluation tickets were not loaded or analyzed.

## U03-L06 — Nearest-neighbor classification

Date: December 27, 2026

### Learning concepts

A nearest-neighbor classifier compares a new ticket
against labeled training examples instead of using
manually written category routing rules.

Cosine similarity measures vector direction.
Repeated words can affect the similarity score because
bag-of-words vectors contain word counts.

For k=1, the nearest training example determines
the predicted category. For larger k, the selected
neighbors vote on the predicted category.

Vote share is calculated by dividing the winning
category's vote count by k. It is not a calibrated
probability that the prediction is correct.

When category votes tie, the nearest example belonging
to a tied leading category determines the prediction.

Equal similarity scores are ordered by ticket ID.
An all-zero similarity result is explicitly identified
in the trace because there is no nonzero similarity
evidence supporting the prediction.

### Hand calculation

Vocabulary: account, failed, payment, refund

Query: payment failed
Query vector: [0, 1, 1, 0]

A: payment failed
Vector: [0, 1, 1, 0]
Category: Billing
Cosine: 2 / (sqrt(2) * sqrt(2)) = 1

B: payment payment failed
Vector: [0, 1, 2, 0]
Category: Technical
Cosine: 3 / sqrt(10) = approximately 0.948683

C: payment failed refund
Vector: [0, 1, 1, 1]
Category: Technical
Cosine: 2 / sqrt(6) = approximately 0.816497

D: payment refund
Vector: [0, 0, 1, 1]
Category: Billing
Cosine: 1 / 2 = 0.5

E: account payment
Vector: [1, 0, 1, 0]
Category: Technical
Cosine: 1 / 2 = 0.5

Ranking: A, B, C, D, E

k=1: Billing, 1/1 votes, 100% vote share.
k=2: Billing, 1/2 votes, 50% vote share.
The tied vote is resolved using neighbor A.
k=5: Technical, 3/5 votes, 60% vote share.

The owner completed the mathematical worksheet before
implementation. Runtime results matched the calculations.

### Demonstration observations

The duplicate water bill ticket was classified as billing
for both k=1 and k=5. The account access ticket was
classified as account for both values of k.

The service request form error was classified as technical
for both values of k. However, its five-neighbor vote
contained three technical, one account and one billing
example. The larger neighborhood exposed disagreement
that was not visible from the single nearest neighbor.

These examples illustrate learned category relationships
and the value of diagnostic traces. They do not establish
held-out accuracy or justify selecting an optimal k.

### Limitations and data boundaries

Bag-of-words does not preserve word order or fully
represent semantic meaning. Unseen vocabulary is ignored.
Common words can contribute to similarity.

A deterministic prediction can still be returned when
all similarities are zero. The diagnostic warning
identifies the lack of nonzero similarity evidence.

Only the training split was used. No held-out evaluation,
classifier tuning or probability estimation was performed.
The frozen rule-based router remains available unchanged.

## U03-L07 — Estimating probabilities from counts

Date: December 27, 2026

### Mathematical concepts

Event probability divides the count of outcomes
satisfying an event by the total number of outcomes.

A prior is the share of all training tickets belonging
to a specified category.

Conditional probability restricts the denominator
to the population described by the condition.

### Owner hand calculations

Small labeled training table: eight tickets.

Billing tickets: A, B, C.
Tickets containing account: A, B, D, G.
Billing tickets containing account: A, B.

Event probability:
4 tickets containing account / 8 total tickets
= 4/8 = 50%.

Billing prior:
3 billing tickets / 8 total tickets
= 3/8 = 37.5%.

Word given category:
2 billing tickets containing account / 3 billing tickets
= 2/3 = approximately 66.67%.

Category given word:
2 billing tickets containing account / 4 tickets containing account
= 2/4 = 50%.

P(account | billing) examines only the three billing
tickets. P(billing | account) examines only the four
tickets containing account.

The numerator is the same, but the denominators
describe different populations.

The owner completed and verified all six mathematical
exercises before implementation.

### Implementation observations

Plain Python counts outcomes through Boolean conditions.
NumPy uses Boolean arrays and counts the matching entries.
Both methods produce the same numerators, denominators
and probability values.

Word occurrence is counted per ticket, not per repeated
token. Categories are matched to the existing labels.

A zero numerator with a positive denominator produces
zero. An empty conditioning population has an undefined
probability and raises ValueError.

Only labeled training records were used for the actual
dataset demonstration.

## Unit 03 Lesson 08 — Updating a guess with Bayes' rule

### Engineering decisions

- Added standalone bayes.py for normal script execution.
- Selected billing as the category and account as the word.
- Reused prior(), p_word_given_category(), and
  p_category_given_word() without changing their interfaces.
- Selected the existing plain-Python backend explicitly.
- Counted evidence using the existing whole-word tokenizer.
- Retained the evidence denominator in the Bayes calculation.
- Compared the posterior with the conditional helper and
  direct row recount using math.isclose(), with relative
  tolerance 1e-12 and absolute tolerance 0.0.
- Printed full word-matching training rows for traceability.
- Preserved the independent technical/error calculation as
  mathematical documentation only.

### Scope and validation

The implementation verifies one word and one category.
It introduces no new project functions, classes, dependencies,
smoothing, likelihood products, classifier scoring, prediction
behavior or held-out evaluation.

The existing probability helpers, nearest-neighbor classifier,
vector implementation, ticket loader and frozen router remain
unchanged.

The normal script execution reproduced the approved counts:
240 total, 68 billing, 26 account-word tickets and 3 joint
matches. Bayes and direct counting both yielded 3/26.

The independent mathematical example yielded 4/5.

All 163 existing regression tests passed. No new test module
was introduced because the published lesson requires a
standalone one-word verification, which performs its own
explicit numerical comparisons.

Required commit message: Add one-word Bayes update.

## Unit 03 — Lesson 09: Building a Bayes classifier

The classifier receives training tickets directly and derives category
priors, training vocabulary and binary word-presence counts exclusively
from those supplied records.

For each known distinct query word, multiply the category prior by
the smoothed likelihood:

    (category tickets containing word + 1) / (category count + 2)

The denominator adds two because word presence has two possible
outcomes. Globally unknown words are ignored. Repeated words contribute
only once. A query with no known words returns normalized priors.

The conditional-independence assumption simplifies the joint likelihood.
The shared evidence denominator does not affect category ranking.
Normalize raw scores by their sum and select the largest confidence.
Confidence is not a guaranteed probability of correctness.

Interfaces:

- bayes_scores(text, training_tickets): raw category scores.
- bayes_classify(text, training_tickets): prediction and confidence.

The classifier uses only the Python standard library. Equal scores
use alphabetical tie-breaking. Empty training populations are rejected.
The existing router, nearest-neighbor and Lesson 08 modules are preserved.

Direct multiplication can underflow for very long known-word inputs.
An invalid normalization total raises ArithmeticError.
Log-space scoring is outside the current lesson scope.

## Unit 03 — Lesson 10: Tuning by minimizing error

Tuning error is the wrong prediction count divided by the number
of tuning examples. The setting is selected by minimum tuning error.

The supplied split_training() function is preserved unchanged.
Seed 101 partitions the 240 training tickets into 180 fit tickets
and 60 tuning tickets. The populations are disjoint.

Every candidate is built from the same fit population and evaluated
against the same tuning population in the same order.

The candidate settings are k=1, k=3, k=5, k=9 and Bayes.

The tie policy established before measurement is:
k=1, k=3, k=5, k=9, Bayes.

For k=1, evaluating on the fit population with self-matching
permitted may give misleadingly low error. This does not establish
performance on unseen tickets. Fit error is not used for selection.

After selection, the chosen classifier uses all 240 training tickets
and the final 60-ticket test dataset is evaluated exactly once.

Final test access is blocked during development, synthetic testing
and tuning. An exclusive persistent attempt record prevents automatic
repetition, including after an interrupted evaluation.

The original router, nearest-neighbor and Bayes implementations,
and all existing dependencies remain unchanged.

Measured selected candidate: Bayes.
Final test error: 17/60 = 28.333333%.
