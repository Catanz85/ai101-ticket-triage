# Measuring Accuracy on Held-Out Data

## Evaluation Objective

The objective of this evaluation is to measure the accuracy
of my existing rule-based ticket router and determine how
well its performance transfers to previously unseen tickets.

I will compare the router's build accuracy, held-out accuracy,
and the held-out accuracy of a majority-category baseline.

## Frozen Classifier

- Commit: f0761851048c751f2c985c841554e0b964bef85e
- Router SHA-256: 59afad47b51b962b521d02bf9d8f0cfd3f8f5b9078cdb7f970b19835745a3599
- Python version: 3.13.5
- Existing regression tests: 12/12 passed
- Classification changes planned: None

The router was frozen before accuracy measurements began.

## Dataset Separation

The build dataset contains 240 tickets and was used to
develop the classification rules.

The held-out dataset is reserved for independent evaluation
and is expected to contain 60 tickets.

I will calculate the most common category using only the
actual build-data labels. The baseline will predict that
fixed category for every held-out ticket.

Using held-out errors to modify the router would introduce
data leakage. Targeted changes could improve the measured
score without demonstrating better generalization to new
customer messages.

The purpose of held-out evaluation is to independently
measure the performance of the existing classifier, not
to create another opportunity to tune its rules.

## Pre-Evaluation Predictions

These predictions were recorded before calculating accuracy
or inspecting held-out ticket contents.

| Measurement | Predicted Accuracy |
|---|---:|
| Build router accuracy | 58% |
| Held-out router accuracy | 50% |
| Held-out majority-category baseline | 58% |

### Build Versus Held-Out Accuracy

I predict that build accuracy will exceed held-out accuracy
by eight percentage points.

The router was developed using build-data examples.
Previously unseen messages may contain unfamiliar wording,
abbreviations, spelling variations, or descriptions that
are not covered by the existing keyword rules.

The router uses exact word matching and cannot independently
recognize every alternative way of expressing a problem.

### Majority-Category Baseline

I predict that billing will be the most common category and
that the majority-category baseline will achieve approximately
58% accuracy on the held-out dataset.

My prediction is influenced by my previous experience working
at the JCPenney catalog desk, beginning when I was 16 years
old and continuing until I left for WyoTech in 2004.

Although I worked at the catalog desk, our department also
functioned as a centralized customer service location.
Employees from other departments frequently directed
customers to us for assistance. In my experience, many
of these interactions involved billing-related questions
or customers making payments on their JCPenney credit cards.

Based on those observations, I expect customers to be
particularly motivated to contact customer service when
financial matters are involved. Other issues, such as
password recovery, may be resolved independently through
self-service options.

However, I recognize that my experience comes from a retail
environment rather than a software-based customer support
operation. Additionally, the responsibilities assigned to
our department may have increased the proportion of
billing-related interactions I personally encountered.

The dataset used in this project was artificially constructed
for educational purposes. Its category distribution may
therefore be more balanced than what I would expect in a
real-world customer service environment.

Despite these limitations, I am maintaining my original
prediction of 58% baseline accuracy. I predict that the
majority-category baseline will outperform the frozen
router's held-out accuracy by eight percentage points.

This prediction represents a hypothesis based on my
professional experience rather than conclusions drawn
from the dataset.

### Coverage Versus Accuracy

Previous coverage measurements produced the following
routing distribution:

| Predicted Category | Count |
|---|---:|
| Billing | 29 |
| Technical | 13 |
| Account | 36 |
| Other (default) | 162 |
| Total | 240 |

These figures describe the router's predictions, not the
actual category distribution or classification accuracy.

A default classification may be correct, and an explicit
keyword classification may be incorrect. Accuracy requires
comparing each prediction against its expected category.

## Evaluation Results

### Evaluation Method

I evaluated the existing frozen classifier without changing
its keywords, rule ordering, Boolean conditions, or default
classification behavior.

I used the same reusable accuracy function to evaluate the
router and the majority-category baseline. The accuracy
function accepts a prediction function and a collection
of tickets.

For each ticket, I compared the predicted category with
the actual category and calculated accuracy by dividing
the number of correct predictions by the total number
of tickets.

I also collected incorrect predictions using a reusable
function that records the ticket ID, channel, original
message, expected category, and predicted category.

I independently verified the reported accuracy calculations
and reconciled the correct and incorrect prediction counts.

