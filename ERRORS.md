# Build Dataset Error Analysis

## 1. Purpose and Scope

I analyzed incorrect classifications produced by my frozen
rule-based ticket router using the build dataset.

My objective was to identify patterns in the classifier's
mistakes and distinguish between limitations in its vocabulary,
the customer's wording and the amount of information available.

I performed this analysis without changing the classifier or
using held-out tickets to guide my decisions.

## 2. Verified Build Performance

| Measurement | Result |
|---|---:|
| Total build tickets | 240 |
| Correct classifications | 109 |
| Incorrect classifications | 131 |
| Overall accuracy | 109/240 = 45.42% |
| Explicit rule predictions | 78 |
| Correct explicit predictions | 77 |
| Incorrect explicit predictions | 1 |
| Fallback predictions | 162 |
| Correct fallback predictions | 32 |
| Incorrect fallback predictions | 130 |

I independently reconciled the classification counts against
the build dataset and the frozen router.

The correct and incorrect classifications account for all
240 build tickets.

## 3. Error Selection Methodology

I selected the first twelve incorrect classifications in
build dataset order. All twelve were fallback predictions.

I also included T120 because it was the only incorrect
classification produced by an explicit category rule.

This produced thirteen unique error records.

The sample was deliberately selected for diagnostic purposes.
It is not a random sample, and I do not assume that the
distribution of primary causes in this sample represents
all 131 incorrect classifications.

I retained the original ticket identifiers, channels, text,
expected categories and predicted categories.

## 4. Primary Cause Definitions

I assigned one primary cause to each inspected error.

- **Missing keyword:** A relevant term or concept is absent
  from the existing rule vocabulary.
- **Unexpected wording:** The customer expresses a recognizable
  concept through an alternative phrase.
- **Abbreviation:** A shortened expression replaces a term
  that the classifier would otherwise recognize.
- **Ambiguous wording:** Multiple customer intentions are
  reasonably consistent with the supplied wording.
- **Insufficient context:** The message does not provide
  enough information to establish the intended subject.
- **Contextual keyword ambiguity:** A recognized keyword
  refers to a different concept than the rule assumes.

Some tickets contain more than one contributing factor.
I selected the primary cause that best explains the observed
classification and did not count contributing factors as
additional errors.

The ticket data and classifier outputs are observed evidence.
The assigned causes and explanations are my interpretations.

## 5. Individual Build Errors

### Error 1 - T005

- **ID:** T005
- **Channel:** web
- **Text:** The student discount code STUDY20 says it is invalid at checkout.
- **Expected:** billing
- **Predicted:** other
- **Primary cause:** Missing keyword

**My analysis:** The ticket concerns a student discount at checkout. The billing vocabulary does not recognize discount or checkout. The account code condition also excludes discount-related wording. No explicit rule applies.

### Error 2 - T006

- **ID:** T006
- **Channel:** mobile
- **Text:** why did u take $10 not $8
- **Expected:** billing
- **Predicted:** other
- **Primary cause:** Unexpected wording

**My analysis:** The customer describes a difference between two monetary amounts without using a recognized billing term. The classifier does not interpret the comparison between the amounts as a billing concern.

### Error 3 - T007

- **ID:** T007
- **Channel:** mobile
- **Text:** pymt failed but $ left my acct
- **Expected:** billing
- **Predicted:** other
- **Primary cause:** Abbreviation

**My analysis:** The customer uses pymt instead of payment. The router requires exact word matches and does not expand this abbreviation into the recognized billing keyword.

### Error 4 - T009

- **ID:** T009
- **Channel:** mobile
- **Text:** code from ur email didnt work
- **Expected:** billing
- **Predicted:** other
- **Primary cause:** Ambiguous wording

**My analysis:** The customer refers to a code received by email without explaining its purpose. A promotional code and an authentication code are both plausible interpretations. The supplied label is billing, but the text alone does not clearly establish that intent.

### Error 5 - T011

- **ID:** T011
- **Channel:** web
- **Text:** I want to downgrade from Team to Pro. Will I get a prorated credit for the rest of the month?
- **Expected:** billing
- **Predicted:** other
- **Primary cause:** Missing keyword

**My analysis:** The customer describes a subscription downgrade and a prorated credit. Neither downgrade nor credit is included in the existing billing vocabulary.

### Error 6 - T012

- **ID:** T012
- **Channel:** web
- **Text:** When I export a note to PDF, the images are missing from the file.
- **Expected:** technical
- **Predicted:** other
- **Primary cause:** Missing keyword

**My analysis:** The customer describes missing images following a PDF export. The technical vocabulary does not recognize export or missing as technical indicators.

### Error 7 - T017

- **ID:** T017
- **Channel:** mobile
- **Text:** checkboxes keep unchecking
- **Expected:** technical
- **Predicted:** other
- **Primary cause:** Missing keyword

**My analysis:** The customer describes checkboxes repeatedly unchecking. The existing technical vocabulary does not recognize these terms as indicators of malfunctioning software.

### Error 8 - T018

- **ID:** T018
- **Channel:** mobile
- **Text:** still pending
- **Expected:** account
- **Predicted:** other
- **Primary cause:** Insufficient context

**My analysis:** The phrase still pending does not identify what is pending. The supplied label is account, but a payment, refund or another unresolved operation could also be consistent with this wording. Additional information would be necessary to establish the intended context.

### Error 9 - T019

