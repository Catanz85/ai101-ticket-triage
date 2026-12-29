# AI Ticket Triage & Classification

An educational AI engineering project by Matthew Catania, completed as part of Maestro AI101. It compares explicit rules, statistical learning and hybrid routing with human review using fictional support tickets.

## Results

| System | Held-out result |
|---|---|
| Frozen rule router | 20/60 correct (33.33%) |
| Naive Bayes | 43/60 correct (71.67%) |
| Hybrid | 38/57 automatic decisions correct (66.67%); 3/60 referred for review |

Naive Bayes classified 23 additional tickets correctly, an improvement of 38.33 percentage points calculated from exact fractions. The hybrid used a different fitting population (180 fit, 60 tuning), so its results do not isolate the effect of architecture. Review outcomes remain unresolved. The same 60 held-out tickets were used in earlier comparisons; independent validation is needed before deployment.

## Engineering approach

- Ordered deterministic routing rules and fallback; bag-of-words vectors and smoothed Naive Bayes.
- Hybrid routing: qualified rules, classifier score threshold and human review. Threshold selected on tuning data, not held-out results.
- Breadth-first and depth-first maze search, vector mathematics and probability foundations.
- Responsible AI analysis: channel disparities, privacy screening, transparency, appeals and accountability.
- 268 automated regression tests passed at the academic checkpoint. No new test run is claimed for this documentation update.

## Evaluation and limitations

The course provides 240 labeled training tickets and 60 held-out tickets. Rule error rates were 22/39 web (56.41%) and 18/21 mobile (85.71%); Bayes errors were 11/39 web (28.21%) and 6/21 mobile (28.57%). Hybrid automatic error rates were 9/38 web (23.68%) and 10/19 mobile (52.63%). These small fictional samples do not establish production accuracy or fairness. Classifier scores are not calibrated guarantees of correctness.

## Getting started

Python 3.9 or newer is required by the original course documentation. The final academic validation used Python 3.13.5.

```bash
git clone https://github.com/Catanz85/ai101-ticket-triage.git
cd ai101-ticket-triage
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -v
```

## Project documentation

- [Course summary](SUMMARY.md), [comparison](COMPARISON.md) and [results](RESULTS.md)
- [Responsible AI audit](AUDIT.md), [impact assessment](IMPACT.md) and [architecture choices](CHOICES.md)
- [Error analysis](ERRORS.md) and [lesson notes](LESSON_NOTES.md)

## Attribution

Original starter repository, fictional datasets and educational framework: [Maestro College AI Software Engineering](https://github.com/Maestro-College-AI-Software-Engineering/ai101-ticket-triage). The subsequent coursework implementation and documentation were developed by Matthew Catania with AI-assisted engineering support. No new license or redistribution rights are asserted for the original materials.

Academic checkpoint: `57179bdd4092372250be20478336d1779925f6a4`.

---

## Original educational documentation

The original course README follows, with its heading nested and clone URL updated for this repository.

### ai101-ticket-triage

Practice data for **AI101 Introduction to AI Concepts & Math Foundations**.

The support inbox of a note-taking app gets hundreds of messages a week, and each one has to reach the right team. In this course you build two ways to sort them. In Unit 2 you write the rules yourself. In Unit 3 you build a system that learns from labeled examples. In Unit 4 you check both for fairness.

The tickets were written for this course. They are not real customer messages. The app is fictional: it has web and mobile versions and three plans (Free, Pro and Team).

### What's in the repo

| File | What it is |
|---|---|
| `data/tickets.csv` | 240 labeled tickets. Build, explore and tune with these. |
| `data/test_tickets.csv` | 60 held-out tickets. Use them only to **measure** a finished system. |
| `data/maze.txt` | A small grid maze for the search lessons in Unit 2. |
| `tickets.py` | `load_tickets(split)` reads either file into a list of dictionaries. |
| `maze.py` | `load_maze()` reads the maze and finds the start and goal. |

You need Python 3.9 or newer. The loaders use only the standard library; numpy comes in when Unit 3 asks for it.

### Quick start

```bash
git clone https://github.com/Catanz85/ai101-ticket-triage.git
cd ai101-ticket-triage
python tickets.py
python maze.py
```

`python tickets.py` should report 240 training tickets and 60 test tickets. In your own code:

```python
from tickets import load_tickets

tickets = load_tickets("train")
print(tickets[0]["text"], "->", tickets[0]["category"])
```

### Columns

| Column | Meaning |
|---|---|
| `id` | Ticket number, `T001` to `T300`. The numbers say nothing about the category. |
| `channel` | Where the ticket was written: `web` (the website's help form) or `mobile` (the phone app's help button). |
| `text` | The message exactly as the customer typed it, typos and abbreviations included. |
| `category` | The team that should handle it: `billing`, `technical`, `account` or `other`. |

### How the tickets were labeled

Each ticket is labeled with the team that has to act on it, even when it mentions another topic.

- **billing**: charges, refunds, invoices and receipts, prices and discounts, changing or cancelling a paid plan, and payment methods.
- **account**: signing in, passwords, two-factor codes, locked or suspended accounts, changing an email or username, profiles, deleting or merging accounts, and suspicious sign-ins.
- **technical**: the app misbehaving, such as crashes, sync problems, slowness, error messages, missing or damaged notes, failed exports or uploads, and notifications.
- **other**: feature requests, feedback, how-to questions about existing features, and business questions.

Some tickets are hard to label, just like a real inbox. When you disagree with a label, say so in your write-up rather than changing the file.

### Rules for fair measurement

1. Build and tune only with `data/tickets.csv`.
2. Use `data/test_tickets.csv` to measure. If you change your system after looking at individual test tickets, your test score is no longer honest. Say so when you report it.
3. Write the logic yourself. No machine-learning libraries (scikit-learn, pandas and the like) in this course.

### The maze

In `data/maze.txt`, `#` is a wall, `.` is open floor, `S` is the start and `G` is the goal. You can move up, down, left or right, one cell per step, and never through a wall.
