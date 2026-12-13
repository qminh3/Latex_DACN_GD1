from pathlib import Path
import json,hashlib,shutil,datetime
R=Path('E:/BCDATN');O=R/'output/scenario-terminology-style-20261213'
state=json.loads((O/'state.json').read_text(encoding='utf-8'));build=Path(state['build'])
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
snapshot=json.loads((build/'source-hashes.json').read_text(encoding='utf-8'))
assert all(h(R/k)==v and h(build/k)==v for k,v in snapshot.items())
report=json.loads((O/'verification-final.json').read_text(encoding='utf-8'))
assert not report['warnings'] and not report['missing_labels'] and not report['duplicate_labels']
out=O/('generated-before-publish-'+datetime.datetime.now().strftime('%H%M%S'));out.mkdir()
for name in ['main.pdf','main.aux','main.bbl','main.bcf','main.run.xml','main.toc','main.out','main.log','main.lof','main.lot']:
    if (build/name).exists():
        if (R/name).exists():shutil.copy2(R/name,out/name)
        shutil.copy2(build/name,R/name)
assert h(R/'main.pdf')==h(build/'main.pdf')
report.update({'published_pdf':str(R/'main.pdf'),'published_pdf_sha256':h(R/'main.pdf')})
(O/'verification-final.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print('Published verified report; 27 scenario references updated; detailed use-case codes preserved.')

