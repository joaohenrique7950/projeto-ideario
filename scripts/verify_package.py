#!/usr/bin/env python3
from pathlib import Path
import json, re, struct
root=Path(__file__).resolve().parents[1]
a=json.loads((root/'plugin.json').read_text(encoding='utf-8'))
b=json.loads((root/'.codex-plugin/plugin.json').read_text(encoding='utf-8'))
assert a['name']==b['name']=='ideario-contextual'
assert a['version']==b['version'], 'Manifestos com versões diferentes'
assert re.fullmatch(r'\d+\.\d+\.\d+',a['version']), 'Versão semântica inválida'
skills=list(root.glob('skills/*/SKILL.md'))
assert len(skills)==12, f'Esperadas 12 skills, encontradas {len(skills)}'
for f in skills:
 s=f.read_text(encoding='utf-8')
 assert s.startswith('---\n') and re.search(r'(?m)^name:\s*[^\n]+',s),str(f)
for f in ['assets/ideario-logo-512.png','assets/ideario-composer-128.png','assets/ideario-mark.svg','assets/readme-hero.svg','README.md','agents/openai.yaml','references/FLUXOS_DE_CONSENTIMENTO.md']:
 assert (root/f).is_file(),f
for f,size in [('assets/ideario-logo-512.png',512),('assets/ideario-composer-128.png',128)]:
 data=(root/f).read_bytes()
 assert data[:8]==b'\x89PNG\r\n\x1a\n', 'PNG inválido: '+f
 assert struct.unpack('>II',data[16:24])==(size,size), 'Dimensões incorretas: '+f
assert not (root/'.env').exists()
print('OK: versão',a['version'],'; habilidades',len(skills),'; assets de marca verificados')
