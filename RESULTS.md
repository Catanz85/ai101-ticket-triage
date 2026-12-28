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


---

# Lesson 7 — States, Moves, Graphs and Trees

## 1. Pre-implementation engineering record

Course: AI101
Unit: 02
Lesson: 07
Date: 2026-12-26
Repository: ai101-ticket-triage
Branch: my-work
Course version: v1.0
Baseline commit: 8ee9511ec8edd6d95c499bce8cd60d6354d4f7d9

Engineering design reviewed and approved before implementation.

The existing repository maze loader was inspected and executed
to establish the supplied maze representation.

The predictions below were recorded following loader inspection
but before implementing or executing neighbors().

No neighbor execution results were used to establish these
predictions.

## 2. Existing maze observations

The official repository loader reported:

| Property | Observed value |
|---|---|
| Rows | 13 |
| Columns | 12 |
| Start | (1, 1) |
| Goal | (11, 10) |
| Grid representation | List of strings |
| State representation | Coordinate tuple |
| Coordinate indexing | Zero-based |
| Wall | # |
| Open floor | . |
| Start marker | S |
| Goal marker | G |

The existing maze loader and supplied maze data will remain
unchanged.

## 3. Proposed state and movement model

The proposed implementation will use a two-element tuple
containing the row and column of a maze position.

The initial state is expected to be (1, 1).
The target state is expected to be (11, 10).

The implementation will accept the loaded grid and a coordinate
tuple through the following interface:

neighbors(maze, state)

The expected return value is an ordered list of valid
neighboring coordinate tuples.

The four candidate positions will be considered in this
exact order:

| Order | Direction | Candidate |
|---|---|---|
| 1 | Up | (row - 1, col) |
| 2 | Down | (row + 1, col) |
| 3 | Left | (row, col - 1) |
| 4 | Right | (row, col + 1) |

Each candidate must be inside the supplied grid before its
cell contents are accessed.

Valid destination markers are open floor, start and goal.

Wall destinations will be excluded.

Diagonal movement and movement across multiple cells will
not be permitted.

The input maze is expected to remain unchanged.

## 4. Boundary coverage limitation

Inspection of the supplied maze established that every cell
on its outermost perimeter is a wall.

The following outer boundaries are entirely blocked:

- Row 0
- Row 12
- Column 0
- Column 11

Consequently, the supplied maze has no valid open state on
the outermost boundary.

Testing valid open states using only this maze cannot directly
exercise an attempted move beyond the outermost grid coordinates.

The original maze will therefore be used for actual-maze
verification, with a supplemental open three-by-three fixture
used to isolate boundary behavior.

The supplemental fixture will not replace or modify the
official maze.

This coverage limitation and supplemental approach will be
disclosed in the final submission.

## 5. Actual-maze predictions

All expected results below were established manually from
the supplied maze before neighbor execution.

### L07-A01 — Start state

Input: (1, 1)

| Direction | Candidate | Prediction |
|---|---|---|
| Up | (0, 1) | Reject: wall |
| Down | (2, 1) | Accept |
| Left | (1, 0) | Reject: wall |
| Right | (1, 2) | Accept |

Expected ordered result: [(2, 1), (1, 2)]

### L07-A02 — Upper corridor

Input: (1, 2)

| Direction | Candidate | Prediction |
|---|---|---|
| Up | (0, 2) | Reject: wall |
| Down | (2, 2) | Reject: wall |
| Left | (1, 1) | Accept: start |
| Right | (1, 3) | Accept |

Expected ordered result: [(1, 1), (1, 3)]

### L07-A03 — Interior turn

Input: (3, 3)

| Direction | Candidate | Prediction |
|---|---|---|
| Up | (2, 3) | Reject: wall |
| Down | (4, 3) | Accept |
| Left | (3, 2) | Reject: wall |
| Right | (3, 4) | Accept |

Expected ordered result: [(4, 3), (3, 4)]

### L07-A04 — Three-way junction

Input: (5, 8)

| Direction | Candidate | Prediction |
|---|---|---|
| Up | (4, 8) | Accept |
| Down | (6, 8) | Accept |
| Left | (5, 7) | Accept |
| Right | (5, 9) | Reject: wall |

Expected ordered result: [(4, 8), (6, 8), (5, 7)]

### L07-A05 — Vertical corridor

Input: (4, 1)

| Direction | Candidate | Prediction |
|---|---|---|
| Up | (3, 1) | Accept |
| Down | (5, 1) | Accept |
| Left | (4, 0) | Reject: wall |
| Right | (4, 2) | Reject: wall |

Expected ordered result: [(3, 1), (5, 1)]

### L07-A06 — Goal state

Input: (11, 10)

| Direction | Candidate | Prediction |
|---|---|---|
| Up | (10, 10) | Accept |
| Down | (12, 10) | Reject: wall |
| Left | (11, 9) | Accept |
| Right | (11, 11) | Reject: wall |

Expected ordered result: [(10, 10), (11, 9)]

## 6. Supplemental boundary fixture predictions

The supplemental fixture contains nine traversable positions.

| Row | Column 0 | Column 1 | Column 2 |
|---|---|---|---|
| 0 | S | . | . |
| 1 | . | . | . |
| 2 | . | . | G |

Supplemental start: (0, 0)
Supplemental goal: (2, 2)

### L07-B01 — Upper-left corner

Input: (0, 0)

| Direction | Candidate | Prediction |
|---|---|---|
| Up | (-1, 0) | Reject: outside grid |
| Down | (1, 0) | Accept |
| Left | (0, -1) | Reject: outside grid |
| Right | (0, 1) | Accept |

Expected ordered result: [(1, 0), (0, 1)]

### L07-B02 — Upper boundary

Input: (0, 1)

| Direction | Candidate | Prediction |
|---|---|---|
| Up | (-1, 1) | Reject: outside grid |
| Down | (1, 1) | Accept |
| Left | (0, 0) | Accept: start |
| Right | (0, 2) | Accept |

Expected ordered result: [(1, 1), (0, 0), (0, 2)]

### L07-B03 — Left boundary

Input: (1, 0)

| Direction | Candidate | Prediction |
|---|---|---|
| Up | (0, 0) | Accept: start |
| Down | (2, 0) | Accept |
| Left | (1, -1) | Reject: outside grid |
| Right | (1, 1) | Accept |

Expected ordered result: [(0, 0), (2, 0), (1, 1)]

### L07-B04 — Four-direction center

Input: (1, 1)

| Direction | Candidate | Prediction |
|---|---|---|
| Up | (0, 1) | Accept |
| Down | (2, 1) | Accept |
| Left | (1, 0) | Accept |
| Right | (1, 2) | Accept |

Expected ordered result: [(0, 1), (2, 1), (1, 0), (1, 2)]

### L07-B05 — Lower-right corner

Input: (2, 2)

| Direction | Candidate | Prediction |
|---|---|---|
| Up | (1, 2) | Accept |
| Down | (3, 2) | Reject: outside grid |
| Left | (2, 1) | Accept |
| Right | (2, 3) | Reject: outside grid |

Expected ordered result: [(1, 2), (2, 1)]

## 7. Graph and adjacency-list predictions

The supplied maze's start position is expected to have two
directly reachable neighboring states.

Predicted adjacency-list entry:

(1, 1): [(2, 1), (1, 2)]

The supplemental three-by-three graph is expected to contain
nine open nodes and twelve undirected connections.

The center position is expected to have four direct connections.

Predicted center adjacency-list entry:

(1, 1): [(0, 1), (2, 1), (1, 0), (1, 2)]

The supplemental start is expected to have two direct
connections.

Predicted supplemental start adjacency-list entry:

(0, 0): [(1, 0), (0, 1)]

## 8. Search-tree prediction

The underlying graph is expected to represent each open
coordinate as a reusable node with directly reachable
connections.

A conceptual search tree rooted at the supplemental start
is expected to unfold the possible sequences of moves
from that position.

The same coordinate may appear in multiple branches when
different move sequences reach it.

For example, the supplemental center position (1, 1) is
expected to occur through both of these sequences:

- (0, 0) to (1, 0) to (1, 1)
- (0, 0) to (0, 1) to (1, 1)

The graph is expected to contain one center node, while
the unfolded tree may display that coordinate more than once.

The diagram will be manually constructed and limited to
illustrating possible state sequences.

No search algorithm will be implemented.

## 9. Anticipated implementation defects

The verification plan will account for:

- Incorrect row and column handling.
- Reversed directional ordering.
- Incorrect wall acceptance.
- Accidental exclusion of start or goal destinations.
- Missing lower-bound validation.
- Missing upper-bound validation.
- Python negative-index wrapping.
- Unintended diagonal movement.
- Modification of the supplied maze.
- Incorrect return structure.

Boundary validation must precede cell access because Python
negative indexes can access cells from the opposite end
of a sequence.

## 10. Planned verification

The proposed acceptance suite contains:

- Six explicit supplied-maze cases.
- Five explicit supplemental fixture cases.
- Exact ordered-result comparisons.
- Verification of coordinate tuple structure.
- Verification of input preservation.
- Repeated-call consistency checks.
- A final independent start-state demonstration.

Each explicit test will retain its original expected result
and be compared with its observed result after execution.

Predictions will be identified as confirmed or disproved
without rewriting the original prediction record.

The full terminal evidence will be retained for instructor
review.

## 11. Change-control restrictions

The authorized implementation scope is:

- search.py
- test_search.py
- RESULTS.md

The existing maze loader, supplied maze, router, ticket
datasets and evaluation infrastructure will remain unchanged.

Implementation will use only the Python standard library.

No future search strategies or unrelated course concepts
will be introduced.

## 12. Pre-implementation status

Prediction record: Established.
Engineering design: Owner approved.
Implementation: Not yet performed at this checkpoint.
Neighbor execution: Not yet performed at this checkpoint.
Observed results: Pending.


## 13. Engineering reference representations

Design reference: L07-REP-001

Engineering owner authorization: Approved.

These are engineering-agent-proposed reference representations
reviewed by the engineering owner.

They document the approved design and are not presented as
independent student-authored conceptual explanations or
hand-worked academic evidence.

The supplemental three-by-three fixture is used consistently
across all four representations.

No neighbor implementation or execution was used to generate
these design references.

### 13.1 Grid representation

Supplemental fixture:

    S..
    ...
    ..G

Coordinate representation:

             Column
            0     1     2

    Row 0   S     .     .
    Row 1   .     .     .
    Row 2   .     .     G

Coordinate identities:

    (0,0)   (0,1)   (0,2)
    (1,0)   (1,1)   (1,2)
    (2,0)   (2,1)   (2,2)

Legend:

- S: Start (0, 0)
- G: Goal (2, 2)
- .: Open floor

Expected open states: 9
Expected blocked states: 0
Expected open perimeter states: 8

### 13.2 Underlying graph representation

    (0,0)----(0,1)----(0,2)
      |        |        |
      |        |        |
    (1,0)----(1,1)----(1,2)
      |        |        |
      |        |        |
    (2,0)----(2,1)----(2,2)

Graph design properties:

- Nine distinct coordinate nodes.
- Six horizontal connections.
- Six vertical connections.
- Twelve undirected connections in total.
- Connections permit movement in either direction.
- No diagonal connections.
- No connections beyond the fixture boundary.

### 13.3 Complete adjacency-list representation

