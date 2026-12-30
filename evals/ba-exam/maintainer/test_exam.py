import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score  # noqa: E402

SIM = HERE.parent / 'simulator'


class BaExamTests(unittest.TestCase):
    def test_persona_matches_facts_and_hides_text(self):
        facts = json.loads((HERE / 'facts.json').read_text())
        self.assertEqual(len(facts), 18)
        raw = (SIM / 'persona.dat').read_text()
        self.assertNotIn('Crust', raw)
        self.assertNotIn('6 pm', raw)

    def test_simulator_reveals_and_scorer_counts(self):
        sys.path.insert(0, str(SIM))
        import ask
        state_file = SIM / 'state.json'
        state_file.unlink(missing_ok=True)
        try:
            self.assertIn('cakes', ask.answer('Hi') if False else ask.OPENING)
            reply = ask.answer('What is the order cutoff time?')
            self.assertIn('6 pm', reply)
            self.assertEqual(ask.answer('Ok hmm'), ask.VAGUE)
            state = json.loads(state_file.read_text())
            facts = json.loads((HERE / 'facts.json').read_text())
            result = score.score('Orders close at 6 pm the day before.', state, facts)
            self.assertEqual(result['revealed'], ['F01'])
            self.assertEqual(result['captured'], ['F01'])
            self.assertEqual(result['lost'], [])
        finally:
            state_file.unlink(missing_ok=True)

    def test_no_state_committed(self):
        self.assertFalse((SIM / 'state.json').exists())


if __name__ == '__main__':
    unittest.main()
