#!/usr/bin/env python3
from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[1]
a=json.loads((root/'plugin.json').read_text())
b=json.loads((root/'.codex-plugin/plugin.json').read_text())
assert a['name']==b['name']=='ideario-contextual'
assert a['version']==b['version']=='0.5.3'
skills=list(root.glob('skills/*/SKILL.md'))
assert len(skills)==12, f'Esperadas 12 skills, encontradas {len(skills)}'
for f in skills:
 s=f.read_text(encoding='utf-8')
 assert s.startswith('---\n') and re.search(r'(?m)^name:\s*[^\n]+',s),str(f)
for f in ['assets/ideario-logo-512.png','assets/ideario-composer-128.png','README.md','agents/openai.yaml','references/FLUXOS_DE_CONSENTIMENTO.md']:
 assert (root/f).is_file(),f
assert not (root/'.env').exists()
print('OK: versão',a['version'],'; habilidades',len(skills))