The proposed entries retain the required directional order:
up, down, left, right.

    (0,0): [(1,0), (0,1)]
    (0,1): [(1,1), (0,0), (0,2)]
    (0,2): [(1,2), (0,1)]

    (1,0): [(0,0), (2,0), (1,1)]
    (1,1): [(0,1), (2,1), (1,0), (1,2)]
    (1,2): [(0,2), (2,2), (1,1)]

    (2,0): [(1,0), (2,1)]
    (2,1): [(1,1), (2,0), (2,2)]
    (2,2): [(1,2), (2,1)]

Expected adjacency entries: 9
Expected listed neighbor references: 24

Each undirected graph connection is represented from
both of its endpoints in the adjacency list.

### 13.4 Conceptual search-tree representation

The proposed tree is manually specified as a limited
two-move illustration rooted at (0, 0).

    (0,0) START
    |
    +-- Down: (1,0)
    |   |
    |   +-- Up:    (0,0)
    |   +-- Down:  (2,0)
    |   +-- Right: (1,1)
    |
    +-- Right: (0,1)
        |
        +-- Down:  (1,1)
        +-- Left:  (0,0)
        +-- Right: (0,2)

Expected first-move occurrences: 2
Expected second-move occurrences: 6

Two different movement sequences reach the center:

    (0,0) -> (1,0) -> (1,1)
    (0,0) -> (0,1) -> (1,1)

The center coordinate occurs once in the underlying graph
but appears in two different branches of this illustration.

Two possible movement sequences return to the start:

    (0,0) -> (1,0) -> (0,0)
    (0,0) -> (0,1) -> (0,0)

Returns to the start are deliberately retained to illustrate
possible state sequences.

The two-move limit is a diagram presentation boundary,
not an implemented search strategy.

### 13.5 Representation review status

Grid design: Approved.
Graph design: Approved.
Adjacency-list design: Approved.
Conceptual tree design: Approved.

Independent student conceptual explanations: Pending.
Independent hand-worked academic representations: Pending.
Implementation: Pending.
Neighbor execution evidence: Pending.


## 14. Supplemental behavioral predictions

Engineering package: L07-IMP-001
Engineering owner review: Approved.

The following four behavioral predictions were approved
before creating or executing the search implementation.

The original eleven explicit predictions remain unchanged.

### L07-C01 — Input preservation

Maze source: Official repository maze.
Input state: (1, 1).

Expected ordered result: [(2, 1), (1, 2)]

The original grid must remain identical to its
pre-execution contents following the function call.

### L07-C02 — Return structure

Maze source: Supplemental three-by-three fixture.
Input state: (1, 1).

Expected ordered result: [(0, 1), (2, 1), (1, 0), (1, 2)]

The result is expected to be a list containing two-element
coordinate tuples with integer row and column values.

### L07-C03 — Repeated-call consistency

Maze source: Official repository maze.
Input state: (5, 8).

Expected ordered result: [(4, 8), (6, 8), (5, 7)]

Repeated calls with identical inputs are expected to produce
identical ordered results without accumulating coordinates
from previous calls.

### L07-C04 — Goal destination acceptance

Maze source: Official repository maze.
Input state: (10, 10).

| Direction | Candidate | Prediction |
|---|---|---|
| Up | (9, 10) | Accept |
| Down | (11, 10) | Accept: goal |
| Left | (10, 9) | Reject: wall |
| Right | (10, 11) | Reject: wall |

Expected ordered result: [(9, 10), (11, 10)]

This additional case distinguishes movement into the goal
from movement originating at the goal.

### 14.1 Approved verification inventory

| Category | Cases |
|---|---:|
| Primary official-maze predictions | 6 |
| Supplemental boundary predictions | 5 |
| Additional behavioral predictions | 4 |
| Total automated test cases | 15 |

Expected passing cases: 15.
Expected failing cases: 0.
Expected execution errors: 0.

These are pre-execution expectations, not observed results.

### 14.2 Approved implementation decisions

The production implementation will:

- Accept a maze grid and a coordinate tuple.
- Generate candidates in Up, Down, Left, Right order.
- Validate the destination row before accessing its contents.
- Validate the destination column against its row length.
- Accept only open floor, start and goal markers.
- Return a new list containing valid coordinate tuples.
- Preserve the supplied maze.
- Avoid hardcoded maze dimensions.
- Avoid external dependencies.

The approved interface assumes a valid current maze state.

Malformed current-state validation is outside the
authorized lesson scope.

### 14.3 Verification status at prediction checkpoint

Original explicit predictions: Preserved.
Additional behavioral predictions: Established.
Engineering implementation: Authorized.
Functional execution: Pending.
Observed results: Pending.


### Lesson 7: Measured Engineering Results

#### Execution Environment

The existing repository maze loader was executed before
implementation. It reported a maze with 13 rows and 12
columns, start state (1, 1), and goal state (11, 10).

The approved implementation was verified without modifying
the maze, router, evaluator, or ticket datasets.

#### Predicted Versus Actual Results

All expected results were documented before functional
execution. The following records were extracted from the
retained terminal test evidence.

| Test | Maze | Input state | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| L07-A01 | Official maze | `(1, 1)` | `[(2, 1), (1, 2)]` | `[(2, 1), (1, 2)]` | PASS |
| L07-A02 | Official maze | `(1, 2)` | `[(1, 1), (1, 3)]` | `[(1, 1), (1, 3)]` | PASS |
| L07-A03 | Official maze | `(3, 3)` | `[(4, 3), (3, 4)]` | `[(4, 3), (3, 4)]` | PASS |
| L07-A04 | Official maze | `(5, 8)` | `[(4, 8), (6, 8), (5, 7)]` | `[(4, 8), (6, 8), (5, 7)]` | PASS |
| L07-A05 | Official maze | `(4, 1)` | `[(3, 1), (5, 1)]` | `[(3, 1), (5, 1)]` | PASS |
| L07-A06 | Official maze | `(11, 10)` | `[(10, 10), (11, 9)]` | `[(10, 10), (11, 9)]` | PASS |
| L07-B01 | Supplemental fixture | `(0, 0)` | `[(1, 0), (0, 1)]` | `[(1, 0), (0, 1)]` | PASS |
| L07-B02 | Supplemental fixture | `(0, 1)` | `[(1, 1), (0, 0), (0, 2)]` | `[(1, 1), (0, 0), (0, 2)]` | PASS |
| L07-B03 | Supplemental fixture | `(1, 0)` | `[(0, 0), (2, 0), (1, 1)]` | `[(0, 0), (2, 0), (1, 1)]` | PASS |
| L07-B04 | Supplemental fixture | `(1, 1)` | `[(0, 1), (2, 1), (1, 0), (1, 2)]` | `[(0, 1), (2, 1), (1, 0), (1, 2)]` | PASS |
| L07-B05 | Supplemental fixture | `(2, 2)` | `[(1, 2), (2, 1)]` | `[(1, 2), (2, 1)]` | PASS |
| L07-C01 | Official maze | `(1, 1)` | `[(2, 1), (1, 2)]` | `[(2, 1), (1, 2)]` | PASS |
| L07-C02 | Supplemental fixture | `(1, 1)` | `[(0, 1), (2, 1), (1, 0), (1, 2)]` | `[(0, 1), (2, 1), (1, 0), (1, 2)]` | PASS |
| L07-C03 | Official maze | `(5, 8)` | `[(4, 8), (6, 8), (5, 7)]` | `[(4, 8), (6, 8), (5, 7)]` | PASS |
| L07-C04 | Official maze | `(10, 10)` | `[(9, 10), (11, 10)]` | `[(9, 10), (11, 10)]` | PASS |

#### Functional Verification Summary

| Verification | Result |
|---|---:|
| Official maze and supplemental fixture tests | 15/15 PASS |
| Existing ticket-router regression tests | 24/24 PASS |
| Combined automated tests | 39/39 PASS |
| Confirmed test predictions | 15/15 |
| Disproved test predictions | 0 |
| Observed execution exceptions | 0 |
| Observed functional defects | 0 |

#### Executed Test Commands

    python3 -B maze.py
    python3 -B -u -m unittest -v test_search
    python3 -B -u -m unittest -v test_router

#### Final Start-State Demonstration

    neighbors(grid, (1, 1)) = [(2, 1), (1, 2)]

| Direction | Candidate state | Observation |
|---|---|---|
| Up | (0, 1) | Wall; excluded |
| Down | (2, 1) | Valid; returned first |
| Left | (1, 0) | Wall; excluded |
| Right | (1, 2) | Valid; returned second |

The observed output matches the documented prediction.

#### Boundary Verification

The official maze has a completely walled outer perimeter.
Consequently, a valid open state cannot occupy the outermost
row or column of that maze.

The supplemental three-by-three open grid was used to
exercise negative and positive coordinate boundaries.

The supplemental tests confirmed that out-of-bounds
destinations are excluded and that negative Python indices
cannot wrap around to the opposite side of the maze.

The official maze was not modified to manufacture these
boundary conditions.

#### Implementation Contract and Limitations

The neighbors function assumes that its supplied source
state is a valid maze position.

It returns directly reachable open destinations as a list
of coordinate tuples, preserving Up, Down, Left, Right
ordering.

It accepts open floor, start, and goal cells as destinations.
Walls and out-of-bounds destinations are excluded.

The function does not perform a search or calculate a path.
Those behaviors remain outside the scope of Lesson 7.

#### Regression and Integrity Evidence

All 24 existing router regression tests passed.

The maze remained unchanged during neighbor generation.
Repeated calls returned identical results.

The implementation and test fingerprints remained
unchanged throughout functional verification.

No router changes, dataset changes, third-party dependencies,
or later search algorithms were introduced.

#### Retained Terminal Evidence

Complete test output was preserved outside the repository
in the Lesson 7 recovery evidence directory:

    ai101-ticket-triage_recovery/lesson-07-states-moves/evidence/run.WjPIPs/

Evidence files:

- neighbor-tests.log
- router-regression.log
- start-state.log

The engineering results confirm all fifteen documented
functional test predictions.

The independently authored conceptual explanations and
hand-worked academic representations remain separate
from these engineering verification records.

#### Engineering Conclusion

The required neighbors(maze, state) interface passed all
approved functional checks.

Existing project behavior was preserved.

The implementation is ready for final owner review and
controlled Git staging.


---

# Lesson 8 — Breadth-First Search

## 1. Pre-implementation engineering record

Course: AI101
Unit: 02
Lesson: 08
Date: 2026-12-26
Repository: ai101-ticket-triage
Branch: my-work
Course version: v1.0
Baseline: b133f02f91ec89eac6d6ff5bca770fa97578eca7
Engineering reference: L08-PRE-001

The external AI engineering agent proposed the design and
predictions below. The engineering owner reviewed and
authorized them before implementation.

No BFS implementation or BFS execution was used to establish
these predictions.

## 2. Repository inspection and contract clarification

Inspection established that the original v1.0 repository
did not contain search.py.

The existing search.py was created during Lesson 7 and
contains the following interface:

    neighbors(maze, state)

The existing maze loader returns:

    (grid, start, goal)

No existing BFS return contract was identified during
the repository interface inspection.

The proposed BFS contract was submitted to Maestro for
clarification and approved before implementation.

The existing neighbors() function and maze loader will
remain unchanged.

## 3. Approved BFS contract

Required function:

    bfs(maze)

Input:

    (grid, start, goal)

Return:

    (path, explored, max_frontier)

