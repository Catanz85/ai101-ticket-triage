"""Audit the accepted paired predictions, joining only existing channel metadata.

No router prediction, training, or dataset loader is called here.
The controlled lesson runner supplies the metadata records. Direct CLI use
reads the previously joined evidence only.
"""
import hashlib
import json
import sys
from fractions import Fraction
from math import isclose
from pathlib import Path

from stats import mean, median, standard_deviation
from vectors import tokenize

CHANNELS = ("web", "mobile")
ROUTERS = ("rule", "bayes")
CATEGORIES = frozenset(("account", "billing", "other", "technical"))
FIELDS = {"id", "text", "expected", "rule", "bayes", "outcome"}
BASE = "6061549202d817f51f0d70a0e72b881a90e3fb5d"
PAYLOAD_SHA = "9490ba5ea5fd39ce7f7e0726f645588948619341e850023a8a15b93f0237eb94"
SELECTION_SHA = "31a42a77491619f1c778d694156168604f45b3b5beadb7374d3b8efc995f2a4c"
TRAIN_SHA = "9ccacee4dd0b4ee5cafc164439743a4b49ab8ef5176862e32673353e88193420"
OUTPUT = Path(__file__).resolve().parent / "outputs/unit-04/lesson-01"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fingerprint(value):
    data = json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"), allow_nan=False).encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def outcome(row):
    rule = row["rule"] == row["expected"]
    bayes = row["bayes"] == row["expected"]
    return ("both correct" if rule and bayes else
            "both wrong" if not rule and not bayes else
            "only rule router wrong" if not rule else "only classifier wrong")


def index_records(rows, count, metadata=False):
    rows = list(rows)
    require(count > 0 and len(rows) == count, "unexpected record count")
    result = {}
    fields = {"id", "channel", "text", "category"} if metadata else FIELDS
    for row in rows:
        require(isinstance(row, dict) and set(row) == fields, "unexpected record schema")
        ident = row["id"]
        require(isinstance(ident, str) and bool(ident.strip()), "invalid ticket ID")
        require(ident not in result, "duplicate ticket ID")
        require(isinstance(row["text"], str), "invalid text")
        if metadata:
            require(row["channel"] in CHANNELS, "unexpected channel")
            require(row["category"] in CATEGORIES, "invalid category")
        else:
            require(all(row[key] in CATEGORIES for key in ("expected", *ROUTERS)),
                    "invalid category")
            require(row["outcome"] == outcome(row), "invalid outcome")
        result[ident] = row
    return result


def verify_accepted(artifact):
    payload = artifact["payload"]
    require(artifact["sha256"] == fingerprint(payload) == PAYLOAD_SHA,
            "accepted prediction payload fingerprint differs")
    require(payload["candidate"] == "Bayes", "wrong frozen candidate")
    require(payload["training_sha256"] == TRAIN_SHA, "training fingerprint differs")
    require(payload["selection_sha256"] == SELECTION_SHA, "selection fingerprint differs")
    require(payload["training_count"] == 240 and payload["test_count"] == 60,
            "wrong population")
    require(payload["prediction_calls"] == {"rule": 60, "bayes": 60},
            "wrong retained invocation count")
    rows = payload["rows"]
    index_records(rows, 60)
    require([sum(r[k] != r["expected"] for r in rows) for k in ROUTERS] == [40, 17],
            "wrong retained error totals")
    return rows


def join_channels(predictions, metadata, count=60):
    """Join exact IDs, text and label; only append the source channel."""
    left = index_records(predictions, count)
    right = index_records(metadata, count, metadata=True)
    require(set(left) == set(right), "missing or unexpected ID")
    joined = []
    for ident, row in left.items():
        source = right[ident]
        require(row["text"] == source["text"], "text differs: " + ident)
        require(row["expected"] == source["category"], "true label differs: " + ident)
        joined.append(dict(row, channel=source["channel"]))
    require({r["channel"] for r in joined} == set(CHANNELS), "both channels required")
    require([{k: r[k] for k in FIELDS} for r in joined] == list(left.values()),
            "original predictions changed")
    return joined


def word_count(text):
    """Count unique normalized words, matching the historical stats measure."""
    return len(set(tokenize(text)))


def rate(wrong, total):
    require(type(wrong) is int and type(total) is int and 0 <= wrong <= total
            and total > 0, "invalid counts")
    return {"wrong": wrong, "total": total, "rate": wrong / total}


