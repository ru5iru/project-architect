#!/usr/bin/env python3
"""Maintainer: encode facts.json into simulator/persona.dat so the analyst agent cannot read the hidden facts by accident."""
import base64
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
facts = json.loads((HERE / 'facts.json').read_text(encoding='utf-8'))
visible = [{'id': f['id'], 'fact': f['fact'], 'ask_groups': f['ask_groups']} for f in facts]
(HERE.parent / 'simulator' / 'persona.dat').write_text(base64.b64encode(json.dumps(visible).encode()).decode(), encoding='utf-8')
print(f'Encoded {len(visible)} facts')