A reachable path will contain an ordered list of coordinate
tuples beginning at the start and ending at the goal.

An unreachable search will return:

    (None, explored, max_frontier)

Path length will measure moves rather than coordinates:

    len(path) - 1

The start and goal are included in a successful path.

## 4. Proposed engineering design

The implementation will use Python standard-library
components only.

| Component | Proposed responsibility |
|---|---|
| collections.deque | FIFO frontier |
| Visited set | Prevent duplicate discovery |
| Parent dictionary | Record first discovery relationships |
| Explored counter | Count states removed from the frontier |
| Maximum frontier | Record the largest observed queue |
| Existing neighbors() | Supply valid ordered moves |

The initial frontier will contain the start state.

The start will be recorded as visited immediately and
will have no predecessor.

Newly discovered states will be recorded as visited before
they can be enqueued again.

Parent relationships will be established on first discovery
and will not be overwritten.

The goal will count as explored when removed from the queue.
The goal will not be expanded.

The initial frontier size of one will be included in
maximum-frontier measurement.

Path reconstruction will follow parent relationships from
the goal to the start and reverse the collected sequence.

## 5. Official maze observations

| Property | Value |
|---|---|
| Rows | 13 |
| Columns | 12 |
| Start | (1, 1) |
| Goal | (11, 10) |
| Coordinate indexing | Zero-based |
| Movement cost | One per valid move |
| Neighbor order | Up, Down, Left, Right |

The existing repository maze and movement interface will
not be modified.

## 6. Pre-execution predictions

All measurements in this section are predictions.
They are not observed execution results.

### L08-A01 — Official repository maze

| Measurement | Prediction |
|---|---|
| Reachable | Yes |
| Path length | 21 moves |
| Path coordinates | 22 |
| Explored states | 51 |
| Maximum frontier | 3 |

Expected initial exploration order:

    (1, 1)
    (2, 1)
    (1, 2)

Subsequent exploration should proceed in increasing
movement distance using FIFO ordering.

Predicted route:

| Direction | Moves | Destination |
|---|---:|---|
| Right | 3 | (1, 4) |
| Down | 2 | (3, 4) |
| Left | 1 | (3, 3) |
| Down | 2 | (5, 3) |
| Right | 5 | (5, 8) |
| Down | 4 | (9, 8) |
| Right | 2 | (9, 10) |
| Down | 2 | (11, 10) |

The exploration count and maximum frontier are manual
engineering estimates and require execution verification.

### L08-B01 — Unreachable goal

Supplemental grid:

    S.#
    ..#
    ##G

Start: (0, 0)
Goal: (2, 2)

| Measurement | Prediction |
|---|---|
| Reachable | No |
| Path | None |
| Explored states | 4 |
| Maximum frontier | 2 |
| Final frontier | Empty |

The search should terminate after processing all four
reachable states.

No invalid parent chain should be reconstructed.

### L08-B02 — Narrow corridor

Supplemental grid:

    S...G

Start: (0, 0)
Goal: (0, 4)

| Measurement | Prediction |
|---|---|
| Reachable | Yes |
| Path length | 4 |
| Explored states | 5 |
| Maximum frontier | 1 |

Only one undiscovered forward destination should remain
available at each intermediate position.

### L08-B03 — Cycles and multiple routes

Supplemental grid:

    S..
    ...
    ..G

Start: (0, 0)
Goal: (2, 2)

| Measurement | Prediction |
|---|---|
| Reachable | Yes |
| Path length | 4 |
| Explored states | 9 |
| Maximum frontier | 3 |

Predicted deterministic path:

    (0, 0)
    (1, 0)
    (2, 0)
    (2, 1)
    (2, 2)

The existing neighbor ordering should cause downward
movement to be considered before rightward movement
when both are available from the initial state.

Multiple incoming routes should not cause duplicate
frontier entries or overwritten parent relationships.

### L08-B04 — Start equals goal

Supplemental grid:

    S

Start: (0, 0)
Goal: (0, 0)

The start and goal coordinates will be supplied directly
through the approved tuple interface.

| Measurement | Prediction |
|---|---|
| Reachable | Yes |
| Path | [(0, 0)] |
| Path length | 0 |
| Explored states | 1 |
| Maximum frontier | 1 |

No neighbor expansion should be required.

### L08-B05 — Adjacent goal with pending states

Supplemental grid:

    SG
    ..

Start: (0, 0)
Goal: (0, 1)

| Measurement | Prediction |
|---|---|
| Reachable | Yes |
| Path length | 1 |
| Explored states | 3 |
| Maximum frontier | 2 |

Predicted exploration order:

    (0, 0)
    (1, 0)
    (0, 1)

The goal should be discovered during the initial expansion
but should not terminate the search until removed from
the FIFO frontier.

## 7. Anticipated engineering defects

The verification process will account for:

- Incorrect FIFO ordering.
- Duplicate frontier entries.
- Delayed visited-state registration.
- Overwritten parent relationships.
- Incorrect path reversal.
- Incorrect path-length measurement.
- Premature termination upon goal discovery.
- Failure to count the goal as explored.
- Incorrect maximum-frontier measurement.
- Failure to terminate on unreachable goals.
- Accidental maze mutation.
- Modification of existing neighbor behavior.

Execution errors and algorithmic logic defects will be
classified separately if encountered.

## 8. Planned verification

The verification process will include:

- Official repository maze verification.
- Path endpoint and consecutive-move validation.
- Unreachable-goal behavior.
- Narrow-corridor behavior.
- Cyclic and multiple-route behavior.
- Deterministic parent selection.
- Identical start and goal.
- Goal removal versus discovery.
- Input preservation.
- Repeatability.
- Existing 15 neighbor regression tests.
- Existing 24 router regression tests.
- Complete automated test discovery.
- Prediction and observation reconciliation.

A small-maze exploration trace will document the frontier,
visited states, parent relationships, goal processing
and reconstructed path.

The shortest-path explanation will be limited to the
approved equal-cost movement assumption.

## 9. Change control

Proposed authorized implementation files:

- search.py
- test_search.py
- RESULTS.md

All existing supporting interfaces, datasets and unrelated
coursework will remain unchanged.

No third-party dependencies or alternative search
algorithms will be introduced.

Original predictions will be preserved.

Any differences between predicted and measured outcomes
will be documented and investigated rather than silently
corrected.

## 10. Pre-implementation checkpoint

Engineering design: Approved.
Interface clarification: Approved by Maestro.
Prediction record: Registered.
BFS implementation: Not performed at this checkpoint.
BFS execution: Not performed at this checkpoint.
Measured results: Pending.


## 11. Measured BFS execution results

Execution environment: Python 3.13.5.

The production implementation was executed against the
official repository maze and five supplemental fixtures.
The original pre-implementation predictions above have
been retained without modification.

### Required measured result

```text
bfs | maze | path 21, explored 53, max frontier 4
```

### Prediction and measurement comparison

| Fixture | Predicted (moves, explored, peak) | Actual (moves, explored, peak) | Reachable |
|---|---|---|---|
| L08-A01 OFFICIAL MAZE | `(21, 51, 3)` | `(21, 53, 4)` | True |
| L08-B01 UNREACHABLE | `(None, 4, 2)` | `(None, 4, 2)` | False |
| L08-B02 CORRIDOR | `(4, 5, 1)` | `(4, 5, 1)` | True |
| L08-B03 CYCLIC MAZE | `(4, 9, 3)` | `(4, 9, 3)` | True |
| L08-B04 START EQUALS GOAL | `(0, 1, 1)` | `(0, 1, 1)` | True |
| L08-B05 ADJACENT GOAL | `(1, 3, 2)` | `(1, 3, 2)` | True |

Six fixtures were verified. Sixteen of eighteen individual
predicted measurements matched the observed measurements.
The two differences were confined to the official maze.

## 12. Actual returned paths

### L08-A01 OFFICIAL MAZE

- Reachable: True
- Moves: 21
- Explored states: 53
- Maximum frontier: 4

```text
[(1, 1), (1, 2), (1, 3), (1, 4), (2, 4), (3, 4), (3, 3), (4, 3), (5, 3), (5, 4), (5, 5), (5, 6), (5, 7), (5, 8), (6, 8), (7, 8), (8, 8), (9, 8), (9, 9), (9, 10), (10, 10), (11, 10)]
```

### L08-B01 UNREACHABLE

- Reachable: False
- Moves: None
- Explored states: 4
- Maximum frontier: 2

```text
None
```

### L08-B02 CORRIDOR

- Reachable: True
- Moves: 4
- Explored states: 5
- Maximum frontier: 1

```text
[(0, 0), (0, 1), (0, 2), (0, 3), (0, 4)]
```

### L08-B03 CYCLIC MAZE

- Reachable: True
- Moves: 4
- Explored states: 9
- Maximum frontier: 3

```text
[(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)]
```

### L08-B04 START EQUALS GOAL

- Reachable: True
- Moves: 0
- Explored states: 1
- Maximum frontier: 1

```text
[(0, 0)]
```

### L08-B05 ADJACENT GOAL

- Reachable: True
- Moves: 1
- Explored states: 3
- Maximum frontier: 2

```text
[(0, 0), (0, 1)]
```

### Official maze path overlay

The asterisk represents a path coordinate other than
the start or goal. Walls and unused cells retain their
original representation.

```text
############
#S***#.....#
#.##*#.###.#
#.#**#...#.#
#.#*####.#.#
#.#******#.#
#.######*#.#
#......#*#.#
######.#*#.#
#......#***#
#.########*#
#.........G#
############
```

The official route contains 22 coordinates and 21 moves.
All consecutive coordinates passed the existing neighbors
check and the single-cell Manhattan distance check.
The path begins at (1, 1) and ends at (11, 10).

## 13. Runtime state accounting

| Measurement | Observed value |
|---|---:|
| Discovered states | 56 |
| Removed / explored states | 53 |
| Expanded states | 52 |
| Maximum frontier | 4 |
| Remaining frontier | 3 |

Remaining FIFO states: `[(11, 3), (1, 9), (6, 10)]`

The observed counts reconcile as follows:

```text
56 discovered = 53 removed + 3 remaining
53 removed = 52 expanded + 1 goal
```

A discovered state has been registered as visited and
placed in the queue. An explored state has been removed
from the queue. The goal is counted as explored but is
not expanded because the search terminates at removal.

### Recorded official removal order

```text
[(1, 1), (2, 1), (1, 2), (3, 1), (1, 3), (4, 1), (1, 4), (5, 1), (2, 4), (6, 1), (3, 4), (7, 1), (3, 3), (7, 2), (4, 3), (7, 3), (5, 3), (7, 4), (5, 4), (7, 5), (5, 5), (7, 6), (5, 6), (8, 6), (5, 7), (9, 6), (5, 8), (9, 5), (4, 8), (6, 8), (9, 4), (3, 8), (7, 8), (9, 3), (3, 7), (8, 8), (9, 2), (3, 6), (9, 8), (9, 1), (2, 6), (9, 9), (10, 1), (1, 6), (9, 10), (11, 1), (1, 7), (8, 10), (10, 10), (11, 2), (1, 8), (7, 10), (11, 10)]
```

### Recorded official discovery order

