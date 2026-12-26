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

# Lesson 10 - Finding Where Rules Break

## 1. Purpose and scope

This investigation covers all 40 incorrect predictions from the frozen
held-out evaluation. It is separate from the earlier build-data analysis.
I preserved the previous analysis and did not modify or tune the router.

Frozen repository commit: `30a1070f06d4e93ad450c0387225fe2a9b8ce391`

Router provenance: `8ee9511ec8edd6d95c499bce8cd60d6354d4f7d9`

The baseline was recorded before this diagnostic analysis.
The 60 held-out tickets were used for evaluation and diagnosis,
not for developing rules, selecting versions or adjusting conditions.

## 2. Evidence and interpretation

Ticket IDs, channels, original text, expected categories, predictions
and execution traces are observed evidence. The primary causes and
fixability judgments are interpretations, not experimentally verified fixes.

All 40 errors returned other_default without an intersection against
the billing, technical or account keyword sets. No other successful
rule appeared in their execution traces.

I assigned one dominant cause to each error. Where multiple factors
were plausible, I selected the explanation that best accounted for
the failure and did not count secondary factors as additional errors.

## 3. Lesson 10 primary cause definitions

- **C01 - Missing keyword:** A distinctive category term is absent from the frozen vocabulary.
- **C02 - Word-form mismatch:** A variation of an existing keyword fails exact whole-word matching.
- **C03 - Unexpected wording:** A recognizable issue is described through unsupported phrasing.
- **C04 - Abbreviation or shorthand:** Abbreviated or symbolic wording obscures the intended concept.
- **C05 - Ambiguous wording:** Multiple reasonable interpretations compete for the same wording.
- **C06 - Insufficient context:** The message omits information needed to establish its intended subject.
- **C07 - Contextual keyword ambiguity:** A recognized signal depends on context that the existing conditions do not capture.

These definitions apply to this held-out investigation. They extend
the historical build-data terminology without changing that analysis.

## 4. Fixability criteria

- **F01 - Plausibly fixable by another reasonable rule:** The wording contains a sufficiently
  distinctive signal that a reasonable additional rule might recognize.
- **F02 - Unlikely to be solved by reasonable rules:** Missing context, ambiguity or substantial
  overlap makes reliable classification by written rules doubtful.

A potential fix is not an implemented rule or a guarantee of improved
performance on fresh data. No proposed change was tested on these tickets.

## 5. Individual held-out errors

### Held-out error 1 - T002

**Observed evidence**

- **ID:** T002
- **Channel:** web
- **Text:** Can I pay for the Team plan by bank transfer instead of a credit card?
- **Expected:** billing
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C01 - Missing keyword
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** Bank transfer and credit card identify a payment-method question. The frozen billing vocabulary does not capture these expressions. The word pay alone does not satisfy the promotion chain.

**Fixability reasoning:** The combination of payment methods provides a relatively distinctive commercial signal.

### Held-out error 2 - T003

**Observed evidence**

- **ID:** T003
- **Channel:** web
- **Text:** The app uses 100% of my CPU when it's open in the background.
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The customer reports 100% CPU utilization while the application is running in the background. This describes a performance problem without a recognized technical keyword.

**Fixability reasoning:** The resource measurement and application context provide a recognizable malfunction description.

### Held-out error 3 - T010

**Observed evidence**

- **ID:** T010
- **Channel:** mobile
- **Text:** attachments wont download
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The message describes attachments that will not download rather than naming a recognized technical error.

**Fixability reasoning:** The affected operation and its failure are both identified.

### Held-out error 4 - T021

**Observed evidence**

- **ID:** T021
- **Channel:** web
- **Text:** Drag and drop to move notes between notebooks doesn't work anymore.
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** Drag-and-drop movement between notebooks previously worked and now fails. The router does not recognize this behavioral description.

**Fixability reasoning:** The combination of a named feature and an explicit failure provides useful technical evidence.

### Held-out error 5 - T025

**Observed evidence**

- **ID:** T025
- **Channel:** mobile
- **Text:** keeps closing on iphone
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** Repeated closing on an iPhone describes crash-like behavior without using a recognized form of crash.

**Fixability reasoning:** Repeated unexpected closure associated with a device is a plausible technical indicator, although closure alone would be less reliable.

### Held-out error 6 - T034

**Observed evidence**

- **ID:** T034
- **Channel:** web
- **Text:** I need to reset two-factor authentication for a user on our team.
- **Expected:** account
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C01 - Missing keyword
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The customer requests a two-factor authentication reset. The account vocabulary misses authentication, and the verification condition also requires code.

**Fixability reasoning:** Authentication reset is a distinctive access-management concept even without an explicit verification code.

### Held-out error 7 - T040

**Observed evidence**

