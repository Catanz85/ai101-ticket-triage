import unittest
from hybrid import qualify, signal, decide, measure, select, CUTOFFS, final, tune
from tempfile import TemporaryDirectory
from pathlib import Path
from unittest.mock import Mock

class HybridTests(unittest.TestCase):
    def test_rule_priority(self):
        classifier = Mock(side_effect=AssertionError('Unexpected classifier call'))
        self.assertEqual(signal('refund', [], ['billing_keyword'], classifier)['source'], 'rule')
        classifier.assert_not_called()

    def test_fallback(self):
        classifier = Mock(return_value={'prediction':'other','confidence':{'other':0.6}})
        for text in ('hello', 'refund'):
            self.assertEqual(signal(text, [], [], classifier)['source'], 'classifier')
        self.assertEqual(classifier.call_count, 2)

    def test_boundary(self):
        s = {'source':'classifier','route':'other','score':0.6}
        self.assertEqual(decide(s, 0.8)['route'], 'review')
        self.assertEqual(decide(s, 0.6)['route'], 'other')
        self.assertEqual(decide(s, 0.4)['route'], 'other')

    def test_qualification(self):
        fit = [{'text':'refund','category':'billing'}]*5
        self.assertEqual(qualify(fit)[0], ['billing_keyword'])
        self.assertEqual(qualify(fit[:4])[0], [])
        self.assertEqual(qualify(fit+[{'text':'refund','category':'other'}])[0], [])

    def test_counts_and_selection(self):
        examples = [{'id':'1','channel':'web','category':'billing'},
                    {'id':'2','channel':'mobile','category':'other'}]
        signals = [{'source':'classifier','route':'other','score':0.6},
                   {'source':'classifier','route':'other','score':0.9}]
        results = [measure(examples, signals, c) for c in CUTOFFS]
        self.assertEqual([r['objective'] for r in results], [1,1,1,2])
        self.assertEqual(select(results), (0.4,[0.4,0.6,0.8]))
        self.assertEqual(results[2]['groups']['web']['reviews'], 1)
        self.assertEqual(results[2]['automatic_errors'], 0)

    def test_final_guard(self):
        training = [{'id':str(i),'channel':'web','text':'refund','category':'billing'} for i in range(240)]
        selection = tune(training)
        held = [{'id':str(i+240),'channel':'mobile','text':'refund','category':'billing'} for i in range(60)]
        with TemporaryDirectory() as tmp:
            attempt = Path(tmp)/'attempt'
            def load():
                self.assertTrue((attempt/'selection.json').is_file())
                return held
            loader = Mock(side_effect=load)
            self.assertEqual(final(training, selection, loader, attempt)['total'], 60)
            with self.assertRaises(FileExistsError):
                final(training, selection, loader, attempt)
            loader.assert_called_once()