- **ID:** T019
- **Channel:** mobile
- **Text:** got it thru app store, want $ back
- **Expected:** billing
- **Predicted:** other
- **Primary cause:** Unexpected wording

**My analysis:** The customer requests money back using the phrase $ back rather than the recognized keyword refund. The router does not interpret the alternative expression as equivalent to a refund request.

### Error 10 - T022

- **ID:** T022
- **Channel:** mobile
- **Text:** need proof of purchase for work
- **Expected:** billing
- **Predicted:** other
- **Primary cause:** Unexpected wording

**My analysis:** The customer requests proof of purchase rather than using a recognized word such as receipt or invoice. The classifier does not recognize the relationship between these expressions.

### Error 11 - T023

- **ID:** T023
- **Channel:** mobile
- **Text:** my bank blocked u, try again pls
- **Expected:** billing
- **Predicted:** other
- **Primary cause:** Unexpected wording

**My analysis:** The customer describes their bank blocking an attempted transaction and asks for another attempt. The request does not contain a recognized billing keyword, and the router does not infer the financial context.

### Error 12 - T024

- **ID:** T024
- **Channel:** web
- **Text:** Images in my notes show as broken links.
- **Expected:** technical
- **Predicted:** other
- **Primary cause:** Missing keyword

**My analysis:** The customer reports images appearing as broken links. The technical vocabulary does not recognize broken links as an indication of a software problem.

### Error 13 - T120

- **ID:** T120
- **Channel:** web
- **Text:** How do I remove my saved PayPal account and use a card instead?
- **Expected:** billing
- **Predicted:** account
- **Primary cause:** Contextual keyword ambiguity

**My analysis:** The customer is requesting a change in payment method. The billing vocabulary does not recognize PayPal or card, while the account rule recognizes the word account. The word refers to a PayPal account rather than the application account. This is not primarily a precedence failure because the existing billing rule does not match the supplied text.

## 6. Primary Cause Reconciliation

| Primary cause | Count |
|---|---:|
| Missing keyword | 5 |
| Unexpected wording | 4 |
| Abbreviation | 1 |
| Ambiguous wording | 1 |
| Insufficient context | 1 |
| Contextual keyword ambiguity | 1 |
| **Total** | **13** |

All thirteen inspected errors have exactly one primary cause.

The twelve fallback errors and one explicit rule error
account for all thirteen inspected records.

## 7. Routing Behavior Findings

The router correctly classified 77 of its 78 explicit category
predictions, or 98.72%.

However, explicit category rules activated for only 78 of the
240 build tickets, or 32.50%.

The remaining 162 tickets received the fallback classification
of other. Only 32 of those 162 predictions were correct,
or 19.75%.

Of the 131 incorrect classifications, 130 resulted in a
fallback prediction, representing 99.24% of all build errors.

### Incorrect Fallback Predictions by Expected Category

| Expected category | Incorrect fallback predictions |
|---|---:|
| Account | 25 |
| Billing | 38 |
| Technical | 67 |
| Total | 130 |

### Classification Outcomes by Actual Category

| Category | Total | Correct | Incorrect |
|---|---:|---:|---:|
| Account | 60 | 35 | 25 |
| Billing | 68 | 29 | 39 |
| Technical | 80 | 13 | 67 |
| Other | 32 | 32 | 0 |
| Total | 240 | 109 | 131 |

These results indicate that the primary observed performance
limitation is the frequency with which the classifier falls
back to other rather than the frequency with which an explicit
rule selects an incorrect category.

That finding does not establish that every fallback error
can be corrected by expanding the vocabulary.

T120 also demonstrates that recognizing an individual keyword
does not necessarily establish the customer's intended meaning.

## 8. Real-World Customer Service Perspective

During my previous experience working at the JCPenney catalog
desk, I encountered customers who would provide incomplete
information while expecting me to complete a transaction.

For example, a customer might approach the counter and simply
state, "Put $50 on my card."

Although I understood the general purpose of the customer's
request, I could not complete the transaction without obtaining
additional information, including the customer's identity and
the appropriate account information.

Repeating the original request did not provide the missing
information.

I encountered a similar limitation when reviewing incorrectly
classified tickets in the build dataset.

Tickets such as T009 ("code from ur email didnt work") and
T018 ("still pending") demonstrate how customers may assume
that the person or system receiving their request already
understands the surrounding circumstances.

In a real customer service environment, I would ask the
customer for clarification before proceeding rather than
make an unsupported assumption.

The current rule-based classifier does not have that capability.
It must assign a category based entirely on the supplied text
and its existing classification rules.

This distinction helped me recognize that not every
classification error can necessarily be resolved by adding
keywords. Some errors may result from insufficient information
in the original customer request.

Expanding the keyword vocabulary without considering this
limitation could introduce additional incorrect classifications.

For this evaluation, I retained the supplied dataset labels
as the expected answers and did not modify the classifier or
reinterpret the labels to improve the measured accuracy.

## 9. Limitations and Evaluation Integrity

The observed classification results describe the build
dataset and do not establish performance on unseen tickets.

My primary cause assignments are interpretations of the
inspected examples rather than independently verified facts
about the customers' intentions.

In particular, ambiguous or incomplete messages may have
several reasonable interpretations. I did not replace the
supplied expected categories with my preferred interpretations.

I did not add keywords, change rule ordering, modify fallback
behavior or otherwise adjust the classifier in response to
these findings.

The classifier remains frozen so that the held-out evaluation
can measure the same implementation without contamination
from subsequent changes.