### Actual Category Distribution

I calculated the majority category exclusively from the
actual labels in the build dataset.

| Actual Category | Build | Held-Out | Percentage in Each Dataset |
|---|---:|---:|---:|
| Account | 60 | 15 | 25.00% |
| Billing | 68 | 17 | 28.33% |
| Technical | 80 | 20 | 33.33% |
| Other | 32 | 8 | 13.33% |
| Total | 240 | 60 | 100.00% |

Technical was the most common build category, appearing
in 80 of 240 tickets.

I therefore established a baseline that always predicts
technical, regardless of the contents of the ticket.

I selected this category before evaluating the held-out
dataset. The held-out labels were not used to select or
modify the baseline.

Both datasets contained identical category proportions.
This means that a difference in the overall proportions
of the four categories does not explain the observed
decline in router accuracy.

### Measured Accuracy

| Measurement | Correct | Incorrect | Total | Accuracy |
|---|---:|---:|---:|---:|
| Build router | 109 | 131 | 240 | 45.42% |
| Held-out router | 20 | 40 | 60 | 33.33% |
| Held-out majority baseline | 20 | 40 | 60 | 33.33% |

The individual accuracy calculations were:

- Build router: 109/240 = 45.42%
- Held-out router: 20/60 = 33.33%
- Held-out majority baseline: 20/60 = 33.33%

The corresponding count reconciliations were:

- Build router: 109 + 131 = 240
- Held-out router: 20 + 40 = 60
- Held-out majority baseline: 20 + 40 = 60

The router's accuracy decreased by 12.08 percentage points
between the build and held-out datasets.

The router's advantage over the held-out majority-category
baseline was 0.00 percentage points.

I calculated percentage-point differences using the original
fractions before rounding the displayed results.

### Routing Behavior

I separated explicit rule predictions from predictions
made by the default classification.

| Routing Behavior | Build | Held-Out |
|---|---:|---:|
| Explicit predictions | 78 | 12 |
| Correct explicit predictions | 77 | 12 |
| Incorrect explicit predictions | 1 | 0 |
| Default predictions | 162 | 48 |
| Correct default predictions | 32 | 8 |
| Incorrect default predictions | 130 | 40 |
| Total predictions | 240 | 60 |

On the build dataset, the explicit classification rules
activated for 78 of 240 tickets, or 32.50%.

Of those 78 predictions, 77 were correct, or 98.72%.

On the held-out dataset, the explicit rules activated for
12 of 60 tickets, or 20.00%.

All 12 explicit held-out predictions were correct.
However, this small number of observations does not
establish that the explicit rules will always be correct.

The remaining 48 held-out tickets were assigned to other
through the default classification.

Only eight of those 48 default predictions were correct,
representing 16.67% of the default predictions.

All 40 held-out classification errors occurred when the
router assigned the default category.

These results indicate that the principal observed
weakness was the limited coverage of the explicit rules.

The build-data error investigation is documented separately
in ERRORS.md.

### Category-Level Results

I independently compared each ticket's actual category
with the category returned by the frozen router.

| Actual Category | Build Correct | Held-Out Correct |
|---|---:|---:|
| Account | 35/60 | 4/15 |
| Billing | 29/68 | 7/17 |
| Technical | 13/80 | 1/20 |
| Other | 32/32 | 8/8 |
| Total | 109/240 | 20/60 |

Technical was the most common actual category in both
datasets, but the router correctly classified only one
of the 20 held-out technical tickets.

The router correctly classified all eight actual other
tickets. However, it predicted other 48 times.

Correctly identifying every actual other ticket does not
mean that every prediction of other was correct.

This distinction demonstrates why classification coverage
and classification accuracy must be evaluated separately.

### Independent Baseline Comparison

Although the router and majority-category baseline achieved
identical held-out accuracy, I wanted to determine whether
they correctly classified the same tickets.

I independently compared their predictions for all 60
held-out tickets.

| Classification Outcome | Tickets |
|---|---:|
| Both methods correct | 1 |
| Only the router correct | 19 |
| Only the baseline correct | 19 |
| Both methods incorrect | 21 |
| Total | 60 |

The router correctly classified 19 tickets that the
baseline classified incorrectly.

However, the baseline correctly classified 19 tickets
that the router classified incorrectly.

These results canceled each other out when calculating
overall accuracy.