- **ID:** T040
- **Channel:** mobile
- **Text:** switched plans and got hit twice
- **Expected:** billing
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C05 - Ambiguous wording
- **Fixability:** F02 - Unlikely to be solved by reasonable rules

**My analysis:** Getting hit twice after switching plans suggests duplicate billing but does not explicitly identify money or a transaction.

**Fixability reasoning:** An interpretation based on the expression alone risks treating other consequences of a plan change as billing problems.

### Held-out error 8 - T046

**Observed evidence**

- **ID:** T046
- **Channel:** web
- **Text:** I keep getting logged out every few minutes while I'm editing.
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C05 - Ambiguous wording
- **Fixability:** F02 - Unlikely to be solved by reasonable rules

**My analysis:** Repeated involuntary logout could reflect an application malfunction, authentication problem or session policy.

**Fixability reasoning:** The wording does not reliably distinguish technical failure from account-management behavior.

### Held-out error 9 - T057

**Observed evidence**

- **ID:** T057
- **Channel:** web
- **Text:** How do I sign out of all devices at once?
- **Expected:** account
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** Signing out of every device expresses session management without the account vocabulary recognized by the router.

**Fixability reasoning:** The explicit sign-out request and device scope provide a relatively specific account-management signal.

### Held-out error 10 - T065

**Observed evidence**

- **ID:** T065
- **Channel:** mobile
- **Text:** new card, where do i put it
- **Expected:** billing
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C05 - Ambiguous wording
- **Fixability:** F02 - Unlikely to be solved by reasonable rules

**My analysis:** A new card may be a payment card, but neither its type nor the intended operation is established.

**Fixability reasoning:** Assuming that every reference to a card concerns payment would create category overlap.

### Held-out error 11 - T092

**Observed evidence**

- **ID:** T092
- **Channel:** web
- **Text:** PDF attachments show a gray box instead of a preview.
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The customer observes a gray box instead of a PDF preview. The router does not understand this rendering symptom.

**Fixability reasoning:** The affected file type and missing preview provide a recognizable technical failure description.

### Held-out error 12 - T099

**Observed evidence**

- **ID:** T099
- **Channel:** web
- **Text:** My saved searches were deleted after the update.
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** Saved searches disappeared after an update. The wording describes a possible regression without recognized technical vocabulary.

**Fixability reasoning:** Loss of previously saved application content following an update provides a plausible malfunction signal, without proving the update caused it.

### Held-out error 13 - T104

**Observed evidence**

- **ID:** T104
- **Channel:** mobile
- **Text:** cant find anything, search broken
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The customer describes search as broken rather than using an existing technical keyword.

**Fixability reasoning:** A named feature combined with explicit failure wording provides a recognizable technical signal.

### Held-out error 14 - T124

**Observed evidence**

- **ID:** T124
- **Channel:** mobile
- **Text:** want my work email instead
- **Expected:** account
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C06 - Insufficient context
- **Fixability:** F02 - Unlikely to be solved by reasonable rules

**My analysis:** The customer prefers a work email but does not identify what should be changed.

**Fixability reasoning:** The intended operation could concern credentials, notifications or another setting. The missing purpose prevents reliable separation.

### Held-out error 15 - T126

**Observed evidence**

- **ID:** T126
- **Channel:** web
- **Text:** My recovery email is wrong and I can't change it without the code.
- **Expected:** account
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C07 - Contextual keyword ambiguity
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The word code is present, but neither text nor factor satisfies the required companion condition. Recovery email provides a different authentication context.

**Fixability reasoning:** The recovery-email and verification context together support an account interpretation more strongly than code alone.

### Held-out error 16 - T140

**Observed evidence**

- **ID:** T140
- **Channel:** mobile
- **Text:** wont open at all
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C06 - Insufficient context
- **Fixability:** F02 - Unlikely to be solved by reasonable rules

**My analysis:** The message reports that something will not open without identifying the affected object.

**Fixability reasoning:** The missing subject prevents reliable distinction among an application, attachment, account or other resource.

### Held-out error 17 - T145

**Observed evidence**

- **ID:** T145
- **Channel:** web
- **Text:** The app shows the wrong note count for each notebook.
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** An incorrect note count is a specific output discrepancy that the existing technical vocabulary does not capture.

**Fixability reasoning:** A named application quantity combined with an explicit incorrect-result description provides a plausible technical signal.

### Held-out error 18 - T152

**Observed evidence**

- **ID:** T152
- **Channel:** mobile
- **Text:** my friend sees old text
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C06 - Insufficient context
- **Fixability:** F02 - Unlikely to be solved by reasonable rules

**My analysis:** A friend seeing old text could suggest a synchronization problem, but the message does not establish which content or version should be visible.

**Fixability reasoning:** The wording leaves stale content, previous versions and other explanations unresolved.

### Held-out error 19 - T153

**Observed evidence**

