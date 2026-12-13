from pathlib import Path
import json,shutil,hashlib,difflib,datetime
from pypdf import PdfReader
R=Path('E:/BCDATN');O=R/'output/database-design-report-20261212'
state=json.loads((O/'state.json').read_text(encoding='utf-8'));build=Path(state['build']);B=Path(state['backup'])
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
snapshot=json.loads((build/'source-hashes.json').read_text(encoding='utf-8'))
assert all(h(R/k)==v and h(build/k)==v for k,v in snapshot.items())
r=PdfReader(build/'main.pdf')
unexpected=[]
for i,p in enumerate(r.pages):
    width,height=float(p.mediabox.width),float(p.mediabox.height)
    if i==79:
        assert abs(width-841.89)<1 and abs(height-595.28)<1 and p.rotation==270
    elif abs(width-595.28)>1 or abs(height-841.89)>1 or p.rotation:
        unexpected.append(i+1)
assert not unexpected,unexpected
for name in state['allowed']:
    a=(B/name).read_text(encoding='utf-8-sig')
    b=(R/name).read_text(encoding='utf-8-sig')
    (O/(Path(name).name+'.diff')).write_text(''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='before',tofile='after')),encoding='utf-8')
generated=O/('generated-before-publish-'+datetime.datetime.now().strftime('%H%M%S'))
generated.mkdir()
files=['main.pdf','main.aux','main.toc','main.out','main.bbl','main.bcf','main.run.xml','main.log','main.lof','main.lot']
for name in files:
    if (build/name).exists():
        if (R/name).exists():shutil.copy2(R/name,generated/name)
        shutil.copy2(build/name,R/name)
assert h(R/'main.pdf')==h(build/'main.pdf')
report=json.loads((O/'verification-final.json').read_text(encoding='utf-8'))
report.update({'published_pdf':str(R/'main.pdf'),'published_pdf_sha256':h(R/'main.pdf'),'other_pages_portrait':True})
(O/'verification-final.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'pdf':str(R/'main.pdf'),'pages':len(r.pages),'erdFigure':'4.22','erdPage':80,'otherPagesPortrait':True,'modifiedSources':state['allowed']},ensure_ascii=False))

