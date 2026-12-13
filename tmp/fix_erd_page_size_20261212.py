from pathlib import Path
import json,hashlib
r=Path('E:/BCDATN');o=r/'output/database-design-report-20261212'
state=json.loads((o/'state.json').read_text(encoding='utf-8'));build=Path(state['build'])
name='Components/main/chuong_4_database_design.tex'
p=r/name;t=p.read_text(encoding='utf-8')
t=t.replace(r'\special{papersize=297mm,210mm}',r'\AddToHookNext{shipout/before}{\global\setbox\ShipoutBox\vbox{\special{papersize=297mm,210mm}\box\ShipoutBox}}',1)
t=t.replace(r'\special{papersize=210mm,297mm}',r'\AddToHookNext{shipout/before}{\global\setbox\ShipoutBox\vbox{\special{papersize=210mm,297mm}\box\ShipoutBox}}',1)
p.write_text(t,encoding='utf-8');(build/name).write_text(t,encoding='utf-8')
(o/'database-design-prepared.tex').write_text(t,encoding='utf-8')
m=json.loads((build/'source-hashes.json').read_text(encoding='utf-8'))
m[str(Path(name))]=hashlib.sha256(p.read_bytes()).hexdigest()
(build/'source-hashes.json').write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf-8')
print('Updated page-size instructions at page output.')