- **ID:** T153
- **Channel:** web
- **Text:** Can I make my profile private?
- **Expected:** account
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C01 - Missing keyword
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The customer asks about profile privacy. Profile settings are not represented in the existing account vocabulary.

**Fixability reasoning:** Profile privacy is a relatively distinctive account-management concept.

### Held-out error 20 - T156

**Observed evidence**

- **ID:** T156
- **Channel:** web
- **Text:** Uploading a photo from my camera roll rotates it sideways.
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** A photo rotates unexpectedly during upload. The router does not recognize the described image-processing behavior.

**Fixability reasoning:** The upload operation and unexpected orientation change together provide a plausible technical signal.

### Held-out error 21 - T161

**Observed evidence**

- **ID:** T161
- **Channel:** mobile
- **Text:** super slow since update
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The customer describes a slowdown after an update rather than using an existing technical keyword.

**Fixability reasoning:** Performance degradation in the context of an update is recognizable, although the wording does not establish causation.

### Held-out error 22 - T162

**Observed evidence**

- **ID:** T162
- **Channel:** mobile
- **Text:** can i change my name on here
- **Expected:** account
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C06 - Insufficient context
- **Fixability:** F02 - Unlikely to be solved by reasonable rules

**My analysis:** The customer requests a name change without specifying the profile or object whose name should change.

**Fixability reasoning:** A personal display name and another named application object cannot be reliably distinguished from this message alone.

### Held-out error 23 - T163

**Observed evidence**

- **ID:** T163
- **Channel:** web
- **Text:** Highlight colors disappear when I view the note on another device.
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** Highlight colors disappear when content is viewed on another device. The description suggests a cross-device consistency issue.

**Fixability reasoning:** The specific disappearing feature and device change provide recognizable technical evidence.

### Held-out error 24 - T170

**Observed evidence**

- **ID:** T170
- **Channel:** mobile
- **Text:** sign out everywhere how
- **Expected:** account
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** Sign out everywhere expresses session-management intent through informal wording absent from the frozen account rules.

**Fixability reasoning:** The sign-out action and broad device scope provide a recognizable account-management request.

### Held-out error 25 - T185

**Observed evidence**

- **ID:** T185
- **Channel:** mobile
- **Text:** google button doesnt work
- **Expected:** account
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C05 - Ambiguous wording
- **Fixability:** F02 - Unlikely to be solved by reasonable rules

**My analysis:** A Google button that does not work could involve authentication, an integration or a general application malfunction.

**Fixability reasoning:** The button purpose is not established. Assuming authentication would risk misclassifying unrelated technical failures.

### Held-out error 26 - T201

**Observed evidence**

- **ID:** T201
- **Channel:** web
- **Text:** Audio recordings in my notes won't play back.
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** Audio recordings fail to play back. This describes a malfunction without a recognized technical keyword.

**Fixability reasoning:** The named media operation and explicit failure provide a relatively distinctive technical signal.

### Held-out error 27 - T208

**Observed evidence**

- **ID:** T208
- **Channel:** web
- **Text:** The web clipper saves only the page title, not the article.
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The web clipper saves only the page title instead of the article. The existing rules do not recognize incomplete feature output.

**Fixability reasoning:** The expected and observed outputs are both described, providing a plausible feature-malfunction signal.

### Held-out error 28 - T210

**Observed evidence**

- **ID:** T210
- **Channel:** mobile
- **Text:** remove my phone #
- **Expected:** account
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C04 - Abbreviation or shorthand
- **Fixability:** F02 - Unlikely to be solved by reasonable rules

**My analysis:** The customer uses the number symbol as shorthand in a phone removal request. Normalization removes that symbol, and the intended location is not specified.

**Fixability reasoning:** Removing a phone number from an account, contact or document may require different handling. Expanding the shorthand alone would not resolve the missing context.

### Held-out error 29 - T216

**Observed evidence**

- **ID:** T216
- **Channel:** web
- **Text:** I'm being billed for the Team plan but I'm the only member. Can we move to Pro?
- **Expected:** billing
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C01 - Missing keyword
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The customer describes being billed for a Team plan despite having only one member. The billing vocabulary does not include billed.

**Fixability reasoning:** The explicit commercial wording and subscription context provide a recognizable billing signal.

### Held-out error 30 - T219

**Observed evidence**

- **ID:** T219
- **Channel:** web
- **Text:** Why did the price of my Pro plan go up from $8 to $10 without any notice?
- **Expected:** billing
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C01 - Missing keyword
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The ticket describes a subscription price increase from $8 to $10. The frozen billing vocabulary does not recognize price.

**Fixability reasoning:** The stated price change and subscription tier provide relatively distinctive financial evidence.

### Held-out error 31 - T224

**Observed evidence**