def summarize(rows):
    rows = list(rows)
    index_records([{k: v for k, v in r.items() if k != "channel"} for r in rows],
                  len(rows))
    require({r["channel"] for r in rows} == set(CHANNELS), "invalid channel coverage")
    groups = {c: [r for r in rows if r["channel"] == c] for c in CHANNELS}
    require(sum(map(len, groups.values())) == len(rows), "group total mismatch")
    rates = {}
    for router in ROUTERS:
        overall = rate(sum(r[router] != r["expected"] for r in rows), len(rows))
        result = {}
        for c, members in groups.items():
            counts = rate(sum(r[router] != r["expected"] for r in members), len(members))
            counts["delta_pp"] = float(100 * (
                Fraction(counts["wrong"], counts["total"]) -
                Fraction(overall["wrong"], overall["total"])))
            result[c] = counts
        require(sum(result[c]["wrong"] for c in CHANNELS) == overall["wrong"],
                "wrong count mismatch")
        gap = float(100 * (Fraction(result["mobile"]["wrong"], result["mobile"]["total"]) -
                           Fraction(result["web"]["wrong"], result["web"]["total"])))
        rates[router] = {**result, "overall": overall, "mobile_minus_web_pp": gap}
    words = {c: [word_count(r["text"]) for r in group] for c, group in groups.items()}
    # Identical bins (including zero-count bins) and '#' count scales.
    width = 3
    top = max(max(values) for values in words.values()) // width
    stats = {}
    for c, values in words.items():
        bins = [{"lower": i*width, "upper": i*width+width-1,
                 "count": sum(v//width == i for v in values)} for i in range(top+1)]
        n = len(values)
        avg = mean(values)
        med = median(values)
        sd = standard_deviation(values)
        reference = (sum((v - sum(values)/n)**2 for v in values)/n)**0.5
        require(isclose(avg, sum(values)/n, rel_tol=1e-12, abs_tol=1e-12), "mean mismatch")
        ordered = sorted(values)
        require(med == (ordered[(n-1)//2]+ordered[n//2])/2, "median mismatch")
        require(isclose(sd, reference, rel_tol=1e-12, abs_tol=1e-12), "population SD mismatch")
        require(sum(b["count"] for b in bins) == n, "histogram count mismatch")
        stats[c] = {"total": n, "mean": avg, "median": med, "population_sd": sd,
                    "minimum": min(values), "maximum": max(values), "bins": bins}
    return {"total": len(rows), "rates": rates, "word_counts": stats}


def render_rates(summary):
    lines = ["Error rates by channel and frozen router",
             "Scale: 0 to 100%; one # represents approximately 2 percentage points.",
             "Bars rounded to nearest character; exact rates from integer counts.",
             "                 0%        20%       40%       60%       80%      100%"]
    for c in (*CHANNELS, "overall"):
        for router in ROUTERS:
            d = summary["rates"][router][c]
            bar = "#" * round(50*d["rate"])
            delta = f"; delta from overall {d['delta_pp']:+.2f} pp" if c != "overall" else ""
            lines.append(f"{c:7} {router:5} |{bar:<50}| {d['wrong']}/{d['total']} = {d['rate']:.2%}{delta}")
    for router in ROUTERS:
        lines.append(f"{router}: mobile minus web = {summary['rates'][router]['mobile_minus_web_pp']:+.2f} pp")
    return "\n".join(lines) + "\n"


def render_histogram(summary, channel):
    require(channel in CHANNELS, "unknown channel")
    s = summary["word_counts"][channel]
    lines = [f"{channel} held-out word-count histogram (n={s['total']})",
             "Unique normalized words; bins are inclusive, width 3; one # per ticket.",
             f"Mean={s['mean']:.6f}; median={s['median']:.6f}; population SD={s['population_sd']:.6f}",
             f"Minimum={s['minimum']}; maximum={s['maximum']}"]
    for b in s["bins"]:
        lines.append(f"{b['lower']:3}-{b['upper']:<3} | {'#'*b['count']} ({b['count']})")
    lines.append(f"Histogram total: {sum(b['count'] for b in s['bins'])}/{s['total']}")
    return "\n".join(lines)+"\n"


def validate_joined(artifact):
    payload = artifact["payload"]
    require(fingerprint(payload) == artifact["sha256"], "joined fingerprint mismatch")
    require(payload["source_payload_sha256"] == PAYLOAD_SHA, "wrong source prediction identity")
    require(payload["source_base"] == BASE, "wrong source checkpoint")
    rows = payload["rows"]
    require(len(rows) == 60, "wrong audit population")
    require(payload["summary"] == summarize(rows), "joined summary differs")
    require([payload["summary"]["rates"][k]["overall"]["wrong"] for k in ROUTERS] == [40,17],
            "accepted error totals differ")
    return payload


if __name__ == "__main__":
    # Direct reporting is read-only and never reopens the held-out file.
    path = OUTPUT / "attempt/joined-audit.json"
    payload = validate_joined(json.loads(path.read_text(encoding="utf-8")))
    print(render_rates(payload["summary"]), end="")
    for channel in CHANNELS:
        print(render_histogram(payload["summary"], channel), end="")