```text
[(1, 1), (2, 1), (1, 2), (3, 1), (1, 3), (4, 1), (1, 4), (5, 1), (2, 4), (6, 1), (3, 4), (7, 1), (3, 3), (7, 2), (4, 3), (7, 3), (5, 3), (7, 4), (5, 4), (7, 5), (5, 5), (7, 6), (5, 6), (8, 6), (5, 7), (9, 6), (5, 8), (9, 5), (4, 8), (6, 8), (9, 4), (3, 8), (7, 8), (9, 3), (3, 7), (8, 8), (9, 2), (3, 6), (9, 8), (9, 1), (2, 6), (9, 9), (10, 1), (1, 6), (9, 10), (11, 1), (1, 7), (8, 10), (10, 10), (11, 2), (1, 8), (7, 10), (11, 10), (11, 3), (1, 9), (6, 10)]
```

## 14. Prediction discrepancy investigation

### L08-DIS-001: Explored states

- Predicted: 51
- Observed: 53
- Difference: +2
- Classification: Pre-execution prediction error
- Disposition: Resolved; no production correction required

The manual estimate understated the number of states
removed before and including the goal. BFS processes
competing branches in FIFO order rather than following
only the final solution path.

The runtime observer recorded 53 removals, including the
goal. The production counter returned the same value.
There were no duplicate removals.

### L08-DIS-002: Maximum frontier

- Predicted: 3
- Observed: 4
- Difference: +1
- Classification: Pre-execution prediction error
- Disposition: Resolved; no production correction required

The manual estimate understated the number of competing
states waiting in the FIFO frontier simultaneously.
The runtime observer measured a peak of four, matching
the production measurement.

The original intermediate manual calculations were not
recorded, so the exact arithmetic step responsible for
either estimation difference cannot be established.

Neither difference represented a failed automated test,
syntax error, import error, runtime exception or observed
production logic defect. The original predictions were
not adjusted retrospectively.

## 15. Breadth-first search execution trace

The supplemental cyclic fixture uses the following grid:

```text
S..
...
..G
```

The following trace was captured while executing the
production BFS function with temporary queue and neighbor
observers. No separate search implementation was used.

Discovery records and parent relationships are derived
from observed queue operations. They are not direct
access to private local variables inside bfs().

The queue is shown in FIFO order, with the next state
to be removed on the left.

```text
Event 00: INITIAL
State: None
Frontier: [(0, 0)]
Discovered: [(0, 0)]
Observed parent links: {(0, 0): None}

Event 01: REMOVE
State: (0, 0)
Frontier: []
Discovered: [(0, 0)]
Observed parent links: {(0, 0): None}

Event 02: DISCOVER
State: (1, 0)
Frontier: [(1, 0)]
Discovered: [(0, 0), (1, 0)]
Observed parent links: {(0, 0): None, (1, 0): (0, 0)}

Event 03: DISCOVER
State: (0, 1)
Frontier: [(1, 0), (0, 1)]
Discovered: [(0, 0), (1, 0), (0, 1)]
Observed parent links: {(0, 0): None, (1, 0): (0, 0), (0, 1): (0, 0)}

Event 04: REMOVE
State: (1, 0)
Frontier: [(0, 1)]
Discovered: [(0, 0), (1, 0), (0, 1)]
Observed parent links: {(0, 0): None, (1, 0): (0, 0), (0, 1): (0, 0)}

Event 05: DISCOVER
State: (2, 0)
Frontier: [(0, 1), (2, 0)]
Discovered: [(0, 0), (1, 0), (0, 1), (2, 0)]
Observed parent links: {(0, 0): None, (1, 0): (0, 0), (0, 1): (0, 0), (2, 0): (1, 0)}

Event 06: DISCOVER
State: (1, 1)
Frontier: [(0, 1), (2, 0), (1, 1)]
Discovered: [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1)]
Observed parent links: {(0, 0): None, (1, 0): (0, 0), (0, 1): (0, 0), (2, 0): (1, 0), (1, 1): (1, 0)}

Event 07: REMOVE
State: (0, 1)
Frontier: [(2, 0), (1, 1)]
Discovered: [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1)]
Observed parent links: {(0, 0): None, (1, 0): (0, 0), (0, 1): (0, 0), (2, 0): (1, 0), (1, 1): (1, 0)}

Event 08: DISCOVER
State: (0, 2)
Frontier: [(2, 0), (1, 1), (0, 2)]
Discovered: [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
Observed parent links: {(0, 0): None, (1, 0): (0, 0), (0, 1): (0, 0), (2, 0): (1, 0), (1, 1): (1, 0), (0, 2): (0, 1)}

Event 09: REMOVE
State: (2, 0)
Frontier: [(1, 1), (0, 2)]
Discovered: [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
Observed parent links: {(0, 0): None, (1, 0): (0, 0), (0, 1): (0, 0), (2, 0): (1, 0), (1, 1): (1, 0), (0, 2): (0, 1)}

Event 10: DISCOVER
State: (2, 1)
Frontier: [(1, 1), (0, 2), (2, 1)]
Discovered: [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (2, 1)]
Observed parent links: {(0, 0): None, (1, 0): (0, 0), (0, 1): (0, 0), (2, 0): (1, 0), (1, 1): (1, 0), (0, 2): (0, 1), (2, 1): (2, 0)}

Event 11: REMOVE
State: (1, 1)
Frontier: [(0, 2), (2, 1)]
Discovered: [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (2, 1)]
Observed parent links: {(0, 0): None, (1, 0): (0, 0), (0, 1): (0, 0), (2, 0): (1, 0), (1, 1): (1, 0), (0, 2): (0, 1), (2, 1): (2, 0)}

Event 12: DISCOVER
State: (1, 2)
Frontier: [(0, 2), (2, 1), (1, 2)]
Discovered: [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (2, 1), (1, 2)]
Observed parent links: {(0, 0): None, (1, 0): (0, 0), (0, 1): (0, 0), (2, 0): (1, 0), (1, 1): (1, 0), (0, 2): (0, 1), (2, 1): (2, 0), (1, 2): (1, 1)}

Event 13: REMOVE
State: (0, 2)
Frontier: [(2, 1), (1, 2)]
Discovered: [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (2, 1), (1, 2)]
Observed parent links: {(0, 0): None, (1, 0): (0, 0), (0, 1): (0, 0), (2, 0): (1, 0), (1, 1): (1, 0), (0, 2): (0, 1), (2, 1): (2, 0), (1, 2): (1, 1)}

Event 14: REMOVE
State: (2, 1)
Frontier: [(1, 2)]
Discovered: [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (2, 1), (1, 2)]
Observed parent links: {(0, 0): None, (1, 0): (0, 0), (0, 1): (0, 0), (2, 0): (1, 0), (1, 1): (1, 0), (0, 2): (0, 1), (2, 1): (2, 0), (1, 2): (1, 1)}

Event 15: DISCOVER
State: (2, 2)
Frontier: [(1, 2), (2, 2)]
Discovered: [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (2, 1), (1, 2), (2, 2)]
Observed parent links: {(0, 0): None, (1, 0): (0, 0), (0, 1): (0, 0), (2, 0): (1, 0), (1, 1): (1, 0), (0, 2): (0, 1), (2, 1): (2, 0), (1, 2): (1, 1), (2, 2): (2, 1)}

Event 16: REMOVE
State: (1, 2)
Frontier: [(2, 2)]
Discovered: [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (2, 1), (1, 2), (2, 2)]
Observed parent links: {(0, 0): None, (1, 0): (0, 0), (0, 1): (0, 0), (2, 0): (1, 0), (1, 1): (1, 0), (0, 2): (0, 1), (2, 1): (2, 0), (1, 2): (1, 1), (2, 2): (2, 1)}

Event 17: REMOVE
State: (2, 2)
Frontier: []
Discovered: [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (2, 1), (1, 2), (2, 2)]
Observed parent links: {(0, 0): None, (1, 0): (0, 0), (0, 1): (0, 0), (2, 0): (1, 0), (1, 1): (1, 0), (0, 2): (0, 1), (2, 1): (2, 0), (1, 2): (1, 1), (2, 2): (2, 1)}
GOAL REMOVED: Search terminates

Queue sizes after every queue operation:
[1, 0, 1, 2, 1, 2, 3, 2, 3, 2, 3, 2, 3, 2, 1, 2, 1, 0]
Reconstructed path: [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)]
Path length: 4
```

### Frontier accounting verification

The checkpoint sequence below records initialization
followed by the queue size after each completed search
iteration, including goal removal.

```text
Predicted: [1, 2, 3, 3, 3, 3, 2, 2, 1, 0]
Observed:  [1, 2, 3, 3, 3, 3, 2, 2, 1, 0]
```

All equivalent checkpoints agree. The peak queue size
was three. The supplementary runtime observation verifies
the intermediate queue sizes that the permanent unit test
does not assert individually.

### Goal discovery versus removal

Event 15 discovered the goal (2, 2).
Event 16 removed (1, 2), which was already waiting.
Event 17 removed the goal and terminated the search.

The goal was counted as explored without being expanded.

### Parent-chain reconstruction

Each newly discovered state receives its first parent.
Previously visited states are skipped, preventing a later
route from replacing the original parent relationship.

Following the observed relationships backwards gives:

```text
(2, 2) -> (2, 1) -> (2, 0) -> (1, 0) -> (0, 0)
```

Reversing that chain produces:

```text
(0, 0) -> (1, 0) -> (2, 0) -> (2, 1) -> (2, 2)
```

Five coordinates represent four moves.

## 16. Interpretation of BFS behavior

### FIFO and level-order exploration

The frontier processes the oldest waiting state first.
Newly discovered neighbors are appended behind states
already waiting. This causes BFS to process states in
nondecreasing distance from the start.

### Visited-state protection and cycles

A state is marked visited before it is added to the
frontier. This prevents duplicate queue entries when
multiple routes lead to the same coordinate and prevents
cycles from causing repeated exploration.

The cyclic fixture discovered and removed nine distinct
coordinates without duplicate queue entries.

### Equal-cost shortest-path guarantee

Every legal movement in this maze has the same cost.
BFS examines shorter movement distances before longer
ones. Therefore, the first discovery of a state establishes
a minimum-move route to that state.

Following first-discovery parents back from the goal
preserves that minimum-move route. The neighbor ordering
determines which equally short route is selected when
multiple solutions exist.

This guarantee does not extend to minimizing total cost
when movement costs differ. A route with fewer moves can
have a greater total cost than a longer route.

### Unreachable goal behavior

The unreachable fixture exhausted its frontier after
exploring four reachable states. The goal was never
discovered. The function returned (None, 4, 2) without
attempting to reconstruct a nonexistent path.

### Measurement interpretation

Path length describes the solution size in moves.
Explored states describe how much search work was done
under the removal-counting convention.
Maximum frontier describes the peak number of states
waiting in the queue, not total program memory usage.

These measurements need not be equal because BFS may
investigate branches that do not become part of the
returned solution.

## 17. Automated verification and regression

### Commands executed

```sh
python3 -B -m unittest -v test_search.TestBFS
python3 -B -m unittest discover -v
```

| Verification | Result |
|---|---:|
| Dedicated BFS tests | 15/15 passed |
| Existing neighbor tests | 15/15 passed |
| Existing router tests | 24/24 passed |
| Complete regression suite | 54/54 passed |
| Supplemental runtime fixtures | 6/6 verified |
| Runtime verification failures | 0 |
| Prediction differences | 2 |

The dedicated BFS run took 0.002 seconds.
The complete regression run took 0.004 seconds.
These are observed execution times, not performance
guarantees.

