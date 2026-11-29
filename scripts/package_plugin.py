#!/usr/bin/env python3
from pathlib import Path
import zipfile,argparse,json
root=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--tag',required=True);p.add_argument('--output',required=True);a=p.parse_args()
v=json.loads((root/'plugin.json').read_text())['version']
assert a.tag=='v'+v, f'Incompatibilidade entre tag {a.tag} e versão {v}'
paths=[root/q for q in ['plugin.json','.codex-plugin/plugin.json','README.md','PRIVACIDADE.md','REFERENCIA_DE_TESTES.md']]
for d in ['agents','assets','references','skills']:
 paths += [p for p in (root/d).rglob('*') if p.is_file()]
with zipfile.ZipFile(a.output,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for f in sorted(paths):
  assert not f.name.startswith('.env')
  z.write(f,f.relative_to(root).as_posix())
print('Pacote criado:',a.output,len(paths),'arquivos')