- **ID:** T224
- **Channel:** mobile
- **Text:** can i get $ back for months i didnt use
- **Expected:** billing
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C04 - Abbreviation or shorthand
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The customer expresses a refund request through the shorthand $ back. Normalization removes the currency symbol.

**Fixability reasoning:** The original monetary expression and unused service period support a refund interpretation despite the missing keyword.

### Held-out error 32 - T240

**Observed evidence**

- **ID:** T240
- **Channel:** mobile
- **Text:** whats this $1 thing on my statement
- **Expected:** billing
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C04 - Abbreviation or shorthand
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The wording uses a $1 reference and statement rather than explicitly naming a charge. The currency symbol is removed during normalization.

**Fixability reasoning:** The monetary amount and statement context together provide a plausible transaction-related signal.

### Held-out error 33 - T253

**Observed evidence**

- **ID:** T253
- **Channel:** web
- **Text:** Tags I add in the desktop app do not show up on the web.
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** Tags added on desktop do not appear on the web. The customer describes a cross-platform discrepancy without using sync or syncing.

**Fixability reasoning:** The explicit disagreement between application environments provides a recognizable technical signal.

### Held-out error 34 - T256

**Observed evidence**

- **ID:** T256
- **Channel:** mobile
- **Text:** paid for pro, still shows free
- **Expected:** billing
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C01 - Missing keyword
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The customer states that Pro was paid for but the application still displays free. Paid is absent from the billing vocabulary.

**Fixability reasoning:** The purchase and subscription-tier context support billing, although an entitlement malfunction is also possible.

### Held-out error 35 - T257

**Observed evidence**

- **ID:** T257
- **Channel:** web
- **Text:** How do I change my username?
- **Expected:** account
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C01 - Missing keyword
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The customer asks to change a username. The existing account vocabulary does not include username.

**Fixability reasoning:** Username modification provides a distinctive identity-management signal.

### Held-out error 36 - T258

**Observed evidence**

- **ID:** T258
- **Channel:** web
- **Text:** My card was billed $96 for an annual plan but I only signed up for the monthly Pro plan.
- **Expected:** billing
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C01 - Missing keyword
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The ticket explicitly describes card billing and an annual subscription instead of the requested monthly plan. Billed is outside the frozen billing vocabulary.

**Fixability reasoning:** The transaction and conflicting subscription periods provide strong commercial context.

### Held-out error 37 - T266

**Observed evidence**

- **ID:** T266
- **Channel:** web
- **Text:** I have two accounts with different emails. Can you merge them into one?
- **Expected:** account
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C02 - Word-form mismatch
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The plural accounts does not match the singular account keyword under exact whole-word matching.

**Fixability reasoning:** The close word-form relationship and explicit merge request provide recognizable account-management evidence.

### Held-out error 38 - T277

**Observed evidence**

- **ID:** T277
- **Channel:** mobile
- **Text:** cancel pro asap
- **Expected:** billing
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C01 - Missing keyword
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** The customer requests cancellation of Pro. The existing billing vocabulary does not capture cancellation.

**Fixability reasoning:** Cancellation combined with a named subscription tier plausibly indicates a commercial request, although cancellation alone would be less specific.

### Held-out error 39 - T285

**Observed evidence**

- **ID:** T285
- **Channel:** mobile
- **Text:** 2 of every note now
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F02 - Unlikely to be solved by reasonable rules

**My analysis:** The phrase 2 of every note now suggests duplication through an unsupported description rather than a named technical failure.

**Fixability reasoning:** The message does not distinguish unintended duplication from existing copies or another display condition. A general numerical rule would create substantial overlap.

### Held-out error 40 - T288

**Observed evidence**

- **ID:** T288
- **Channel:** web
- **Text:** Pinned notes don't stay pinned after I close the app.
- **Expected:** technical
- **Predicted:** other
- **Execution trace:** `other_default`
- **Primary keyword intersections:** None

**Diagnostic interpretation**

- **Primary cause:** C03 - Unexpected wording
- **Fixability:** F01 - Plausibly fixable by another reasonable rule

**My analysis:** Pinned notes lose their pinned state after the application closes. This describes a possible persistence defect without recognized technical vocabulary.

**Fixability reasoning:** The named feature and explicit failure to retain its state provide a recognizable technical pattern.

## 6. Reconciliation

| Primary cause | Count |
|---|---:|
| C01 - Missing keyword | 9 |
| C02 - Word-form mismatch | 1 |
| C03 - Unexpected wording | 18 |
| C04 - Abbreviation or shorthand | 3 |
| C05 - Ambiguous wording | 4 |
| C06 - Insufficient context | 4 |
| C07 - Contextual keyword ambiguity | 1 |
| **Total** | **40** |

Thirty errors were assessed as plausibly fixable by reasonable rules.
Ten were assessed as unlikely to be solved reliably by reasonable rules.
The 40 records correspond one-to-one with the frozen evaluation misses.
