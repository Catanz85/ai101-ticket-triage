# Challenge: can the classifier beat your rules?

AI101 Unit 03 Lesson 11 — U03-L11-IMP-001 Revision 1.0

## Method and data boundary

Compare the frozen rule-based router at router-baseline with the frozen Bayes classifier selected in Lesson 10. The accepted baseline is 34eccdf85c9690624b82c3ad54143566e98f5205; the router baseline commit is 8ee9511ec8edd6d95c499bce8cd60d6354d4f7d9. Bayes was selected on the 60 tuning tickets in Lesson 10 (18/60 wrong); the comparison used all 240 training tickets for Bayes and the same 60 held-out tickets for both systems. Each predictor received the same text once per ticket. Labels were used only for measurement. No tuning, model changes, or reruns were made during Lesson 11; the held-out comparison was authorized separately from the prior Lesson 10 measurement.

## Measured results

| System | Correct | Incorrect | Accuracy |
| --- | --- | --- | --- |
| Frozen rule router | 20/60 | 40/60 | 33.33% |
| Frozen Bayes classifier | 43/60 | 17/60 | 71.67% |

Accuracy = correct / 60; rule = 20/60 = 1/3 ≈ 33.33%; Bayes = 43/60 ≈ 71.67%.
Error = incorrect / 60: rule 40/60 ≈ 66.67%; Bayes 17/60 ≈ 28.33%.
Absolute accuracy gain = (43 - 20)/60 × 100 = 38.33 percentage points (rounded from exact counts).
Relative error reduction = (40 - 17)/40 × 100 = 57.50%; 23 additional correct predictions.

## Four outcome groups

| Outcome | Count | Percent |
| --- | --- | --- |
| both correct | 17 | 28.33% |
| both wrong | 14 | 23.33% |
| only rule router wrong | 26 | 43.33% |
| only classifier wrong | 3 | 5.00% |

17 + 14 + 26 + 3 = 60. Rule correct = 17 + 3 = 20; Bayes correct = 17 + 26 = 43. Rule wrong = 14 + 26 = 40; Bayes wrong = 14 + 3 = 17.

## All 60 paired records

| Ticket ID | Expected | Rule prediction | Bayes prediction | Outcome |
| --- | --- | --- | --- | --- |
| T002 | billing | other | billing | only rule router wrong |
| T003 | technical | other | technical | only rule router wrong |
| T010 | technical | other | other | both wrong |
| T021 | technical | other | technical | only rule router wrong |
| T025 | technical | other | technical | only rule router wrong |
| T029 | other | other | other | both correct |
| T031 | other | other | billing | only classifier wrong |
| T034 | account | other | billing | both wrong |
| T040 | billing | other | billing | only rule router wrong |
| T046 | technical | other | technical | only rule router wrong |
| T047 | other | other | other | both correct |
| T051 | technical | technical | technical | both correct |
| T054 | account | account | account | both correct |
| T055 | billing | billing | billing | both correct |
| T057 | account | other | account | only rule router wrong |
| T065 | billing | other | other | both wrong |
| T092 | technical | other | technical | only rule router wrong |
| T099 | technical | other | billing | both wrong |
| T104 | technical | other | technical | only rule router wrong |
| T112 | account | account | account | both correct |
| T116 | billing | billing | billing | both correct |
| T122 | other | other | other | both correct |
| T124 | account | other | account | only rule router wrong |
| T126 | account | other | account | only rule router wrong |
| T140 | technical | other | technical | only rule router wrong |
| T145 | technical | other | other | both wrong |
| T152 | technical | other | account | both wrong |
| T153 | account | other | account | only rule router wrong |
| T156 | technical | other | billing | both wrong |
| T161 | technical | other | technical | only rule router wrong |
| T162 | account | other | account | only rule router wrong |
| T163 | technical | other | other | both wrong |
| T166 | billing | billing | other | only classifier wrong |
| T168 | billing | billing | billing | both correct |
| T170 | account | other | account | only rule router wrong |
| T185 | account | other | technical | both wrong |
| T190 | billing | billing | billing | both correct |
| T201 | technical | other | account | both wrong |
| T208 | technical | other | technical | only rule router wrong |
| T210 | account | other | account | only rule router wrong |
| T212 | other | other | other | both correct |
| T214 | other | other | other | both correct |
| T216 | billing | other | billing | only rule router wrong |
| T219 | billing | other | billing | only rule router wrong |
| T224 | billing | other | billing | only rule router wrong |
| T225 | other | other | other | both correct |
| T232 | account | account | other | only classifier wrong |
| T236 | billing | billing | billing | both correct |
| T240 | billing | other | other | both wrong |
| T243 | other | other | other | both correct |
| T244 | account | account | account | both correct |
| T253 | technical | other | other | both wrong |
| T256 | billing | other | billing | only rule router wrong |
| T257 | account | other | account | only rule router wrong |
| T258 | billing | other | billing | only rule router wrong |
| T266 | account | other | other | both wrong |
| T277 | billing | other | billing | only rule router wrong |
| T284 | billing | billing | billing | both correct |
| T285 | technical | other | technical | only rule router wrong |
| T288 | technical | other | account | both wrong |