All three execution operations returned exit code zero.
The dedicated BFS tests are included in the full suite
and are not counted twice.

### Evidence preservation

The original prediction record, production source and
test source were verified unchanged during execution.
The external verification script, complete execution
logs, measurements, repository status records and
fingerprint manifest were retained outside the repository.

No production corrections were required by the observed
test and measurement results.

# Lesson 9 — Depth-First Search and Comparing Searches

## 1. Preimplementation engineering record

Engineering reference: L09-PRE-001
Baseline: d58422870e8a5bbf13e55eb463108a22f197990b
Branch: my-work

The following engineering design, manual trace and
predictions were reviewed and authorized before DFS
implementation or execution.

Predictions are retained separately from measured results.
Differences will be documented rather than retroactively
changing the prediction record.

## 2. Approved search architecture

The existing bfs(maze) and neighbors(maze, state)
implementations will remain unchanged.

The proposed dfs(maze) implementation will:

- Accept the existing (grid, start, goal) tuple.
- Use an iterative Python list stack.
- Initialize the frontier with the start state.
- Add states using append().
- Remove the newest state using pop().
- Use neighbors(grid, state) without modification.
- Preserve Up, Down, Left, Right enumeration.
- Insert eligible neighbors in their returned order.
- Mark states visited upon discovery.
- Assign each non-start state its first parent.
- Initialize the start parent to None.
- Prevent repeated discovery and expansion.
- Detect the goal upon removal.
- Reconstruct the path through parent relationships.
- Reverse the reconstructed path before returning it.
- Return (path, explored, max_frontier).
- Return (None, explored, max_frontier) upon exhaustion.

No recursion, external dependencies, weighted search,
heuristics or unrelated interface changes are planned.

## 3. Controlled comparison and metric definitions

BFS and DFS will use the same maze, starting state,
goal state, neighbor function and measurement definitions.

The primary experimental difference is FIFO versus
LIFO frontier removal.

A Python list supports stack behavior because append()
adds an item to the end and pop() removes the last item.

BFS processes the oldest pending state first.
DFS processes the newest pending state first.

Path length:
The number of moves between consecutive path states.
For a successful path, this equals len(path) - 1.

Discovered:
States registered as visited, including the start.

Explored:
States removed from the frontier, including the goal.
Generated neighbors and pending frontier states do not
count as explored.

Expanded:
Removed states for which neighbors are examined.
The goal is counted as explored but is not expanded.

Maximum frontier:
The largest simultaneous frontier occupancy, measured
after initialization and after each insertion.
Removal cannot increase frontier occupancy.

The maximum frontier is not the total number of
insertions or the total memory used by the algorithm.

## 4. Official maze baseline

Fixture: L09-A01

Maze dimensions: 13 rows by 12 columns.
Start: (1, 1)
Goal: (11, 10)
Traversable cells: 67.

Previously measured Lesson 8 BFS baseline:

- Reachable: Yes
- Path length: 21 moves
- Path states: 22
- Discovered: 56
- Explored: 53
- Expanded: 52
- Maximum frontier: 4
- Remaining frontier: 3

These are historical BFS measurements.
Both algorithms will be executed for the Lesson 9
comparison.

## 5. Official DFS preimplementation predictions

Fixture: L09-A01

At the start, the valid neighbors are:

(2, 1), followed by (1, 2).

BFS should remove (2, 1) next.
DFS should remove (1, 2) next because it was added last.

The predicted DFS branch selections are:

| Junction | Pending alternative | Next removal |
|---|---|---|
| (1, 1) | (2, 1) | (1, 2) |
| (5, 8) | (4, 8) | (6, 8) |
| (9, 10) | (8, 10) | (10, 10) |

The predicted movement sequence is:

R3 D2 L1 D2 R5 D4 R2 D2

Predicted DFS measurements:

| Measurement | Prediction |
|---|---:|
| Reachable | Yes |
| Path length | 21 |
| Path states | 22 |
| Discovered | 25 |
| Explored | 22 |
| Expanded | 21 |
| Maximum frontier | 4 |
| Remaining frontier | 3 |

The predicted remaining stack, bottom to top:

[(2, 1), (4, 8), (8, 10)]

DFS is predicted to follow the successful branch without
removing the three pending alternatives.

Compared with the historical BFS measurements, DFS is
predicted to explore 31 fewer states, approximately
58.49 percent fewer, while returning the same path
length and reaching the same peak frontier occupancy.

This prediction does not establish a universal speed,
memory or shortest-path advantage.

DFS may reduce exploration while producing a longer
path on another maze. The outcome depends on maze
structure, branching and neighbor ordering.

## 6. Controlled shortest-path counterexample

Fixture: L09-B01

A supplemental maze is proposed because the official
maze is predicted to produce tied path lengths.

Maze:

    S..
    .#.
    G..

Coordinate labels:

    S B C
    A # D
    G F E

| Label | Coordinate |
|---|---|
| S | (0, 0) |
| A | (1, 0) |
| B | (0, 1) |
| C | (0, 2) |
| D | (1, 2) |
| E | (2, 2) |
| F | (2, 1) |
| G | (2, 0) |

The same movement rules and neighbor order will
be used by both algorithms.

BFS is predicted to find:

S -> A -> G

DFS is predicted to find:

S -> B -> C -> D -> E -> F -> G

The longer DFS route is legal but is not shortest.

## 7. Manual DFS trace before implementation

Fixture: L09-B01

Stack notation is bottom to top.
The rightmost entry is removed first.
Visited entries are cumulative.

| Removed | Stack afterward | Visited afterward | New parent links |
|---|---|---|---|
| Initial | [S] | S | S:None |
| S | [A,B] | S,A,B | A:S; B:S |
| B | [A,C] | S,A,B,C | C:B |
| C | [A,D] | S,A,B,C,D | D:C |
| D | [A,E] | S,A,B,C,D,E | E:D |
| E | [A,F] | S,A,B,C,D,E,F | F:E |
| F | [A,G] | S,A,B,C,D,E,F,G | G:F |
| G | [A] | S,A,B,C,D,E,F,G | Goal removed |

State A is discovered before B but remains pending
while DFS follows the most recently inserted branch.

Parent reconstruction from the goal:

G -> F -> E -> D -> C -> B -> S -> None

Reversing the chain produces:

S -> B -> C -> D -> E -> F -> G

Predicted DFS stack sizes after initialization and
each complete removal/processing iteration:

[1, 2, 2, 2, 2, 2, 2, 1]

Predicted comparison:

| Measurement | BFS | DFS |
|---|---:|---:|
| Path length | 2 | 6 |
| Path states | 3 | 7 |
| Discovered | 5 | 8 |
| Explored | 4 | 7 |
| Expanded | 3 | 6 |
| Maximum frontier | 2 | 2 |
| Remaining frontier | 1 | 1 |

These are manual predictions, not execution results.

## 8. Expected interpretation

BFS examines states in increasing distance from the
start when every move has equal cost. Its first goal
removal therefore provides a shortest path.

DFS follows the newest pending branch without requiring
that branch to have the smallest distance from the start.

Visited tracking prevents repeated expansion in cycles.
First-discovery parent links allow a valid route to be
reconstructed without overwriting earlier discoveries.

BFS is preferred when shortest path length is required
and every move has equal cost.

DFS may be appropriate when any valid route is acceptable
and frontier memory is a stronger constraint, provided
the actual search structure supports that choice.

A smaller explored count does not necessarily imply a
shorter path, lower peak frontier occupancy, lower total
memory consumption or faster execution.

One maze cannot establish universal superiority.

## 9. Planned validation

Twelve dedicated DFS test methods are proposed:

1. Official maze reachability.
2. Correct start and goal.
3. Legal consecutive transitions.
4. Compatible return structure.
5. Unreachable goal and frontier exhaustion.
6. Start equals goal.
7. Cycles and repeated expansion prevention.
8. Deterministic LIFO behavior.
9. Parent-chain validity.
10. Non-shortest-path counterexample.
11. Input preservation.
12. Repeated execution consistency.

Existing static regression inventory:

- Router: 24
- Neighbors: 15
- BFS: 15
- Proposed DFS: 12
- Projected total: 66

The complete regression suite will be executed after
implementation. Search comparisons and independent
path legality checks will use the production functions.

Supplemental validation will check removal behavior,
frontier occupancy and repeated expansion without
changing the public search interface.

Predicted official metrics will not be hard-coded into
the production algorithm.

## 10. Change control and execution hold

Authorized implementation scope:

- search.py
- test_search.py
- RESULTS.md

The existing BFS implementation, neighbor implementation,
maze loader, official fixture, router and prior tests
will be preserved.

The original documentation and protected source files
have an external recovery checkpoint.

DFS implementation, execution, measured results,
staging, commit and remote delivery remain separate
engineering operations.

End of preimplementation prediction record.

## 11. Measured search results

Engineering reference: L09-VAL-001

The following results were measured after the
preimplementation prediction record was frozen.
Both production algorithms used the same official
maze, movement rules and neighbor enumeration.

    bfs | maze | path 21, explored 53, max frontier 4
    dfs | maze | path 21, explored 22, max frontier 4

| Measurement | BFS | DFS |
|---|---:|---:|
| Moves | 21 | 21 |
| Path states | 22 | 22 |
| Discovered | 56 | 25 |
| Explored | 53 | 22 |
| Expanded | 52 | 21 |
| Maximum frontier | 4 | 4 |
| Legal moves verified | 21 | 21 |
| Remaining frontier | 3 | 3 |

## 12. Official path verification

Both algorithms returned the following identical path:

    (1, 1) -> (1, 2) -> (1, 3) -> (1, 4) -> (2, 4)
    (3, 4) -> (3, 3) -> (4, 3) -> (5, 3) -> (5, 4)
    (5, 5) -> (5, 6) -> (5, 7) -> (5, 8) -> (6, 8)
    (7, 8) -> (8, 8) -> (9, 8) -> (9, 9) -> (9, 10)
    (10, 10) -> (11, 10)

Movement sequence:

    R3 D2 L1 D2 R5 D4 R2 D2

The route starts at (1, 1) and ends at (11, 10).
All 22 coordinates are traversable and in bounds.
Each of the 21 transitions moves exactly one cell
horizontally or vertically without entering a wall.
No coordinates are repeated or skipped.
Each transition agrees with the recorded parent link.

Remaining BFS queue, front to back:

    [(11, 3), (1, 9), (6, 10)]

Remaining DFS stack, bottom to top:

    [(2, 1), (4, 8), (8, 10)]

## 13. Comparative interpretation

DFS explored 31 fewer states, a 58.49% reduction
relative to BFS on the official maze.

BFS removes the oldest pending state using FIFO.
It explores increasing distance layers, including
competing branches before reaching the goal.

DFS removes the newest pending state using LIFO.
The natural Up, Down, Left, Right insertion order
caused DFS to select the successful branch at each
important junction in this maze.

DFS reached the goal without removing any state
outside its final solution path. Three alternative
states remained on the stack when it terminated.

Both searches reached a maximum frontier of four.
The lower explored count therefore did not produce
a lower peak frontier on this fixture.

Explored measures cumulative removals. Maximum
frontier measures simultaneous pending states.
Neither metric alone measures elapsed runtime or
total memory consumption. The visited set and
parent dictionary also consume memory.

## 14. Supplemental fixture measurements

