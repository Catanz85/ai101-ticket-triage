"""Hybrid routing with fit-only rule qualification and tuning-only cutoff selection."""
from router import route_with_trace
from bayes_classifier import bayes_classify
from tuning import checked_split, fingerprint, write_json_once
from pathlib import Path

CUTOFFS = (0.4, 0.6, 0.8, 1.0)
RULES = ('billing_keyword', 'technical_keyword', 'account_keyword',
         'account_verification_code', 'promotion_billing')


def qualify(fit):
    counts = {rule: [0, 0] for rule in RULES}
    for ticket in fit:
        category, trace = route_with_trace(ticket['text'])
        if trace[-1] in counts:
            row = counts[trace[-1]]
            row[0] += int(category == ticket['category'])
            row[1] += 1
    approved = [r for r in RULES if counts[r][1] >= 5 and counts[r][0] == counts[r][1]]
    return approved, counts


def signal(text, fit, approved, classifier=bayes_classify):
    category, trace = route_with_trace(text)
    if trace[-1] in approved and trace[-1] in RULES:
        return {'route': category, 'source': 'rule', 'rule': trace[-1]}
    result = classifier(text, fit)
    prediction = result['prediction']
    score = result['confidence'][prediction]
    if not 0 <= score <= 1:
        raise ValueError('Invalid confidence signal')
    return {'route': prediction, 'source': 'classifier', 'score': score}


def decide(result, cutoff):
    if cutoff not in CUTOFFS:
        raise ValueError('Invalid cutoff')
    if result['source'] == 'classifier' and result['score'] < cutoff:
        return {**result, 'prediction': result['route'], 'route': 'review', 'source': 'review'}
    return dict(result)


def route(text, fit, approved, cutoff):
    return decide(signal(text, fit, approved), cutoff)


def measure(examples, signals, cutoff):
    if len(examples) != len(signals):
        raise ValueError('Population mismatch')
    rows = [{**decide(s, cutoff), 'id': t['id'], 'channel': t['channel'],
             'expected': t['category']} for t, s in zip(examples, signals)]
    def counts(items):
        n = len(items)
        r = sum(x['source'] == 'rule' for x in items)
        c = sum(x['source'] == 'classifier' for x in items)
        h = sum(x['source'] == 'review' for x in items)
        re = sum(x['source'] == 'rule' and x['route'] != x['expected'] for x in items)
        ce = sum(x['source'] == 'classifier' and x['route'] != x['expected'] for x in items)
        assert r+c+h == n and re <= r and ce <= c
        return dict(total=n, rule_routes=r, classifier_routes=c, reviews=h,
                    rule_errors=re, classifier_errors=ce, automatic_errors=re+ce,
                    objective=ce+h)
    overall = counts(rows)
    groups = {g: counts([x for x in rows if x['channel'] == g]) for g in ('web', 'mobile')}
    assert all(sum(g[k] for g in groups.values()) == v for k,v in overall.items())
    return {'cutoff': cutoff, **overall, 'groups': groups, 'rows': rows}


def select(results):
    if sorted(r['cutoff'] for r in results) != list(CUTOFFS):
        raise ValueError('Incomplete cutoff inventory')
    assert all(r['objective'] == r['classifier_errors'] + r['reviews'] for r in results)
    best = min(r['objective'] for r in results)
    ties = sorted(r['cutoff'] for r in results if r['objective'] == best)
    return ties[0], ties


def tune(training):
    fit, tuning = checked_split(training)
    approved, counts = qualify(fit)
    if not approved:
        raise ValueError('No rules qualify; stop before held-out access')
    signals = [signal(t['text'], fit, approved) for t in tuning]
    results = [measure(tuning, signals, c) for c in CUTOFFS]
    cutoff, ties = select(results)
    return {'approved': approved, 'precision': counts, 'results': results,
            'cutoff': cutoff, 'ties': ties, 'training_sha256': fingerprint(training),
            'fit_sha256': fingerprint(fit), 'tuning_sha256': fingerprint(tuning)}


def final(training, selection, load_final, attempt):
    fit, tuning = checked_split(training)
    assert selection['training_sha256'] == fingerprint(training)
    assert selection['fit_sha256'] == fingerprint(fit)
    assert selection['tuning_sha256'] == fingerprint(tuning)
    assert (selection['cutoff'], selection['ties']) == select(selection['results'])
    attempt = Path(attempt)
    attempt.mkdir(exist_ok=False)
    write_json_once(attempt/'selection.json', selection)
    write_json_once(attempt/'held-out-open.marker', {'selection': fingerprint(selection)})
    tickets = load_final()
    assert len(tickets) == 60 and len({t['id'] for t in tickets}) == 60
    assert not {t['id'] for t in tickets} & {t['id'] for t in training}
    signals = [signal(t['text'], fit, selection['approved']) for t in tickets]
    result = measure(tickets, signals, selection['cutoff'])
    write_json_once(attempt/'final-result.json', result)
    return result