## Individual and grouped errors

**Rule errors (40):** T002, T003, T010, T021, T025, T034, T040, T046, T057, T065, T092, T099, T104, T124, T126, T140, T145, T152, T153, T156, T161, T162, T163, T170, T185, T201, T208, T210, T216, T219, T224, T240, T253, T256, T257, T258, T266, T277, T285, T288

**Bayes errors (17):** T010, T031, T034, T065, T099, T145, T152, T156, T163, T166, T185, T201, T232, T240, T253, T266, T288

**Both correct (17):** T029, T047, T051, T054, T055, T112, T116, T122, T168, T190, T212, T214, T225, T236, T243, T244, T284

**Both wrong (14):** T010, T034, T065, T099, T145, T152, T156, T163, T185, T201, T240, T253, T266, T288

**Only rule router wrong (26):** T002, T003, T021, T025, T040, T046, T057, T092, T104, T124, T126, T140, T153, T161, T162, T170, T208, T210, T216, T219, T224, T256, T257, T258, T277, T285

**Only classifier wrong (3):** T031, T166, T232

The following inventory lists each distinct ticket missed by either system, with the retained wording and both predictions.

| Ticket ID | Expected | Rule | Bayes | Observed wording |
| --- | --- | --- | --- | --- |
| T002 | billing | other | billing | Can I pay for the Team plan by bank transfer instead of a credit card? |
| T003 | technical | other | technical | The app uses 100% of my CPU when it's open in the background. |
| T010 | technical | other | other | attachments wont download |
| T021 | technical | other | technical | Drag and drop to move notes between notebooks doesn't work anymore. |
| T025 | technical | other | technical | keeps closing on iphone |
| T031 | other | other | billing | idea: voice memos auto transcribed |
| T034 | account | other | billing | I need to reset two-factor authentication for a user on our team. |
| T040 | billing | other | billing | switched plans and got hit twice |
| T046 | technical | other | technical | I keep getting logged out every few minutes while I'm editing. |
| T057 | account | other | account | How do I sign out of all devices at once? |
| T065 | billing | other | other | new card, where do i put it |
| T092 | technical | other | technical | PDF attachments show a gray box instead of a preview. |
| T099 | technical | other | billing | My saved searches were deleted after the update. |
| T104 | technical | other | technical | cant find anything, search broken |
| T124 | account | other | account | want my work email instead |
| T126 | account | other | account | My recovery email is wrong and I can't change it without the code. |
| T140 | technical | other | technical | wont open at all |
| T145 | technical | other | other | The app shows the wrong note count for each notebook. |
| T152 | technical | other | account | my friend sees old text |
| T153 | account | other | account | Can I make my profile private? |
| T156 | technical | other | billing | Uploading a photo from my camera roll rotates it sideways. |
| T161 | technical | other | technical | super slow since update |
| T162 | account | other | account | can i change my name on here |
| T163 | technical | other | other | Highlight colors disappear when I view the note on another device. |
| T166 | billing | billing | other | Do you charge extra for more attachment storage? |
| T170 | account | other | account | sign out everywhere how |
| T185 | account | other | technical | google button doesnt work |
| T201 | technical | other | account | Audio recordings in my notes won't play back. |
| T208 | technical | other | technical | The web clipper saves only the page title, not the article. |
| T210 | account | other | account | remove my phone # |
| T216 | billing | other | billing | I'm being billed for the Team plan but I'm the only member. Can we move to Pro? |
| T219 | billing | other | billing | Why did the price of my Pro plan go up from $8 to $10 without any notice? |
| T224 | billing | other | billing | can i get $ back for months i didnt use |
| T232 | account | account | other | How do I set a new password if I originally signed up with Google? |
| T240 | billing | other | other | whats this $1 thing on my statement |
| T253 | technical | other | other | Tags I add in the desktop app do not show up on the web. |
| T256 | billing | other | billing | paid for pro, still shows free |
| T257 | account | other | account | How do I change my username? |
| T258 | billing | other | billing | My card was billed $96 for an annual plan but I only signed up for the monthly Pro plan. |
| T266 | account | other | other | I have two accounts with different emails. Can you merge them into one? |
| T277 | billing | other | billing | cancel pro asap |
| T285 | technical | other | technical | 2 of every note now |
| T288 | technical | other | account | Pinned notes don't stay pinned after I close the app. |

## Eight error analyses

Observed evidence consists of retained wording, predictions, and static inspection of the frozen rule source. Likely causes are hypotheses, not measured Bayes feature contributions. No prediction was repeated to investigate an error.

### T002

Expected: billing; rule: other; Bayes: billing.

**Wording:** Can I pay for the Team plan by bank transfer instead of a credit card?

**Observed:** The billing set contains payment but not pay; the promotion rule requires discount or promo, neither present. Bayes predicted billing.

