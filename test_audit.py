"""Synthetic-only audit tests. No project ticket file is opened."""
import copy
import unittest
from math import sqrt
import audit as a


def pred(i, text="a b", expected="account", rule="account", bayes="account"):
    p = dict(id=str(i), text=text, expected=expected, rule=rule, bayes=bayes)
    return dict(p, outcome=a.outcome(p))


def metadata(p, channel):
    return dict(id=p["id"], channel=channel, text=p["text"], category=p["expected"])


def sample():
    # 5 web, 3 mobile; synthetic worksheet.
    ps = [pred(i, " ".join(f"w{j}" for j in range(n)),
               rule="other" if i in (1,2,6,7) else "account",
               bayes="other" if i in (1,6) else "account")
          for i,n in enumerate([3,6,6,9,11,1,2,3], 1)]
    ms = [metadata(p, "web" if i<5 else "mobile") for i,p in enumerate(ps)]
    return ps, ms


class TestAudit(unittest.TestCase):
    def setUp(self):
        self.ps,self.ms=sample()

    def joined(self):
        return a.join_channels(self.ps,self.ms,8)

    def summary(self):
        return a.summarize(self.joined())

    def test_join_order_independent(self):
        self.assertEqual(a.join_channels(self.ps,self.ms[::-1],8),self.joined())

    def test_join_keeps_original(self):
        before=copy.deepcopy(self.ps)
        result=self.joined()
        self.assertEqual(self.ps,before)
        self.assertEqual([{k:v for k,v in p.items() if k!="channel"} for p in result],before)

    def test_record_count(self):
        with self.assertRaises(ValueError): a.join_channels(self.ps,self.ms[:-1],8)

    def test_duplicate_prediction_id(self):
        self.ps[1]["id"]=self.ps[0]["id"]
        with self.assertRaisesRegex(ValueError,"duplicate"): self.joined()

    def test_duplicate_metadata_id(self):
        self.ms[1]["id"]=self.ms[0]["id"]
        with self.assertRaisesRegex(ValueError,"duplicate"): self.joined()

    def test_unexpected_id(self):
        self.ms[0]["id"]="extra"
        with self.assertRaisesRegex(ValueError,"unexpected ID"): self.joined()

    def test_text_mismatch(self):
        self.ms[0]["text"]+=" "
        with self.assertRaisesRegex(ValueError,"text differs"): self.joined()

    def test_label_mismatch(self):
        self.ms[0]["category"]="billing"
        with self.assertRaisesRegex(ValueError,"true label differs"): self.joined()

    def test_invalid_channel(self):
        self.ms[0]["channel"]="email"
        with self.assertRaisesRegex(ValueError,"channel"): self.joined()

    def test_missing_channel_group(self):
        for r in self.ms: r["channel"]="web"
        with self.assertRaisesRegex(ValueError,"both channels"): self.joined()

    def test_invalid_prediction(self):
        self.ps[0]["rule"]="INVALID"
        with self.assertRaisesRegex(ValueError,"category"): self.joined()

    def test_inconsistent_outcome(self):
        self.ps[0]["outcome"]="both correct"
        with self.assertRaisesRegex(ValueError,"outcome"): self.joined()

    def test_missing_schema_field(self):
        del self.ms[0]["channel"]
        with self.assertRaisesRegex(ValueError,"schema"): self.joined()

    def test_rate_bounds(self):
        for pair in [(1,0),(-1,2),(3,2),(True,2)]:
            with self.subTest(pair=pair), self.assertRaises(ValueError): a.rate(*pair)

    def test_rule_rates(self):
        r=self.summary()["rates"]["rule"]
        self.assertEqual([(r[c]["wrong"],r[c]["total"],r[c]["rate"]) for c in ("web","mobile","overall")],
                         [(2,5,.4),(2,3,2/3),(4,8,.5)])

    def test_bayes_rates(self):
        r=self.summary()["rates"]["bayes"]
        self.assertEqual([(r[c]["wrong"],r[c]["total"],r[c]["rate"]) for c in ("web","mobile","overall")],
                         [(1,5,.2),(1,3,1/3),(2,8,.25)])

    def test_weighted_overall(self):
        r=self.summary()["rates"]["rule"]
        self.assertNotAlmostEqual(r["overall"]["rate"],(r["web"]["rate"]+r["mobile"]["rate"])/2)

    def test_deltas(self):
        r=self.summary()["rates"]
        self.assertAlmostEqual(r["rule"]["web"]["delta_pp"],-10)
        self.assertAlmostEqual(r["rule"]["mobile"]["delta_pp"],100/6)
        self.assertAlmostEqual(r["bayes"]["web"]["delta_pp"],-5)
        self.assertAlmostEqual(r["bayes"]["mobile"]["delta_pp"],100/12)

    def test_gap(self):
        r=self.summary()["rates"]
        self.assertAlmostEqual(r["rule"]["mobile_minus_web_pp"],100*(2/3-2/5))
        self.assertAlmostEqual(r["bayes"]["mobile_minus_web_pp"],100*(1/3-1/5))

    def test_tokenizer_and_unique_count(self):
        self.assertEqual(a.word_count("Reset RESET, password!"),2)
        self.assertEqual(a.word_count(""),0)

    def test_population_statistics(self):
        s=self.summary()["word_counts"]
        self.assertEqual((s["web"]["mean"],s["web"]["median"]),(7,6))
        self.assertAlmostEqual(s["web"]["population_sd"],sqrt(7.6))
        self.assertEqual((s["mobile"]["mean"],s["mobile"]["median"]),(2,2))
        self.assertAlmostEqual(s["mobile"]["population_sd"],sqrt(2/3))

    def test_common_histogram_bins(self):
        s=self.summary()["word_counts"]
        self.assertEqual([b["count"] for b in s["web"]["bins"]],[0,1,2,2])
        self.assertEqual([b["count"] for b in s["mobile"]["bins"]],[2,1,0,0])
        for c in a.CHANNELS:
            self.assertEqual(sum(b["count"] for b in s[c]["bins"]),s[c]["total"])

    def test_render_rates(self):
        chart=a.render_rates(self.summary())
        for text in ("2/5 = 40.00%","2/3 = 66.67%","4/8 = 50.00%","1/3 = 33.33%"):
            self.assertIn(text,chart)

    def test_render_histograms(self):
        s=self.summary()
        self.assertIn("Histogram total: 5/5",a.render_histogram(s,"web"))
        self.assertIn("Histogram total: 3/3",a.render_histogram(s,"mobile"))


if __name__ == "__main__":
    unittest.main()