| Fixture | Search | Moves | Explored | Peak |
|---|---|---:|---:|---:|
| Counterexample | BFS | 2 | 4 | 2 |
| Counterexample | DFS | 6 | 7 | 2 |
| Unreachable | BFS | None | 4 | 2 |
| Unreachable | DFS | None | 4 | 2 |
| Start equals goal | BFS | 0 | 1 | 1 |
| Start equals goal | DFS | 0 | 1 | 1 |
| Cyclic | BFS | 4 | 9 | 3 |
| Cyclic | DFS | 4 | 5 | 3 |

### Controlled counterexample

BFS returned path:

    [(0, 0), (1, 0), (2, 0)]

DFS returned path:

    [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 1), (2, 0)]

BFS found the two-move route directly down the
left side. DFS followed the longer branch around
the central wall and required six moves.

Both routes were legal, but DFS returned a route
three times as long as the BFS route.
Both reached a maximum frontier of two.

The observed DFS removal sequence was:

    [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 1), (2, 0)]

The remaining stack contained:

    [(1, 0)]

This agrees with the registered manual trace.
The initially discovered downward alternative
remained pending while DFS followed the newer branch.

### Boundary and cycle behavior

Both searches exhausted all four accessible states
on the unreachable fixture and returned None.

When the start equaled the goal, both returned
a one-coordinate path, zero moves, one explored
state and a maximum frontier of one.
Neither algorithm expanded the goal.

On the cyclic fixture, both returned legal
four-move paths without repeated expansion.
BFS explored nine states and DFS explored five.
Both reached a peak frontier of three.

## 15. Prediction reconciliation

All twelve primary metric comparisons matched.
These include three previously established official
BFS baseline measurements and nine prospective
measurements across the other three comparisons.

The predicted DFS official route, discovery count,
expansion count and remaining stack also matched.
The controlled counterexample produced the
predicted paths and manual DFS removal order.

No prediction corrections were necessary.
The original preimplementation record is preserved.

## 16. Search strategy selection

BFS is the appropriate choice when the shortest
path is required and all movements have equal cost.
Its FIFO ordering processes shorter distance layers
before longer ones.

DFS can find a valid path without guaranteeing
the shortest one. It may be useful when any valid
route is acceptable and the search structure favors
deep exploration with a manageable pending frontier.

DFS does not universally guarantee a smaller
frontier, fewer explored states or lower memory use.
Changing the neighbor order can change which
branch DFS follows first and the path it returns.

A shorter path does not necessarily require fewer
explored states. Fewer explored states do not
independently establish better overall performance.

The official maze and counterexample demonstrate
why strategy selection must consider the actual
objective rather than relying on one favorable run.

## 17. Automated validation

Dedicated DFS command:

    python3 -B -m unittest test_search.TestDFS

Result: 12 tests passed.

Complete regression command:

    python3 -B -m unittest discover

Result: 66 tests passed.

Regression inventory:

- Router: 24
- Neighbors: 15
- BFS: 15
- DFS: 12

External runtime observation evaluated five
fixtures with both production search functions.
Observed and uninstrumented returns agreed.

Validation covered FIFO and LIFO operations,
discovery uniqueness, removal order, expansion
accounting, parent relationships, path legality,
frontier measurements and input preservation.

All three runtime commands returned exit code zero.
No production changes were required after validation.

# Lesson 10 - Finding Where Rules Break

## 1. Frozen baseline and evaluation boundary

Frozen repository commit: `30a1070f06d4e93ad450c0387225fe2a9b8ce391`

Router provenance: `8ee9511ec8edd6d95c499bce8cd60d6354d4f7d9`

Router Git blob: `558afeed16ca3106659e786978fd9b94c43d23b2`

Branch: `my-work`

I established the committed baseline before diagnosing individual
errors. The working repository was clean. The router, evaluator,
ticket loader and evaluation inputs matched the Lesson 6 reference.

The 240 build tickets are the development split. The existing evaluator
uses their label distribution to identify the majority category.
I used the 60 held-out tickets for measurement and diagnosis only.
I did not change rules, thresholds, priority or preprocessing, and
I did not use held-out results to select another classifier version.

## 2. Official held-out evaluation

Command: `python3 -B evaluate.py --test`

| Predictor | Correct | Incorrect | Total | Accuracy |
|---|---:|---:|---:|---:|
| Frozen router | 20 | 40 | 60 | 33.33% |
| Build-majority baseline | 20 | 40 | 60 | 33.33% |

The build split contained 80 technical, 68 billing, 60 account
and 32 other tickets. Technical was the build-majority category.

Both predictors achieved 20/60 correct. The difference in aggregate
accuracy was zero percentage points. They did not necessarily make
the same decisions: the majority predictor always returned technical,
whereas the router returned four distinct categories.

## 3. Category performance

| Expected category | Correct | Incorrect | Total | Recall |
|---|---:|---:|---:|---:|
| account | 4 | 11 | 15 | 26.67% |
| billing | 7 | 10 | 17 | 41.18% |
| technical | 1 | 19 | 20 | 5.00% |
| other | 8 | 0 | 8 | 100.00% |
| **Total** | **20** | **40** | **60** | **33.33%** |

All 12 explicit non-other predictions were correct on this split.
However, the router recognized only 12 of the 52 tickets whose
expected category was not other. This indicates limited coverage
despite accurate explicit matches in this particular evaluation.

The router returned other 48 times. Eight of those predictions were
correct and 40 were incorrect. The other category therefore had
100% recall but only 16.67% precision on the held-out data.

Technical had the lowest recall: 1/20, or 5.00%. Customers frequently
described observable behavior rather than using the specific technical
vocabulary recognized by the router.

## 4. Primary cause analysis

Every incorrect prediction followed other_default. None resulted
from an explicit category rule producing the wrong category.
That common execution mechanism does not establish a single
underlying reason for every error.

| Primary cause | Count | Share of errors |
|---|---:|---:|
| C01 - Missing keyword | 9 | 22.50% |
| C02 - Word-form mismatch | 1 | 2.50% |
| C03 - Unexpected wording | 18 | 45.00% |
| C04 - Abbreviation or shorthand | 3 | 7.50% |
| C05 - Ambiguous wording | 4 | 10.00% |
| C06 - Insufficient context | 4 | 10.00% |
| C07 - Contextual keyword ambiguity | 1 | 2.50% |
| **Total** | **40** | **100.00%** |

Unexpected wording was the largest assigned group at 18/40.
For example, T025 described repeated closing rather than using
a recognized crash term. T266 illustrates a different limitation:
the plural accounts does not match the whole-word keyword account.

T126 demonstrates a contextual limitation. Code was present, but
the frozen verification condition required text or factor.
T140 illustrates missing context because the message does not
identify what will not open.

The complete one-to-one investigation appears in ERRORS.md.

## 5. Fixability assessment

| Expected category | Misses | F01 | F02 |
|---|---:|---:|---:|
| Account | 11 | 7 | 4 |
| Billing | 10 | 8 | 2 |
| Technical | 19 | 15 | 4 |
| **Total** | **40** | **30** | **10** |

I judged 30 of the 40 misses (75%) plausibly fixable by another
reasonable rule because their wording contained potentially useful
category-specific evidence. I judged 10 (25%) unlikely to be solved
reliably through written rules because of ambiguity, missing context
or substantial overlap between reasonable interpretations.

These are judgments, not measured corrections. For example, T277
suggests subscription cancellation, but cancellation alone would
not identify a category reliably. T185 could involve authentication
or an unrelated Google feature. Reasonable reviewers may disagree
about borderline tickets.

I did not implement or evaluate any additional rule. The assessment
does not establish that 30 more predictions would become correct,
that existing successes would be preserved or that any improvement
would generalize to unseen tickets.

## 6. Existing maze search validation

I validated the existing breadth-first search without replacing
the search algorithm, state representation or neighbor function.
The official maze contains 13 rows and 12 columns. A state is a
zero-based (row, column) coordinate. Each legal orthogonal move
has equal cost. Walls are not traversable.

- Start: `(1, 1)`
- Goal: `(11, 10)`
- Path coordinates: 22
- Path moves: 21
- Discovered states: 56
- Explored states: 53
- Maximum frontier: 4
- States remaining in frontier: 3

### Returned path

    (1, 1) -> (1, 2) -> (1, 3) -> (1, 4) -> (2, 4) ->
    (3, 4) -> (3, 3) -> (4, 3) -> (5, 3) -> (5, 4) ->
    (5, 5) -> (5, 6) -> (5, 7) -> (5, 8) -> (6, 8) ->
    (7, 8) -> (8, 8) -> (9, 8) -> (9, 9) -> (9, 10) ->
    (10, 10) -> (11, 10)

### Path validity

The first and last coordinates matched the start and goal.
All 22 coordinates were inside the grid and on traversable cells.
Every one of the 21 consecutive transitions had Manhattan distance
one and appeared in the existing neighbor function. No coordinate
was repeated. The returned path followed the recorded first-discovery
parent links. The input maze remained unchanged.

### Why this is a shortest path

A legal path is not necessarily a shortest path. Validity establishes
that the moves are permitted; shortest-path reasoning must also
exclude a solution with fewer moves.

The existing BFS uses a FIFO queue and marks states when discovered.
With complete legal neighbor generation and equal movement costs,
the queue processes states in nondecreasing distance from the start.
A state's first discovery therefore records a shortest route to it.

I observed the existing execution without replacing its search logic.
The traced and untraced calls returned identical results. The recorded
removal depths never decreased, and the goal was removed at depth 21.
A route requiring fewer than 21 moves would have placed the goal
at a shallower depth before this removal. No such route exists
under the defined movement model.

The three remaining frontier states do not invalidate the result.
BFS need not exhaust all reachable states before returning a shortest
path to the goal. This does not prove that the shortest path is unique.

## 7. Rules, search and representation limitations

Written routing rules make decisions through explicit vocabulary
and conditions. They are inspectable and predictable, but they do
not automatically understand alternative wording or missing context.
A correct implementation can still classify poorly when its
representation excludes important distinctions.

Search instead explores transitions within a defined state space.
In this maze, equal-cost BFS supplies a shortest-path guarantee
because the states, legal moves and goal are precisely defined.
DFS may find a legal path without guaranteeing the fewest moves.

Both approaches depend on their representations. Incorrect wall
handling, omitted legal moves or an incorrect goal would make a
search result unreliable for the intended maze. A shortest route
in an incorrect model need not solve the intended problem.
Unequal movement costs would also invalidate the inference that
the fewest moves necessarily provide the lowest total cost.

## 8. Verification and conclusions

Regression command: `python3 -B -m unittest discover -b`

All 66 existing tests passed before documentation generation.
All 40 observed misses were reconciled against their original IDs,
text, labels and execution traces. Cause and fixability totals
each reconcile to 40, and 20 correct plus 40 incorrect equals 60.

The frozen router tied the majority baseline on this held-out split.
The observed failures were dominated by fallback behavior, especially
for technical tickets. The results support a coverage limitation,
not a conclusion that rule-based systems always perform poorly.

This investigation evaluated one frozen router on 60 held-out tickets.
It does not establish performance on future populations, prove the
assigned interpretations are uniquely correct or establish that a
learned classifier would perform better. No learned system was
implemented or compared during this challenge.

## U03-L06 — Nearest-neighbor classification

Date: December 27, 2026

### Implementation

Implemented NearestNeighborClassifier in classifier.py
using the existing bag-of-words and cosine functions.
The vocabulary is constructed from training examples only.