**Likely cause:** Exact-word coverage misses alternate payment terminology; learned commercial associations may capture this context.

### T003

Expected: technical; rule: other; Bayes: technical.

**Wording:** The app uses 100% of my CPU when it's open in the background.

**Observed:** CPU utilization is described without any configured technical keyword; Bayes predicted technical.

**Likely cause:** The rules lack resource-utilization vocabulary; Bayes may recognize related wording.

### T010

Expected: technical; rule: other; Bayes: other.

**Wording:** attachments wont download

**Observed:** No configured technical word matches attachments or download; both systems predicted other.

**Likely cause:** The short message may provide too little discriminating learned evidence, while the rule vocabulary lacks download terminology.

### T031

Expected: other; rule: other; Bayes: billing.

**Wording:** idea: voice memos auto transcribed

**Observed:** The feature suggestion contains no configured trigger; the router's other prediction is correct, but Bayes predicted billing.

**Likely cause:** Learned associations may not distinguish this feature proposal from commercial requests.

### T034

Expected: account; rule: other; Bayes: billing.

**Wording:** I need to reset two-factor authentication for a user on our team.

**Observed:** The verification rule requires code together with text or factor, and code is absent. Bayes predicted billing.

**Likely cause:** The rule conditions are restrictive; competing commercial associations may have affected Bayes, but individual contributions were not measured.

### T166

Expected: billing; rule: billing; Bayes: other.

**Wording:** Do you charge extra for more attachment storage?

**Observed:** The configured billing word charge matches, and billing has first-match priority. Bayes predicted other.

**Likely cause:** Feature-related vocabulary may outweigh billing evidence in Bayes.

### T232

Expected: account; rule: account; Bayes: other.

**Wording:** How do I set a new password if I originally signed up with Google?

**Observed:** The configured account word password matches, and no higher-priority keyword appears. Bayes predicted other.

**Likely cause:** Additional wording may supply competing learned evidence that outweighs password.

### T266

Expected: account; rule: other; Bayes: other.

**Wording:** I have two accounts with different emails. Can you merge them into one?

**Observed:** The whole-word account set contains account but not accounts; both systems predicted other.

**Likely cause:** The plural form misses the exact rule, and learned evidence may not discriminate account-merging requests.

## Strengths and limitations

The written rules are transparent and effective when a configured whole-word keyword matches, as T166 and T232 demonstrate. They struggle with vocabulary variants, paraphrases, resource-use descriptions, and missing trigger words. Bayes handles more varied wording, as T002 and T003 illustrate, but depends on representative labeled training examples and learned word associations; short or ambiguous wording and competing category cues can produce mistakes. The individual statistical contributions were not measured, so these are plausible explanations, not causal proof.

## Recommendation

Recommend the frozen Bayes classifier for this measured ticket-classification task. It has 43/60 correct versus 20/60 (38.33 percentage points more accuracy), and 17/60 wrong versus 40/60 (57.50% relative error reduction). Bayes correctly handled 26 tickets missed by the rules, while the rules correctly handled only 3 tickets missed by Bayes. The 14 shared errors and 3 Bayes-only errors show that Bayes is not infallible. This recommendation is limited to this measured dataset; it is not a guarantee for future tickets.

## Mathematical worksheet (synthetic, not measured)

For eight invented paired examples: both correct 3, both wrong 1, only rule wrong 3, only classifier wrong 1. The groups sum to 8; rule correct = 3 + 1 = 4 (50%), classifier correct = 3 + 3 = 6 (75%), and the difference is 25 percentage points.

## Validation and reproducible evidence

Phase A baseline: 214/214; synthetic comparison tests: 24/24; full regression: 238/238. All three automated runs opened neither ticket dataset. The one actual paired run recorded TRAIN_OPENS=1 TEST_OPENS=1 BLOCKED=0. Phase B verifies the saved artifact and logs without invoking either predictor or dataset loader. The persistent attempt and held-out-open marker remain intact.

- Canonical training fingerprint: `9ccacee4dd0b4ee5cafc164439743a4b49ab8ef5176862e32673353e88193420`
- Accepted selection fingerprint: `31a42a77491619f1c778d694156168604f45b3b5beadb7374d3b8efc995f2a4c`
- Canonical comparison payload fingerprint: `9490ba5ea5fd39ce7f7e0726f645588948619341e850023a8a15b93f0237eb94`
- Local evidence directory: `outputs/lesson-11/` (excluded locally, not committed).
- Phase A manifest: `outputs/lesson-11/SHA256SUMS`; retained comparison: `attempt/comparison.json` within that directory.
- Test logs: `baseline-regression.txt`, `targeted-tests.txt`, `regression-output.txt`; corresponding audit logs and `actual-audit.txt`.
- Phase B uses the retained records and independently recomputes counts; no new measurements or tuning.

## Delivery scope

The three Lesson 11 deliverables are compare.py, test_compare.py, and COMPARISON.md. The original 29 tracked files and existing tags are preserved. Commit and push require separate CTS Stamp 2 authorization.
