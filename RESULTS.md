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