Neighbors are ranked by descending cosine similarity,
with ascending ticket ID used for equal similarities.
The classifier uses unweighted top-k category voting.
Tied leading categories are resolved using the nearest
ranked neighbor belonging to a leading category.

The predict interface returns only the predicted category.
The trace interface exposes neighbors, similarities,
votes, vote share, tie resolution and zero-similarity
diagnostics. Explicit ticket ID exclusion prevents
self-matches when querying training examples.

### Mathematical validation

Synthetic query: payment failed

| Neighbor | Category | Cosine similarity |
|---|---|---:|
| A | Billing | 1.000000 |
| B | Technical | 0.948683 |
| C | Technical | 0.816497 |
| D | Billing | 0.500000 |
| E | Technical | 0.500000 |

| k | Prediction | Vote share | Tie break |
|---:|---|---:|---|
| 1 | Billing | 100% | No |
| 2 | Billing | 50% | Yes |
| 5 | Technical | 60% | No |

All five calculated similarities, ranking, voting,
vote shares and explicit self-match exclusion passed.

### Training-only demonstrations

Training records: 240
Training vocabulary: 688

DEMO-001:
I was charged twice for my monthly water bill.

DEMO-002:
I cannot log into my account to update my mailing address.

DEMO-003:
The online service request form displays an error when I submit it.

| Demo | k | Prediction | Votes | Vote share |
|---|---:|---|---|---:|
| 001 | 1 | billing | billing: 1 | 100% |
| 001 | 5 | billing | billing: 5 | 100% |
| 002 | 1 | account | account: 1 | 100% |
| 002 | 5 | account | account: 5 | 100% |
| 003 | 1 | technical | technical: 1 | 100% |
| 003 | 5 | technical | technical: 3, account: 1, billing: 1 | 60% |

Nearest neighbors for DEMO-001:

| Rank | Ticket | Category | Similarity |
|---:|---|---|---:|
| 1 | T147 | billing | 0.472456 |
| 2 | T272 | billing | 0.472456 |
| 3 | T042 | billing | 0.462910 |
| 4 | T076 | billing | 0.412393 |
| 5 | T264 | billing | 0.402911 |

Nearest neighbors for DEMO-002:

| Rank | Ticket | Category | Similarity |
|---:|---|---|---:|
| 1 | T125 | account | 0.667424 |
| 2 | T059 | account | 0.613941 |
| 3 | T252 | account | 0.572078 |
| 4 | T199 | account | 0.571548 |
| 5 | T186 | account | 0.558156 |

No demonstration required a category vote tie-break.
Vote share is neighbor agreement, not correctness
probability or measured classifier accuracy.

### Automated validation

- New classifier tests: 18/18 passed.
- Existing regression tests: 133/133 passed.
- Total automated tests: 151/151 passed.
- Test execution time: 0.089 seconds.
- No training loader calls during automated tests.
- Demonstration loader calls: train only.
- Training CSV opens during successful demonstrations: 1.
- Blocked access attempts during successful demonstrations: 0.
- Held-out evaluation: not performed.
- Frozen router: unchanged.
- Existing tracked implementation files: unchanged.

### Engineering defect disposition

DEF-001: Missing router-baseline tag.
The historical baseline commit was verified, and the
missing annotated tag was created and published under
explicit owner authorization. Existing tags were preserved.

SPEC-001: Unspecified classifier interface requirements.
Maestro clarified that the published lesson requirements
govern acceptance and the student may select the interface.

DEF-002: Missing trace and predict methods.
The saved source contained an incomplete revision.
The missing methods were appended and the mathematical
runtime validation passed.

DEF-003: Validation guard filename mismatch.
The original guard rejected tickets.csv because its
filename did not contain train. The corrected guard
used the exact training path from the existing loader
mapping. The classifier and tests were unchanged.

### Retained local evidence

- consolidated-inspection.gcjylU3M
- DEF-002.QQU8b6YB
- DEF-002-correction.MkWikzXz
- demonstration-validation.gtecDWyI
- DEF-003-correction.nxavrHj2

Evidence is retained outside the project repository.
The original failed execution records are preserved.

## U03-L07 — Estimating probabilities from counts

Date: December 27, 2026

Implemented probability.py with equivalent plain-Python
and NumPy backends.

Required interfaces:
- prior(category, tickets, *, backend="python")
- p_word_given_category(word, category, tickets, *, backend="python")
- p_category_given_word(category, word, tickets, *, backend="python")

The existing tokenizer supplies normalized whole-word
matching. Each ticket contributes at most one occurrence
of a specified word.

The numerator counts the event within its stated
population. The denominator counts that population.

### Verified execution results

```text
HAND-CALCULATION RECONCILIATION

P(word=account)
  Numerator: 4
  Denominator: 8
  Fraction: 4/8
  Plain Python: 0.500000000
  NumPy: 0.500000000
  Percentage: 50.0000%
  Agreement: PASS

P(category=billing)
  Numerator: 3
  Denominator: 8
  Fraction: 3/8
  Plain Python: 0.375000000
  NumPy: 0.375000000
  Percentage: 37.5000%
  Agreement: PASS

P(account word | billing category)
  Numerator: 2
  Denominator: 3
  Fraction: 2/3
  Plain Python: 0.666666667
  NumPy: 0.666666667
  Percentage: 66.6667%
  Agreement: PASS

P(billing category | account word)
  Numerator: 2
  Denominator: 4
  Fraction: 2/4
  Plain Python: 0.500000000
  NumPy: 0.500000000
  Percentage: 50.0000%
  Agreement: PASS

ACTUAL TRAINING PROBABILITIES

P(word=account)
  Numerator: 26
  Denominator: 240
  Fraction: 26/240
  Plain Python: 0.108333333
  NumPy: 0.108333333
  Percentage: 10.8333%
  Agreement: PASS

P(category=billing)
  Numerator: 68
  Denominator: 240
  Fraction: 68/240
  Plain Python: 0.283333333
  NumPy: 0.283333333
  Percentage: 28.3333%
  Agreement: PASS

P(account word | billing category)
  Numerator: 3
  Denominator: 68
  Fraction: 3/68
  Plain Python: 0.044117647
  NumPy: 0.044117647
  Percentage: 4.4118%
  Agreement: PASS

P(billing category | account word)
  Numerator: 3
  Denominator: 26
  Fraction: 3/26
  Plain Python: 0.115384615
  NumPy: 0.115384615
  Percentage: 11.5385%
  Agreement: PASS

Training records: 240
New probability tests: 12/12
Existing regression tests: 151/151
Total tests: 163/163
Plain Python and NumPy: PASS
Training-only boundary: PASS
Held-out evaluation: not performed
```

Zero numerators return zero when the denominator is
positive. Empty conditioning populations raise ValueError.
Invalid backends, invalid categories and word queries
that do not normalize to exactly one token are rejected.

No smoothing, classifier scoring or held-out evaluation
was performed.

The existing nearest-neighbor classifier, vectors,
ticket loader and frozen router remain unchanged.

## Unit 03 Lesson 08 — One-word Bayes verification

### Guided calculation: billing / account

Training population: 240 tickets.
Billing population: 68 tickets.
Word population: 26 tickets containing account.
Joint population: 3 billing tickets containing account.

Prior P(billing) = 68/240 = 28.333333%.
Likelihood P(account | billing) = 3/68 = 4.411765%.
Evidence P(account) = 26/240 = 10.833333%.

Bayes substitution:

(68/240) * (3/68) / (26/240)
= 3/26
= 11.538462%.

Direct conditional recount: 3/26 = 11.538462%.

Joint matching ticket IDs: T120, T147, T272.
The remaining 23 word-matching tickets are account tickets.

Observing account decreases the billing probability
from 28.333333% to 11.538462%, a decrease of
approximately 16.794872 percentage points.

### Independent calculation: technical / error

Training population: 240 tickets.
Technical population: 80 tickets.
Word population: 5 tickets containing error.
Joint population: 4 technical tickets containing error.

Prior P(technical) = 80/240 = 33.333333%.
Likelihood P(error | technical) = 4/80 = 5%.
Evidence P(error) = 5/240 = 2.083333%.

Bayes substitution:

(80/240) * (4/80) / (5/240)
= 4/5
= 80%.

Direct conditional recount:

| Ticket | Category | Technical match |
| --- | --- | --- |
| T032 | technical | Yes |
| T063 | technical | Yes |
| T119 | technical | Yes |
| T230 | billing | No |
| T268 | technical | Yes |

Four of the five word-matching tickets are technical.
The direct conditional probability is 4/5 = 80%.

Observing error increases the technical probability
from 33.333333% to 80%, an increase of approximately
46.666667 percentage points.

### Conceptual understanding

Likelihood measures word occurrence within a category.
Posterior measures category probability given a word.

The joint count is the same, but the conditioning
populations differ.

A word can be common within a category without making
that category likely overall. The category prior and
the overall frequency of the word also matter.

The evidence denominator adjusts the joint probability
to the population containing the observed word.

Both hand calculations reconcile exactly as fractions.
Decimal rounding is used only for presentation.

### Exact normal execution output

```text
One-word Bayes verification
Category: billing
Evidence word: account
Training tickets: 240

Training counts
Category tickets: 68
Word tickets: 26
Joint tickets: 3

Direct row-by-row recount
T001 | account | How do I see which devices are signed in to my account?
T049 | account | The verification email for my new account never came.
T073 | account | I can't sign in with Google anymore. It says my account doesn't exist.
T079 | account | I think my account was hacked. There are notes I didn't write.
T080 | account | How do I change the owner of our team account?
T120 | billing | How do I remove my saved PayPal account and use a card instead?
T125 | account | Can I transfer my account to my work email?
T147 | billing | I was charged after my account was supposed to be on the free plan.
T165 | account | I want to change the language of my account emails.
T172 | account | Can I have more than one account on the same device?
T173 | account | The sign-up page says my email is already in use but I never created an account.
T186 | account | My employer set up my account. Now that I've left, how do I keep my personal notes?
T192 | account | How do I add a recovery phone number to my account?
T199 | account | Someone changed my password and now I can't get into my account.
T221 | account | My account was suspended and I don't know why.
T238 | account | Please reactivate my account. I deleted it last week by mistake.
T242 | account | My account is locked after too many sign-in attempts. How long until I can try again?
T249 | account | How do I change the email address on my account?
T252 | account | Can I remove my phone number from my account?
T254 | account | bring my account back pls
T263 | account | My old email address no longer exists, so I can't verify my account.
T271 | account | My account has said pending verification for three days now.
T272 | billing | My company card was charged for my personal account. Can you move the charge?
T275 | account | Please delete my account and all of my data.
T291 | account | I'd like to unsubscribe from all marketing emails but keep my account.
T300 | account | How do I download a copy of all my data before I close my account?

Probability components
Prior P(billing): 68/240 = 0.283333333333
Likelihood P(account | billing): 3/68 = 0.044117647059
Evidence P(account): 26/240 = 0.108333333333

Bayes substitution
(68/240) * (3/68) / (26/240)
Bayes posterior P(billing | account): 0.115384615385
Direct conditional helper: 0.115384615385
Direct row recount: 3/26 = 0.115384615385

Prior: 28.333333%
Posterior: 11.538462%
Change: -16.794872 percentage points

PASS: Prior versus direct count
PASS: Likelihood versus direct count
PASS: Bayes versus conditional helper
PASS: Bayes versus direct row recount
PASS: One-word Bayes verification
```