Only one ticket was correctly classified by both methods.

The two methods therefore achieved identical overall
accuracy through substantially different classification
outcomes.

## Prediction Comparison and Conclusions

### Predicted Versus Measured Accuracy

| Measurement | Predicted | Measured | Difference (Percentage Points) |
|---|---:|---:|---:|
| Build router | 58.00% | 45.42% | -12.58 |
| Held-out router | 50.00% | 33.33% | -16.67 |
| Held-out majority baseline | 58.00% | 33.33% | -24.67 |

I overestimated the accuracy of all three measurements.

### Review of My Original Hypotheses

I correctly predicted that the router would perform better
on the build dataset than on the held-out dataset.

However, I predicted a difference of eight percentage
points. The measured difference was 12.08 percentage points.

I also incorrectly predicted that billing would be the
most common actual category.

My original hypothesis was influenced by my previous
customer service experience at the JCPenney catalog desk.

The build dataset contained 68 billing tickets compared
with 80 technical tickets.

My previous experience did not accurately predict the
category distribution of this educational dataset.

This does not establish that my observations about retail
customer service were incorrect. It demonstrates that
those observations did not transfer reliably to this
particular classification problem.

I expected the majority-category baseline to outperform
the held-out router by eight percentage points.

Instead, the two methods achieved identical accuracy.

### Generalization and Data Leakage

The router was developed using build-data examples.
Measuring its performance on those same examples does not
independently establish how well it will classify previously
unseen customer messages.

The lower held-out accuracy demonstrates that the measured
build performance did not fully transfer to this separate
collection of tickets.

The build-data error analysis identified examples involving
unrecognized wording, missing keywords, abbreviations,
ambiguous language, and insufficient context.

These observations provide possible explanations for the
limitations of exact keyword matching. However, the measured
accuracy difference alone does not establish the precise
cause of every held-out error.

After examining the held-out results, I could potentially
identify individual wording patterns and introduce targeted
changes that improve the measured score.

Doing so would allow information from the evaluation
dataset to influence the classifier's development.

A higher score following those changes would not necessarily
demonstrate improved performance on genuinely unseen data.

I therefore preserved the frozen classifier throughout
this evaluation and did not use the held-out results to
modify or select classification rules.

If I used these results to guide future development, I
would need a separate, previously unseen evaluation dataset
to independently measure the revised classifier.

### Real-World Operational Perspective

During my previous employment with Integrated Process
Technologies (IPT), I was responsible for managing an
emergency service request queue supporting ExxonMobil
locations.

These requests included refrigeration failures, fuel pump
outages, fuel leaks, spills, and other incidents requiring
attention within a 24-hour service window.

My responsibilities included obtaining contractor response
times, communicating updates to individual locations,
monitoring outstanding work orders, and transferring
unresolved requests to the appropriate follow-up queue.

That experience provides me with a practical perspective
on the limitations of my current classifier.

Although my classifier achieved the same overall held-out
accuracy as the majority-category baseline, the two methods
correctly classified substantially different tickets.

In an operational environment, the consequences of an
incorrect classification may depend on the nature of the
individual request rather than simply the percentage of
requests classified correctly.

For example, incorrectly routing a routine service request
and incorrectly routing a fuel leak could have significantly
different consequences.

My evaluation treats each classification equally because
that is the measurement required for this project.

However, my previous operational experience reinforces why
overall accuracy alone would not be sufficient to establish
whether a classification system was appropriate for use in
a safety-critical environment.

The dataset in this project represents fictional software
support requests rather than actual emergency incidents.

My comparison is intended to illustrate an operational
consideration, not to suggest that emergency routing
performance was measured in this evaluation.

Based on these results, I would not consider the current
classifier suitable for unsupervised emergency service
routing.

### Limitations and Final Conclusion

This evaluation is limited to 240 build tickets and 60
held-out tickets from an educational dataset.

Each individual held-out ticket represents approximately
1.67 percentage points of accuracy.

The results describe the classifier's performance on
these particular datasets and should not be interpreted
as a guarantee of future performance.

The frozen router achieved 45.42% build accuracy and
33.33% held-out accuracy.

The majority-category baseline also achieved 33.33%
held-out accuracy without examining the customer messages.

The existing router demonstrated an ability to correctly
recognize certain messages when its explicit rules
activated. However, those rules did not activate frequently
enough to provide an overall accuracy advantage over the
majority-category baseline on the held-out dataset.

