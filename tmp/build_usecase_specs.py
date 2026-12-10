from pathlib import Path
import json,re,hashlib

ROOT=Path('E:/BCDATN')
INDEX=json.loads((ROOT/'output/usecases-uml-6modules-20261201/usecase-index.json').read_text(encoding='utf-8'))
NAMES={uid:case['label'] for page in INDEX['pages'] for uid,case in page['cases'].items() if not uid.startswith('UC-TQ-')}
RECORDS={}

def add(uid,actor,pre,trigger,steps,alternative,exception,post,relation=''):
    assert uid in NAMES and uid not in RECORDS,uid
    assert len(steps)>=3,uid
    RECORDS[uid]=dict(id=uid,name=NAMES[uid],actor=actor,pre=pre,trigger=trigger,steps=steps,alternative=alternative,exception=exception,post=post,relation=relation)

for part in ['specs_common_catalog_supplier.py','specs_planning_tender.py','specs_contract_assets.py']:
    exec(compile((ROOT/'tmp'/part).read_text(encoding='utf-8'),part,'exec'))

assert set(RECORDS)==set(NAMES),(set(NAMES)-set(RECORDS),set(RECORDS)-set(NAMES))
assert len(RECORDS)==75

def tex(s):
    escapes={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}'}
    return ''.join(escapes.get(c,c) for c in s)

groups={'common':['UC-C-'],'catalog':['UC-M1-'],'supplier':['UC-M2-'],'planning':['UC-M3-'],'tender':['UC-M4-'],'contract':['UC-M5-'],'receiving':[f'UC-M6-{i:02d}' for i in range(1,9)],'lifecycle':[f'UC-M6-{i:02d}' for i in range(9,19)]}
out=ROOT/'Components/main/usecase_specs';out.mkdir(exist_ok=True)
for group,prefixes in groups.items():
    rows=[]
    for uid,r in RECORDS.items():
        if not any(uid.startswith(prefix) for prefix in prefixes):continue
        rows.extend([r'\par\addvspace{8pt}\noindent\begin{minipage}{\textwidth}',r'\subsubsection*{Đặc tả '+tex(uid)+': '+tex(r['name'])+'}',r'{\small\setlength{\parskip}{0pt}\renewcommand{\arraystretch}{1.12}\captionsetup{hypcap=false}',r'\captionof{table}{Đặc tả '+tex(uid)+': '+tex(r['name'])+r'}\label{tab:spec-'+uid.lower()+r'}',r'\begin{tabularx}{\textwidth}{|>{\raggedright\arraybackslash}p{2.55cm}|>{\raggedright\arraybackslash}X|}\hline',r'\textbf{Thành phần} & \textbf{Nội dung} \\ \hline'])
        fields=[('Mục tiêu',r['name']+'.'),('Tác nhân',r['actor']),('Kích hoạt',r['trigger']),('Tiền điều kiện',r['pre'])]
        rows.extend(tex(k)+' & '+tex(v)+r' \\ \hline' for k,v in fields)
        rows.append('Luồng chính & '+' \\newline '.join(r'\textbf{'+str(i)+'.} '+tex(step) for i,step in enumerate(r['steps'],1))+r' \\ \hline')
        fields=[('Luồng thay thế',r['alternative']),('Ngoại lệ',r['exception']),('Hậu điều kiện',r['post'])]
        if r['relation']:fields.append(('Liên hệ',r['relation']))
        rows.extend(tex(k)+' & '+tex(v)+r' \\ \hline' for k,v in fields)
        rows.extend([r'\end{tabularx}}',r'\end{minipage}\par\addvspace{8pt}',''])
    (out/(group+'.tex')).write_text('\n'.join(rows),encoding='utf-8')

manifest={'count':len(RECORDS),'groupCounts':{g:sum(any(uid.startswith(p) for p in ps) for uid in RECORDS) for g,ps in groups.items()},'records':list(RECORDS.values())}
(ROOT/'tmp/usecase-specifications-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in manifest.items() if k!='records'},ensure_ascii=False))