### Regression verification

```text
Ran 163 tests in 0.075s

OK

Test: L07-A01
Description: Official start state
Maze source: Official repository maze
Input state: (1, 1)
Expected result: [(2, 1), (1, 2)]
Actual result: [(2, 1), (1, 2)]
Verification status: PASS

Test: L07-A02
Description: Upper corridor and start destination
Maze source: Official repository maze
Input state: (1, 2)
Expected result: [(1, 1), (1, 3)]
Actual result: [(1, 1), (1, 3)]
Verification status: PASS

Test: L07-A03
Description: Interior turn with blocked neighbors
Maze source: Official repository maze
Input state: (3, 3)
Expected result: [(4, 3), (3, 4)]
Actual result: [(4, 3), (3, 4)]
Verification status: PASS

Test: L07-A04
Description: Three-way junction and directional ordering
Maze source: Official repository maze
Input state: (5, 8)
Expected result: [(4, 8), (6, 8), (5, 7)]
Actual result: [(4, 8), (6, 8), (5, 7)]
Verification status: PASS

Test: L07-A05
Description: Vertical corridor with horizontal walls
Maze source: Official repository maze
Input state: (4, 1)
Expected result: [(3, 1), (5, 1)]
Actual result: [(3, 1), (5, 1)]
Verification status: PASS

Test: L07-A06
Description: Official goal state
Maze source: Official repository maze
Input state: (11, 10)
Expected result: [(10, 10), (11, 9)]
Actual result: [(10, 10), (11, 9)]
Verification status: PASS

Test: L07-B01
Description: Negative row and column protection
Maze source: Supplemental 3x3 fixture
Input state: (0, 0)
Expected result: [(1, 0), (0, 1)]
Actual result: [(1, 0), (0, 1)]
Verification status: PASS

Test: L07-B02
Description: Upper boundary protection
Maze source: Supplemental 3x3 fixture
Input state: (0, 1)
Expected result: [(1, 1), (0, 0), (0, 2)]
Actual result: [(1, 1), (0, 0), (0, 2)]
Verification status: PASS

Test: L07-B03
Description: Left boundary protection
Maze source: Supplemental 3x3 fixture
Input state: (1, 0)
Expected result: [(0, 0), (2, 0), (1, 1)]
Actual result: [(0, 0), (2, 0), (1, 1)]
Verification status: PASS

Test: L07-B04
Description: Complete Up, Down, Left, Right ordering
Maze source: Supplemental 3x3 fixture
Input state: (1, 1)
Expected result: [(0, 1), (2, 1), (1, 0), (1, 2)]
Actual result: [(0, 1), (2, 1), (1, 0), (1, 2)]
Verification status: PASS

Test: L07-B05
Description: Positive row and column overflow protection
Maze source: Supplemental 3x3 fixture
Input state: (2, 2)
Expected result: [(1, 2), (2, 1)]
Actual result: [(1, 2), (2, 1)]
Verification status: PASS

Test: L07-C01
Description: Input maze preservation
Maze source: Official repository maze
Input state: (1, 1)
Expected result: [(2, 1), (1, 2)]
Actual result: [(2, 1), (1, 2)]
Input maze unchanged: True
Verification status: PASS

Test: L07-C02
Description: List and coordinate tuple structure
Maze source: Supplemental 3x3 fixture
Input state: (1, 1)
Expected result: [(0, 1), (2, 1), (1, 0), (1, 2)]
Actual result: [(0, 1), (2, 1), (1, 0), (1, 2)]
Return type: list
Coordinate type: two-element integer tuple
Verification status: PASS

Test: L07-C03
Description: Repeated-call consistency
Maze source: Official repository maze
Input state: (5, 8)
Expected result: [(4, 8), (6, 8), (5, 7)]
Actual result: [(4, 8), (6, 8), (5, 7)]
Second result: [(4, 8), (6, 8), (5, 7)]
Third result: [(4, 8), (6, 8), (5, 7)]
Repeated results identical: True
Verification status: PASS

Test: L07-C04
Description: Movement into the official goal
Maze source: Official repository maze
Input state: (10, 10)
Expected result: [(9, 10), (11, 10)]
Actual result: [(9, 10), (11, 10)]
Goal destination present: (11, 10)
Verification status: PASS
```

All 163 existing automated tests passed. The normal Bayes execution opened only the designated training CSV once. Regression tests opened no CSV files. No held-out data was accessed. All seven protected source fingerprints matched.

## Unit 03 — Lesson 09: Bayes classifier

Training-only mathematical and implementation verification:

```text
Training tickets: 240
Vocabulary: 688
Word-presence counts: {'password': {'account': 7, 'billing': 0, 'other': 0, 'technical': 0}, 'reset': {'account': 4, 'billing': 0, 'other': 0, 'technical': 0}, 'the': {'account': 16, 'billing': 26, 'other': 5, 'technical': 30}}

=== M01: TWO LIKELIHOODS ===
7/60 * 4/60 = 7/900 0.0077777777777777776
Direct joint occurrence: 1/20
Independence is a modeling assumption.

=== M02: STRONGER AND WEAKER EVIDENCE ===
Account prior: 1/4 0.25
Password posterior: 1 1.0
The posterior: 16/77 0.2077922077922078
Strong change: 0.75
Weak change: -0.04220779220779221

=== M03: UNSMOOTHED ZERO ===
Billing unsmoothed score: 0

=== M04: ADD-ONE SMOOTHING ===
Billing password likelihood: 1/70 0.014285714285714285

=== M05: EXACT RAW CATEGORY SCORES ===
account exact = 5/1922 decimal = 0.002601456815817
billing exact = 17/294000 decimal = 0.000057823129252
other exact = 1/8670 decimal = 0.000115340253749
technical exact = 1/20172 decimal = 0.000049573666468

=== M06: EXACT NORMALIZATION ===
Raw sum: 129213986311/45752520002000 0.002824193865285
account exact = 119023205000/129213986311 decimal = 0.921132521316445
billing exact = 7936661633/387641958933 decimal = 0.020474206803737
other exact = 15831321800/387641958933 decimal = 0.040840062421458
technical exact = 6804360500/387641958933 decimal = 0.017553209458360

=== M07: ACTUAL CLASSIFIER OUTPUT ===
Input: password reset
account raw = 0.002601456815817 confidence = 0.921132521316445
billing raw = 0.000057823129252 confidence = 0.020474206803737
other raw = 0.000115340253749 confidence = 0.040840062421458
technical raw = 0.000049573666468 confidence = 0.017553209458360
Prediction: account
Confidence sum: 1.0

=== M08: SHARED DENOMINATOR ===
PASS: Raw and normalized rankings agree

=== ADDITIONAL ACCEPTANCE CONTROLS ===
PASS: 'PASSWORD, RESET!'
PASS: 'reset password'
PASS: 'password password reset'
PASS: 'password reset zzunknownwordzz'
PASS: Prior-only confidence: ''
PASS: Prior-only confidence: 'zzunknownwordzz'
PASS: All four categories
PASS: Exact mathematical reference agreement
PASS: Known category-absent words remain positive
PASS: Training-only independent plain-Python execution
Confidence is not guaranteed correctness probability.
```

Targeted classifier tests: 23 passed.

Full regression:

```text
Ran 186 tests in 0.041s

OK
```

Dataset access audit: one training dataset open during mathematical verification; no held-out access during audited runs. Baseline, dependency, targeted and full regression checks opened neither ticket dataset.

## Unit 03 — Lesson 10: Tuning by minimizing error

# U03-L10 Mathematical Worksheet

## 1. Hand-calculated synthetic example

| Ticket | Actual | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Account | Account | Account |
| 2 | Billing | Billing | Billing |
| 3 | Technical | Account | Technical |
| 4 | Other | Other | Other |
| 5 | Account | Billing | Billing |

Candidate A: 2/5 = 0.40 = 40%.
Candidate B: 1/5 = 0.20 = 20%.
Candidate B minimizes error on these same examples.

## 2. Actual tuning evidence

Training: 240 tickets; fit: 180; tuning: 60; seed: 101.

| Candidate | Data split | Wrong count out of 60 | Error rate |
|---|---|---:|---:|
| k=1 | Tuning | 28/60 | 46.67% |
| k=3 | Tuning | 23/60 | 38.33% |
| k=5 | Tuning | 20/60 | 33.33% |
| k=9 | Tuning | 22/60 | 36.67% |
| Bayes | Tuning | 18/60 | 30.00% |

### Individual calculations

- k=1: 28/60 = 0.466666666667 = 46.666667%.
- k=3: 23/60 = 0.383333333333 = 38.333333%.
- k=5: 20/60 = 0.333333333333 = 33.333333%.
- k=9: 22/60 = 0.366666666667 = 36.666667%.
- Bayes: 18/60 = 0.300000000000 = 30.000000%.

## 3. Selected candidate

Selected: Bayes.
Minimum tuning error: 18/60 = 30.000000%.

Fixed tie priority, established before measurement:
k=1, k=3, k=5, k=9, Bayes.

## 4. Fit-data error

k=1: 0/180 = 0.000000%.

Self-matching was permitted. A fit ticket can find itself among its nearest neighbors, producing deceptively low fit error. Zero fit error is possible but not guaranteed, because identical representations and ranking ties can occur.

Fit error did not select the candidate.

## 5. Error-versus-k illustration

```text
Tuning error versus k
Error (%)
  46.67 |    o
  45.00 |
  43.33 |
  41.67 |
  40.00 |
  38.33 |             o
  36.67 |                               o
  35.00 |
  33.33 |                      *
  31.67 |
  30.00 |
  28.33 |
  26.67 |
  25.00 |
  23.33 |
  21.67 |
  20.00 |
  18.33 |
  16.67 |
  15.00 |
  13.33 |
  11.67 |
  10.00 |
   8.33 |
   6.67 |
   5.00 |
   3.33 |
   1.67 |
   0.00 |
        +------------------------------------
            k=1      k=3      k=5      k=9
           46.67    38.33    33.33    36.67
Horizontal axis: nearest-neighbor k
* = lowest measured nearest-neighbor error
o = other measured nearest-neighbor error
Bayes (not a k value): 18/60 = 30.00%
Overall selected candidate: Bayes
```

## 6. Final test measurement

Selected candidate: Bayes.
Refit population: all 240 training tickets.
Final wrong count: 17/60.
Final error: 17/60 = 0.283333333333 = 28.333333%.

The final result was measured only after candidate selection. It was not used to rank candidates, choose k, or change settings.

## 7. Data-boundary explanation

The fit subset builds the candidates. The tuning subset selects the setting using the same 60 examples for every candidate. All 240 training tickets are then used by the selected classifier. The separate 60-ticket test population is reserved for the single final measurement.

Using fit data to select the setting can favor memorization. Using final test data to tune would make the test result part of model selection rather than a separate measurement.

### Automated validation

Baseline tests: 186/186 PASS
New tuning tests: 28/28 PASS
Complete regression: 214/214 PASS

### Dataset access verification

Baseline, targeted and full regression runs: zero training and zero held-out dataset opens.

Actual tuning: one training dataset open; zero held-out opens.

Final evaluation: one training dataset open and one held-out dataset open, after verified selection.

The selected candidate alone was evaluated on the final test population. The result is retained outside the repository with a persistent attempt marker.
