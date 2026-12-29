# Ticket routing: impact assessment

## System and AI classification
Two frozen routers assign web and mobile support tickets to billing, technical, account or other teams, affecting customers' waiting times and staff workloads. Both are narrow AI: rules match words and derive facts; Bayes learns word-presence patterns and ranks categories. Neither resolves customer problems nor generalizes beyond its defined routing task.

## Group errors and causes
- Rule: web 22/39 = 56.41%; mobile 18/21 = 85.71% (gap 29.30 percentage points).
- Bayes: web 11/39 = 28.21%; mobile 6/21 = 28.57% (gap 0.37 percentage points).

Mobile messages average 4.86 unique words versus 11.21 for web. Abbreviated wording and rules favoring web-style expressions may explain rule errors; compare category-specific keyword coverage across channels. Less mobile context may limit Bayes evidence despite its smaller observed gap; compare errors within matched lengths and categories on independent data. These are hypotheses, not proof of causation or intentional discrimination; the 60 fictional held-out tickets limit generalization.

## Risks, mitigations and success measures
**Unequal service:** Misrouting may delay mobile customers. Prefer Bayes in a controlled trial; require lower mobile error, a smaller absolute channel gap and no higher web error than rules on the same independent evaluation population.

**Privacy:** Audit screening found account references in 25/240 training tickets, not confirmed disclosures. Linking text to account records could reveal identities. Redact email patterns and runs of seven or more digits before external processing; require zero residual patterns, all records retained and all seeded synthetic identifiers removed. Other identifiers and inference remain possible.

**Transparency/accountability:** T025 fell through to `other_default`; Bayes selected technical with a 0.5031 normalized score, not a calibrated correctness probability or causal explanation. Provide decision evidence, correction requests and reachable human review. Require every sampled challenge to receive a recorded investigation, correction when warranted and outcome notice within two business days. The deploying organization owns remedies, as illustrated by Moffatt v. Air Canada.

**Work:** Klarna reported automation equivalent to 700 agents' workload, not proof of layoffs. Routine sorting may be replaced; exception handling and oversight may require new skills. Offer paid training and reassignment; within 60 days require at least 90% of enrolled workers to resolve nine of ten cases correctly, including required escalations, and improve cohort proficiency over baseline; count missing assessments as failures.

## Recommendation
Limit Bayes to a monitored trial with accessible appeals, privacy safeguards and staff support. Its lower errors and smaller gap favor it over rules, but substantial errors in both groups preclude unrestricted autonomy. Monitor group counts, review outcomes and worker measures; suspend use if safeguards fail. Rule traces are more directly inspectable; neither system establishes fairness. Require independent validation before expansion.

Evidence: AUDIT.md (channel results, risks and T025); retained Lesson 11 evaluation; Moffatt (2024 BCCRT 149) and Klarna's February 2024 claims as recorded in the audit.