My conclusion is that the current frozen router did not
demonstrate an improvement in overall held-out accuracy
over the simpler majority-category baseline.

The evaluation also demonstrated the importance of
recording predictions before measurement, maintaining
independent evaluation data, comparing results against
a simple baseline, and examining individual classification
outcomes rather than relying exclusively on a single
overall accuracy percentage.

---

# Lesson 6 — Chaining Rules into an Expert System

## Forward Chaining

My understanding of forward chaining is that the system begins
with information it already knows and uses rules to establish
additional information.

In this router, the initial facts come from the individual
words extracted from a customer's support ticket. When the
conditions of a rule are satisfied, that rule can establish
a new fact that was not originally supplied by the customer.

A subsequent rule can then use that established fact to make
another decision.

The important difference between forward chaining and simply
checking multiple keywords is that the second rule depends
on a conclusion produced by the first rule.

The process ends when the router reaches its final routing
decision or no further applicable rule can produce one.

## Training-Supported Rule Selection

I reviewed the existing router, regression tests and training
misclassifications before selecting a new rule chain.

The following training tickets were incorrectly classified
as other instead of billing:

| Ticket | Relevant evidence | Expected | Previous |
|---|---|---|---|
| T005 | Discount code invalid at checkout | billing | other |
| T098 | Discount for paying upfront | billing | other |
| T251 | Promo code applied incorrect savings | billing | other |
| T279 | Nonprofit discount for a Team plan | billing | other |

These examples support identifying promotional language
and then establishing whether sufficient commercial context
exists to justify a billing decision.

I decided against simply adding discount to the existing
billing keyword set because doing so would interfere with
previously established routing behavior.

For example, discount code by text must continue to return
other under the existing regression requirements.

I selected the chain using training observations only.
Held-out ticket errors were not used to discover, select
or justify these rules.

## Proposed Rule Chain

### Rule 1: identify_promotion

Initial supporting words:

- discount
- promo

When either whole word is present and the existing explicit
routing rules have not already reached a decision, this rule
will establish the following intermediate fact:

`promotion_detected`

This is a derived fact, not an original customer-supplied word.

### Rule 2: promotion_billing

The second rule will require the intermediate fact
`promotion_detected` and at least one of the following
supporting whole words:

- checkout
- pay
- plan
- off

When both requirements are satisfied, the final routing
category will be billing.

The second rule cannot fire before the first rule establishes
the intermediate fact because that fact is a mandatory part
of its condition.

Commercial keywords alone will not satisfy the dependent rule.

## Existing Behavior and Rule Priority

The intended routing order is:

1. Existing billing rules.
2. Existing technical rules.
3. Existing account rules and Boolean conditions.
4. Promotional forward-chaining rules.
5. Existing other fallback.

This placement is intended to preserve previously established
explicit routing decisions while allowing the new chain to
resolve supported cases that previously reached the fallback.

The existing route(text) interface will continue returning
only the final category string.

The new route_with_trace(text) interface will return the
final category and an ordered list of successful rule names.

Failed conditions will not be included in the trace.

## Preimplementation Predictions

These predictions were established before implementing or
executing the chained router.

### Predicted Evaluation Results

| Measurement | Previous result | My prediction |
|---|---:|---:|
| Training accuracy | 45.42% | 42.10% |
| Held-out accuracy | 33.33% | 25.20% |

My predictions anticipate lower measured accuracy on both
datasets. I will retain these original predictions and
compare them against the actual measurements after execution.

### Predicted Decision: T005

Original ticket:

> The student discount code STUDY20 says it is invalid at checkout.

Initial extracted facts:

`at`, `checkout`, `code`, `discount`, `invalid`, `is`,
`it`, `says`, `student`, `study20`, `the`

I predict that identify_promotion will fire first because
the initial facts contain discount.

The rule will establish promotion_detected.

I predict that promotion_billing will fire next because
promotion_detected has been established and checkout is
present in the initial facts.

Expected ordered trace:

1. identify_promotion
2. promotion_billing

Expected final category: billing

The second rule must wait because checkout by itself does
not establish that the ticket concerns a promotion.

### Predicted Decision: T251

Original ticket:

> The promo code from your newsletter only took 10% off instead of 25%.

Initial extracted facts:

`10`, `25`, `code`, `from`, `instead`, `newsletter`,
`of`, `off`, `only`, `promo`, `the`, `took`, `your`

I predict that identify_promotion will fire first because
the initial facts contain promo.

The rule will establish promotion_detected.

I predict that promotion_billing will fire next because
the intermediate fact has been established and off is
present in the initial facts.

Expected ordered trace:

1. identify_promotion
2. promotion_billing

Expected final category: billing

The second rule must wait because the word off alone is
insufficient to establish a promotional billing issue.

### Additional Expected Behavior

| Input | Expected category |
|---|---|
| discount | other |
| checkout | other |
| code discount | other |
| discount code by text | other |
| discount checkout | billing |
| promo code off | billing |
| two-factor code | account |
| password discount code text | account |
| crash discount checkout | technical |
| refund discount checkout | billing |
| Thanks for the new colors | other |

I expect the existing regression tests to continue passing.

I expect a promotion without sufficient commercial context
to establish the intermediate fact without firing the
dependent billing rule.

I expect commercial context without a promotional fact
to prevent both promotional rules from firing.

I expect previously successful explicit routing decisions
to remain unchanged.

## Verification Plan

I will verify initial fact extraction, intermediate fact
creation, rule dependency, successful firing order, missing
prerequisites, unrelated tickets, existing routing priority
and the category-only return contract.

I will compare the new router against the previous router
on the training dataset to identify changed decisions.

A logic defect occurs when the program executes but produces
an incorrect category, fact or rule trace.

An execution exception occurs when an error interrupts the
program and prevents normal execution.

After completing training verification, I will freeze the
routing rules before evaluating held-out performance.

I will document the actual results, decision traces,
limitations and prediction comparisons without changing
the rules in response to held-out errors.

## Chained Router Evaluation Results

### Evaluation Method

I completed implementation and regression testing before
evaluating the chained router against the training dataset.

I independently compared the new router against the original
committed router across every training ticket.

The original implementation was retrieved directly from
the following Git commit without replacing the working files:

fea63a5dffb3a3f72beae20b203267008aa53f0e

After completing training verification, I froze the router
before performing the held-out evaluation.

The SHA-256 fingerprint of the frozen router was:

3168f9bfe5cb0df97cac880787941ff8e7d22ba2d6112bd9bf1c1162aca89744

I verified that the fingerprint remained identical before
and after held-out evaluation.

I did not modify the rules in response to held-out results.

### Required Evaluation Records

| Classifier | Dataset | Correct | Incorrect | Total | Accuracy |
|---|---|---:|---:|---:|---:|
| router-chained | train | 113 | 127 | 240 | 47.08% |
| router-chained | held-out | 20 | 40 | 60 | 33.33% |

Training accuracy was calculated as 113 divided by 240.

Held-out accuracy was calculated as 20 divided by 60.

Both measurements were independently reconciled against
the existing accuracy and misses functions in evaluate.py.

### Original Router Comparison

| Dataset | Original | Chained | Change |
|---|---:|---:|---:|
| Training | 45.42% | 47.08% | +1.67 percentage points |
| Held-out | 33.33% | 33.33% | 0.00 percentage points |

Percentage-point differences were calculated using the
unrounded accuracy fractions.

The chained router corrected four additional training
tickets without reducing held-out accuracy.

Held-out accuracy remained equal to the fixed technical
majority-category baseline of 33.33%.

The majority category was established from training data
rather than selected using held-out labels.

### Comparison Against My Original Predictions

| Dataset | My prediction | Measured | Difference |
|---|---:|---:|---:|
| Training | 42.10% | 47.08% | +4.98 percentage points |
| Held-out | 25.20% | 33.33% | +8.13 percentage points |

Both measured results exceeded my original predictions.

I predicted that accuracy would decrease on both datasets.
Instead, training accuracy increased and held-out accuracy
remained unchanged.

The training comparison showed that the new chain corrected
four previous mistakes without introducing a regression.

The held-out comparison showed that the new chain did not
change any of the original routing decisions.

I retained my original predictions rather than adjusting
them after observing the measured results.

## Decision Preservation and Regression Evidence

### Ticket-by-Ticket Comparison

| Decision outcome | Training | Held-out | Combined |
|---|---:|---:|---:|
| Improved | 4 | 0 | 4 |
| Regressed | 0 | 0 | 0 |
| Changed but still incorrect | 0 | 0 | 0 |
| Unchanged | 236 | 60 | 296 |
| Total | 240 | 60 | 300 |

