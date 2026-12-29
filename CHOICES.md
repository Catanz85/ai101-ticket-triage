# Approach choices

## Hybrid ticket routing

Fit-only rule qualification: at least five matches and zero observed errors. Small samples do not guarantee future precision. Unqualified matches and default go to Bayes.
- billing_keyword: 23/23 = 100.00%; approved
- technical_keyword: 10/10 = 100.00%; approved
- account_keyword: 22/23 = 95.65%; rejected
- account_verification_code: 1/1 = 100.00%; rejected
- promotion_billing: 3/3 = 100.00%; rejected

## Tuning

180 fit and 60 tuning records, seed 101. The same fit population is retained for final evaluation.

### Cutoff 0.4
overall: total 60; rule routes 9; classifier routes 50; reviews 1; rule errors 0; classifier errors 15; objective 16.
review rate: 1/60 = 1.67%
automatic error rate: 15/59 = 25.42%
population automatic error rate: 15/60 = 25.00%
classifier error rate: 15/50 = 30.00%
rule error rate: 0/9 = 0.00%
web: total 37; rule routes 6; classifier routes 31; reviews 0; rule errors 0; classifier errors 8; objective 8.
review rate: 0/37 = 0.00%
automatic error rate: 8/37 = 21.62%
population automatic error rate: 8/37 = 21.62%
classifier error rate: 8/31 = 25.81%
rule error rate: 0/6 = 0.00%
mobile: total 23; rule routes 3; classifier routes 19; reviews 1; rule errors 0; classifier errors 7; objective 8.
review rate: 1/23 = 4.35%
automatic error rate: 7/22 = 31.82%
population automatic error rate: 7/23 = 30.43%
classifier error rate: 7/19 = 36.84%
rule error rate: 0/3 = 0.00%

### Cutoff 0.6
overall: total 60; rule routes 9; classifier routes 31; reviews 20; rule errors 0; classifier errors 7; objective 27.
review rate: 20/60 = 33.33%
automatic error rate: 7/40 = 17.50%
population automatic error rate: 7/60 = 11.67%
classifier error rate: 7/31 = 22.58%
rule error rate: 0/9 = 0.00%
web: total 37; rule routes 6; classifier routes 26; reviews 5; rule errors 0; classifier errors 5; objective 10.
review rate: 5/37 = 13.51%
automatic error rate: 5/32 = 15.62%
population automatic error rate: 5/37 = 13.51%
classifier error rate: 5/26 = 19.23%
rule error rate: 0/6 = 0.00%
mobile: total 23; rule routes 3; classifier routes 5; reviews 15; rule errors 0; classifier errors 2; objective 17.
review rate: 15/23 = 65.22%
automatic error rate: 2/8 = 25.00%
population automatic error rate: 2/23 = 8.70%
classifier error rate: 2/5 = 40.00%
rule error rate: 0/3 = 0.00%

### Cutoff 0.8
overall: total 60; rule routes 9; classifier routes 17; reviews 34; rule errors 0; classifier errors 2; objective 36.
review rate: 34/60 = 56.67%
automatic error rate: 2/26 = 7.69%
population automatic error rate: 2/60 = 3.33%
classifier error rate: 2/17 = 11.76%
rule error rate: 0/9 = 0.00%
web: total 37; rule routes 6; classifier routes 15; reviews 16; rule errors 0; classifier errors 2; objective 18.
review rate: 16/37 = 43.24%
automatic error rate: 2/21 = 9.52%
population automatic error rate: 2/37 = 5.41%
classifier error rate: 2/15 = 13.33%
rule error rate: 0/6 = 0.00%
mobile: total 23; rule routes 3; classifier routes 2; reviews 18; rule errors 0; classifier errors 0; objective 18.
review rate: 18/23 = 78.26%
automatic error rate: 0/5 = 0.00%
population automatic error rate: 0/23 = 0.00%
classifier error rate: 0/2 = 0.00%
rule error rate: 0/3 = 0.00%

### Cutoff 1.0
overall: total 60; rule routes 9; classifier routes 0; reviews 51; rule errors 0; classifier errors 0; objective 51.
review rate: 51/60 = 85.00%
automatic error rate: 0/9 = 0.00%
population automatic error rate: 0/60 = 0.00%
classifier error rate: 0/0 = undefined
rule error rate: 0/9 = 0.00%
web: total 37; rule routes 6; classifier routes 0; reviews 31; rule errors 0; classifier errors 0; objective 31.
review rate: 31/37 = 83.78%
automatic error rate: 0/6 = 0.00%
population automatic error rate: 0/37 = 0.00%
classifier error rate: 0/0 = undefined
rule error rate: 0/6 = 0.00%
mobile: total 23; rule routes 3; classifier routes 0; reviews 20; rule errors 0; classifier errors 0; objective 20.
review rate: 20/23 = 86.96%
automatic error rate: 0/3 = 0.00%
population automatic error rate: 0/23 = 0.00%
classifier error rate: 0/0 = undefined
rule error rate: 0/3 = 0.00%

Selected 0.4; minimum objective 16; tied minima [0.4]. Lowest cutoff wins ties.

## Single final held-out evaluation

overall: total 60; rule routes 8; classifier routes 49; reviews 3; rule errors 0; classifier errors 19; objective 22.
review rate: 3/60 = 5.00%
automatic error rate: 19/57 = 33.33%
population automatic error rate: 19/60 = 31.67%
classifier error rate: 19/49 = 38.78%
rule error rate: 0/8 = 0.00%
web: total 39; rule routes 8; classifier routes 30; reviews 1; rule errors 0; classifier errors 9; objective 10.
review rate: 1/39 = 2.56%
automatic error rate: 9/38 = 23.68%
population automatic error rate: 9/39 = 23.08%
classifier error rate: 9/30 = 30.00%
rule error rate: 0/8 = 0.00%
mobile: total 21; rule routes 0; classifier routes 19; reviews 2; rule errors 0; classifier errors 10; objective 12.
review rate: 2/21 = 9.52%
automatic error rate: 10/19 = 52.63%
population automatic error rate: 10/21 = 47.62%
classifier error rate: 10/19 = 52.63%
rule error rate: 0/0 = undefined

Reviews are deferred outcomes, not corrected predictions. Confidence is a routing signal, not a calibrated probability or fairness guarantee.

## New problem: workplace incident routing

Choose hybrid: mandatory injury flagging must not depend on model confidence. Require a structured injury field and human safety escalation for reported or uncertain injuries; text cues supplement rather than guarantee detection. Rules are inspectable; learning can handle varied wording. Observed historical rule errors: web 22/39 = 56.41%, mobile 18/21 = 85.71%; Bayes web 11/39 = 28.21%, mobile 6/21 = 28.57%. Gaps 29.30 and 0.37 percentage points respectively. Mobile messages were shorter and more abbreviated. Hypothesis: new incident language may differ; independently validate before deployment. No claim about removing mobile training records.

## Warehouse robot

State: robot row and column on a fixed 4-by-5 grid, with fixed walls at (1,1), (1,2), (2,3), zero-based coordinates. Legal moves: one cell up, down, left or right within bounds and not into a wall. Start (0,0); goal (3,4). Trace: (0,0), (0,1), (0,2), (0,3), (0,4), (1,4), (2,4), (3,4). BFS explores by move count and finds a shortest route with equal moves; DFS can find a route but need not find the shortest. Seven moves are necessary because four column and three row changes are required.

The held-out population was previously used for frozen-router measurement; this is a single new hybrid evaluation, not a fresh independent dataset. Prior aggregate evidence informed the architecture, not rule qualification or cutoff selection.
