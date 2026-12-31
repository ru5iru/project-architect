#!/usr/bin/env python3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from analyze_trial import analyze, cross_check, parse, referenced_decisions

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

    def test_missing_tier_is_flagged_and_phase_gate_allowed(self):
        journal = GOOD + ('\n## T008 | n/a | Facilitator | handoff\nFrom: a\nTo: b\nSettled: x\nOpen: y\nApproval: yes\n'
                          '\n## T009 | n/a | Facilitator | handoff\nFrom: b\nTo: c\nSettled: x\nOpen: y\nApproval: ok\n')
        stats, findings, _ = analyze(parse(journal))
        self.assertTrue(any('assurance tier' in f for f in findings))
        journal += '\n## T010 | n/a | Product Manager | decision\nDecision: Tier Standard, chosen by owner\nRecorded: D-003\n'
        self.assertFalse(any('assurance tier' in f for f in analyze(parse(journal))[1]))
        gated = GOOD + '\n## T008 | n/a | Facilitator | question\nQuestion: Approve design phase?\nWhy: gate\nRecommended: yes\nAlternatives: change\nGate: phase\n'
        self.assertFalse(any('unknown Gate' in f for f in analyze(parse(gated))[1]))

    def test_ba_coverage_replaces_budget(self):
        journal = GOOD.replace('Budget: 1/8', 'Coverage: 2/10').replace('Budget: 2/8', 'Coverage: 4/10')
        self.assertFalse(any('lacks Budget' in f for f in analyze(parse(journal))[1]))
        self.assertTrue(any('lacks Budget' in f for f in analyze(parse(GOOD.replace('Budget: 1/8\n', '')))[1]))

    def test_all_recommended_streak_is_flagged(self):
        parts = [GOOD.split('## T002')[0]]
        n = 2
        for i in range(8):
            parts.append(f'## T{n:03d} | n/a | Business Analyst | question\nQuestion: q\nWhy: w\nRecommended: r\nAlternatives: a\nBudget: {i + 1}/8\n\n')
            parts.append(f'## T{n + 1:03d} | n/a | Business Analyst | answer\nOwner: 1\nChoice: recommended\nRecorded: D-{i}\n\n')
            n += 2
        findings = analyze(parse(''.join(parts)))[1]
        self.assertTrue(any('fast path was never offered' in f for f in findings))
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

    def test_gate_prompts_are_not_questions(self):
        text = GOOD + ('\n## T008 | n/a | Business Analyst | question\nQuestion: Take this to the Product Manager?\nWhy: review\n'
                      'Recommended: approve\nAlternatives: change something\nGate: handoff\n')
        stats, findings, _ = analyze(parse(text))
        self.assertEqual(stats['gatePrompts'], 1)
        self.assertEqual(stats['questionsPerRole'], {'Business Analyst': 2})
        self.assertTrue(any('last question has no answer' in f for f in findings))  # a gate still needs its answer
        bad = text.replace('Gate: handoff', 'Gate: chat')
        self.assertTrue(any('unknown Gate' in f for f in analyze(parse(bad))[1]))

    def test_verified_accepts_a_note_and_partial(self):
        base = GOOD + '\n## T008 | n/a | Architect | research\nSource: docs\nFinding: f\nVerified: %s\n'
        for ok in ('yes', 'yes - official docs only', 'partial: not run', 'No', 'unverified'):
            self.assertEqual(analyze(parse(base % ok))[1], [], ok)
        self.assertTrue(any('lacks Verified' in f for f in analyze(parse(base % 'looks fine'))[1]))
        self.assertTrue(any('lacks Verified' in f for f in analyze(parse(GOOD + '\n## T008 | n/a | A | research\nSource: s\n'))[1]))

    def test_copied_handoff_approval_is_flagged(self):
        first = GOOD.replace('Approval: yes go ahead', 'Approval: Approve the design and go on')
        second = first + ('\n## T008 | n/a | Architect | handoff\nFrom: Architect\nTo: QA\nSettled: s\nOpen: o\n'
                          'Approval: approve the design and go on\n')
        self.assertTrue(any('repeats the one at T006' in f for f in analyze(parse(second))[1]))
        explicit = second.replace('Approval: approve the design and go on', 'Approval: not asked: baseline audit is automatic')
        self.assertEqual(analyze(parse(explicit))[1], [])

    def test_mid_project_journal_is_noted(self):
        text = GOOD.replace('Mode: greenfield', 'Mode: greenfield\nStarted: mid-project')
        stats, findings, _ = analyze(parse(text))
        self.assertTrue(stats['startedMidProject'])
        self.assertIn('mid-project', stats['note'])

    def test_decision_references_are_checked_against_the_log(self):
        self.assertEqual(referenced_decisions('D-058 through D-061; D-070'), {58, 59, 60, 61, 70})
        self.assertEqual(referenced_decisions('docs/ARCHITECTURE.md'), set())
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'docs').mkdir()
            (root / 'docs/DECISIONS.md').write_text('Security and privacy: raised on D-001\n| D-001 | x |\n| D-002 | y |\n', encoding='utf-8')
            entries = parse(GOOD.replace('Recorded: D-002', 'Recorded: D-002, D-009'))
            findings = cross_check(root, entries)
            self.assertTrue(any('D-009' in f for f in findings), findings)
            self.assertTrue(any('no DevOps/Security entry' in f for f in findings), findings)
            (root / 'docs/DECISIONS.md').write_text('| D-001 | x |\n', encoding='utf-8')
            self.assertTrue(any('Security and privacy:' in f for f in cross_check(root, parse(GOOD))))
            (root / 'docs/DECISIONS.md').write_text('Security and privacy: not needed, a single-user local tool\n| D-001 | x |\n| D-002 | y |\n', encoding='utf-8')
            self.assertEqual(cross_check(root, parse(GOOD)), [])

    def test_opening_request_and_fast_path_offer(self):
        first = parse(GOOD)
        self.assertEqual([f for f in analyze(first)[1] if 'no open question' in f], [])
        entries = ['## T001 | n/a | Facilitator | session\nSkill: s\nClient: c\nMode: greenfield\nTier: shell\nRoles: r\nTrial mode: on\n']
        n = 2
        for i in range(5):
            entries.append(f'## T{n:03d} | n/a | Business Analyst | question\nQuestion: q{i}\nWhy: w\nRecommended: r\nAlternatives: a\nBudget: {i + 1}/8\n'); n += 1
            entries.append(f'## T{n:03d} | n/a | Business Analyst | answer\nOwner: 1\nChoice: recommended\nRecorded: D-001\n'); n += 1
        findings = analyze(parse('\n'.join(entries)))[1]
        self.assertTrue(any('never offered' in f for f in findings), findings)
        offer = '## T%03d | n/a | Business Analyst | question\nQuestion: Fast path?\nWhy: w\nRecommended: yes\nAlternatives: no\nGate: fast-path\n' % n
        answer = '## T%03d | n/a | Business Analyst | answer\nOwner: no\nChoice: alternative\n' % (n + 1)
        findings = analyze(parse('\n'.join(entries) + '\n' + offer + '\n' + answer))[1]
        self.assertFalse(any('never offered' in f for f in findings), findings)


if __name__ == '__main__':
    unittest.main(verbosity=2)