All previously correct routing decisions were preserved
across the 300 evaluated tickets.

This establishes preservation on the evaluated datasets.
It does not guarantee correct behavior for every possible
future ticket.

### Corrected Training Decisions

| Ticket | Original | Chained | Expected |
|---|---|---|---|
| T005 | other | billing | billing |
| T098 | other | billing | billing |
| T251 | other | billing | billing |
| T279 | other | billing | billing |

These were the only four training decisions that changed.

All four followed the same ordered rule chain:

1. identify_promotion
2. promotion_billing

### Routing Coverage

| Category | Original train | Chained train | Original held-out | Chained held-out |
|---|---:|---:|---:|---:|
| billing | 29 | 33 | 7 | 7 |
| technical | 13 | 13 | 1 | 1 |
| account | 36 | 36 | 4 | 4 |
| other | 162 | 158 | 48 | 48 |
| Total | 240 | 240 | 60 | 60 |

The four training improvements moved from the default
other category into billing.

Technical and account routing totals remained unchanged.
The independent ticket comparison confirmed that their
individual decisions were also preserved.

### Successful Rule Firings

| Rule | Training | Held-out |
|---|---:|---:|
| billing_keyword | 29 | 7 |
| technical_keyword | 13 | 1 |
| account_keyword | 34 | 4 |
| account_verification_code | 2 | 0 |
| identify_promotion | 4 | 0 |
| promotion_billing | 4 | 0 |
| other_default | 158 | 48 |

Rule firing counts can exceed the number of tickets because
a single ticket can trigger multiple successful rules.

The training dataset produced 244 successful rule firings
across 240 tickets because four tickets each required two
successful rules.

The held-out dataset produced 60 successful rule firings
across 60 tickets.

## Verified Decision Traces

### Trace 1 — T005

Original training ticket:

> The student discount code STUDY20 says it is invalid at checkout.

Expected category: billing

Previous category: other

Initial extracted facts:

at, checkout, code, discount, invalid, is, it, says,
student, study20, the

The initial facts did not include promotion_detected.

#### First Successful Rule: identify_promotion

The extracted facts contained the whole word discount.

The identify_promotion rule recognized this promotional
language and added the intermediate fact promotion_detected.

This conclusion was established by the router rather than
directly supplied by the customer.

#### Second Successful Rule: promotion_billing

The promotion_billing rule used the newly established
promotion_detected fact together with checkout, which
was already present in the initial extracted facts.

Both requirements were satisfied, allowing the router
to establish billing as the final category.

The second rule could not reach this conclusion from
checkout alone.

#### Observed Ordered Trace

| Sequence | Observation |
|---|---|
| Initial promotional fact | Absent |
| Rule 1 | identify_promotion |
| Derived fact | promotion_detected |
| Supporting commercial fact | checkout |
| Rule 2 | promotion_billing |
| Final category | billing |
| Public route return type | str |

Observed trace: ['identify_promotion', 'promotion_billing']

The observed category and firing order matched my original
decision prediction.

The customer was reporting a promotional pricing problem
during checkout rather than an authentication-code problem.

The chain established that distinction using the available
ticket facts.

### Trace 2 — T251

Original training ticket:

> The promo code from your newsletter only took 10% off instead of 25%.

Expected category: billing

Previous category: other

Initial extracted facts:

10, 25, code, from, instead, newsletter, of, off,
only, promo, the, took, your

The initial facts did not include promotion_detected.

#### First Successful Rule: identify_promotion

The extracted facts contained the whole word promo.

Although the customer did not use the word discount,
the identify_promotion rule established the same
intermediate fact as the previous example.

The newly established fact was promotion_detected.

#### Second Successful Rule: promotion_billing

The promotion_billing rule used the derived promotional
fact together with the initial word off.

Both conditions were satisfied, producing the billing
classification.

The dependent rule did not require the customer to use
the same exact wording as T005.

#### Observed Ordered Trace

| Sequence | Observation |
|---|---|
| Initial promotional fact | Absent |
| Rule 1 | identify_promotion |
| Derived fact | promotion_detected |
| Supporting commercial fact | off |
| Rule 2 | promotion_billing |
| Final category | billing |
| Public route return type | str |

Observed trace: ['identify_promotion', 'promotion_billing']

