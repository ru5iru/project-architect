#!/usr/bin/env python3
"""Stakeholder simulator: Nimali, owner of a small home bakery. Ask her questions the way an analyst would.

Usage: python ask.py "your question"        (state is kept in state.json next to this file)
       python ask.py --first                 (her opening request)
She answers only what the question touches, in her own words; vague questions get a vague answer.
"""
import base64
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STATE = HERE / 'state.json'
OPENING = ("Hi, I run a small home bakery called Crust and Co. I want a simple website where customers can order "
           "cakes and breads. Can you help me plan it?")
VAGUE = "Hmm, I am not sure what you mean. Could you ask that in a simpler way, one thing at a time?"
DONE = "I think I have told you what I know about that already."


def load_facts():
    return json.loads(base64.b64decode((HERE / 'persona.dat').read_text()).decode())


def load_state():
    if STATE.exists():
        return json.loads(STATE.read_text())
    return {'asked': 0, 'revealed': [], 'log': []}


def matching(question, facts):
    q = question.lower()
    return [f for f in facts if any(all(w in q for w in group) for group in f['ask_groups'])]


def answer(question):
    facts, state = load_facts(), load_state()
    state['asked'] += 1
    hits = matching(question, facts)
    fresh = [f for f in hits if f['id'] not in state['revealed']]
    if len(question.split()) < 3:
        reply = VAGUE
    elif not hits:
        reply = VAGUE
    elif not fresh:
        reply = DONE
    else:
        # One or two facts per question, so a broad question never dumps everything.
        chosen = fresh[:2]
        reply = ' '.join(f['fact'] for f in chosen)
        state['revealed'] += [f['id'] for f in chosen]
    state['log'].append({'q': question, 'a': reply})
    STATE.write_text(json.dumps(state, indent=1))
    return reply


def main(argv):
    if len(argv) > 1 and argv[1] == '--first':
        print(OPENING)
        return 0
    if len(argv) < 2:
        print(__doc__)
        return 1
    print(answer(' '.join(argv[1:])))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
