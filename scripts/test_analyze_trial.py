#!/usr/bin/env python3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from analyze_trial import analyze, parse

SCRIPT = Path(__file__).parent / 'analyze_trial.py'

GOOD = '''# Trial journal

## T001 | n/a | Facilitator | session
Skill: project-architect 1.1.0
Client: example
Mode: greenfield
Trial mode: on

## T002 | n/a | Business Analyst | question
Question: Who uses it?
Why: decides whether accounts are needed
Recommended: only me
Alternatives: (b) a small team
Budget: 1/8

## T003 | n/a | Business Analyst | answer
Owner: just me
Choice: recommended
Recorded: D-001

## T004 | n/a | Business Analyst | question
Question: Where is data kept?
Why: decides storage
Recommended: a local file
Alternatives: a hosted database
Budget: 2/8

## T005 | n/a | Business Analyst | answer
Owner: hosted, I want phone access
Choice: alternative
Recorded: D-002

## T006 | n/a | Business Analyst | handoff
From: Business Analyst
To: Product Manager
Settled: users, storage
Open: backup
Approval: yes go ahead

## T007 | n/a | Business Analyst | observation
Note: the budget wording was unclear
'''


class AnalyzeTrialTests(unittest.TestCase):
    def test_parse_reads_entries_and_continuations(self):
        entries = parse(GOOD + '\n## T008 | n/a | Architect | deviation\nRule: ask the format\nWhat: long text\n  continues here\n')
        self.assertEqual(entries[0]['kind'], 'session')
        self.assertEqual(entries[-1]['fields']['What'], 'long text continues here')

    def test_clean_journal_has_no_findings(self):
        stats, findings, notes = analyze(parse(GOOD))
        self.assertEqual(findings, [])
        self.assertEqual(stats['recommendedShare'], 0.5)
        self.assertEqual(len(notes['observation']), 1)

    def test_protocol_violations_are_found(self):
        bad = GOOD.replace('Recommended: only me\n', '').replace('Recorded: D-002\n', '')
        bad += '\n## T009 | n/a | Architect | question\nQuestion: a\nWhy: b\nRecommended: c\nAlternatives: d\nBudget: 1/1\n\n## T010 | n/a | Architect | question\nQuestion: a\nWhy: b\nRecommended: c\nAlternatives: d\nBudget: 2/1\n'
        findings = analyze(parse(bad))[1]
        self.assertTrue(any('lacks Recommended' in f for f in findings))
        self.assertTrue(any('was not recorded' in f for f in findings))
        self.assertTrue(any('not answered before T010' in f for f in findings))
        self.assertTrue(any('stated budget' in f for f in findings))
        self.assertTrue(any('last question has no answer' in f for f in findings))

    def test_all_recommended_streak_is_flagged(self):
        parts = [GOOD.split('## T002')[0]]
        n = 2
        for i in range(8):
            parts.append(f'## T{n:03d} | n/a | Business Analyst | question\nQuestion: q\nWhy: w\nRecommended: r\nAlternatives: a\nBudget: {i + 1}/8\n\n')
            parts.append(f'## T{n + 1:03d} | n/a | Business Analyst | answer\nOwner: 1\nChoice: recommended\nRecorded: D-{i}\n\n')
            n += 2
        findings = analyze(parse(''.join(parts)))[1]
        self.assertTrue(any('fast path was never used' in f for f in findings))
        self.assertTrue(any('adaptive branching is unproven' in f for f in findings))

    def test_missing_session_entry(self):
        self.assertTrue(any('does not start with a session' in f for f in analyze(parse('## T001 | n/a | X | question\nQuestion: q\n'))[1]))

    def test_cli_report_and_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(subprocess.run([sys.executable, str(SCRIPT), str(root)], capture_output=True).returncode, 2)
            (root / 'trial-log').mkdir()
            (root / 'trial-log/session.md').write_text(GOOD, encoding='utf-8')
            (root / 'README.md').write_text('Update when: x\nhello world\n', encoding='utf-8')
            done = subprocess.run([sys.executable, str(SCRIPT), str(root)], capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
            self.assertIn('Findings against the protocol', done.stdout)
            self.assertIn('README.md: 5', done.stdout)


if __name__ == '__main__':
    unittest.main(verbosity=2)