The observed category and firing order matched my original
decision prediction.

This ticket concerned an incorrect promotional reduction
rather than an invalid checkout code.

Both tickets reached the same appropriate category through
the same intermediate fact using different supporting words.

## Dependency and Negative-Case Verification

I tested situations where required conditions were missing
to verify that the dependent rule could not fire prematurely.

| Input | Derived fact | Successful rules | Category |
|---|---|---|---|
| checkout | No | other_default | other |
| discount code | Yes | identify_promotion, other_default | other |
| Thanks for the new colors | No | other_default | other |
| discount checkout | Yes | identify_promotion, promotion_billing | billing |

The checkout-only case demonstrated that commercial context
could not independently trigger the promotional billing rule.

The discount code case demonstrated that an intermediate
fact could be successfully established without producing
a billing decision when commercial context was absent.

The unrelated ticket demonstrated that unsuccessful
promotional conditions were excluded from the decision trace.

I also verified that entering promotion_detected directly
as customer text could not establish the internal derived fact.

Extracted words and derived facts are maintained separately
for each routing operation.

## Automated Verification Summary

| Verification | Result |
|---|---:|
| Original regression tests | 12/12 passed |
| New forward-chaining tests | 12/12 passed |
| Combined automated tests | 24/24 passed |
| Focused fact and trace inspections | 5/5 passed |
| Independent training acceptance checks | 19/19 passed |
| Independent held-out acceptance checks | 15/15 passed |
| Category-only interface checks | 300/300 passed |
| Trace consistency checks | 300/300 passed |

The original keyword extraction function, keyword sets,
existing regression test classes, evaluation source,
datasets and command-line coverage reporting were preserved.

The route(text) function continued returning a category
string, while route_with_trace(text) returned the category
and an ordered list of successful rule names.

No execution exceptions occurred during the completed
automated router verification.

No routing regressions were detected against the previous
classifier on either evaluated dataset.

## Remaining Failure and Known Limitations

### Remaining Training Failure — T007

Original training ticket:

> pymt failed but $ left my acct

Expected category: billing

Observed category: other

This ticket remained incorrectly classified after the
forward-chaining implementation.

The customer used abbreviated language instead of the
existing payment and account keywords.

The ticket also did not satisfy the promotional rules.

The router completed execution normally but produced an
incorrect classification. This is a classification
limitation rather than an execution exception.

The forward-chaining implementation was designed to address
a specific promotional routing problem.

It did not provide a general solution for abbreviations,
informal language, missing context or unfamiliar wording.

I retained this failure as evidence of the remaining
limitations rather than expanding the approved rule scope.

### Generalization Limitations

Training accuracy was 47.08%, while held-out accuracy
was 33.33%, a decrease of 13.75 percentage points.

The original router had a training-to-held-out decrease
of approximately 12.08 percentage points.

The additional training improvements increased the measured
difference without improving held-out accuracy.

Neither promotional rule fired during held-out evaluation.

Consequently, the held-out results do not establish whether
the promotional chain will correctly classify new qualifying
promotional tickets.

The evaluation establishes that all 60 existing held-out
decisions were preserved, but it does not establish that
the promotional chain generalizes successfully.

The router continued relying heavily on its default other
category, producing 158 training fallback decisions and
48 held-out fallback decisions.

Whole-word rules remain dependent on the vocabulary and
context explicitly covered by their conditions.

Words such as off and plan may also appear in contexts
unrelated to promotional billing.

Combining them with a promotional fact reduces the scope
of the rule but does not eliminate the possibility of
future misclassification.

## Lesson 6 Conclusion

The forward-chaining implementation successfully allowed
one rule to establish an intermediate fact that a second
rule required before reaching a final decision.

The decision traces made it possible to verify not only
which category the router selected but also which successful
rules contributed to that decision and in what order.

The new chain corrected four documented training errors
without changing any previously correct decisions across
the evaluated datasets.

However, improving training accuracy did not automatically
improve held-out accuracy.

My main takeaway is that demonstrating correct rule execution,
preserving existing behavior and demonstrating performance
on new examples are separate verification objectives.

The implementation satisfied the tested rule dependencies
and preserved existing decisions, while the effectiveness
of the new promotional chain on additional qualifying
tickets remains unverified.

I preserved the frozen implementation and did not use
held-out results to modify or expand the rules.
