from pathlib import Path
import hashlib,json,difflib
from pypdf import PdfReader
import pypdfium2 as pdfium
from PIL import Image,ImageDraw
root=Path('E:/BCDATN')
build=root/'tmp/architecture-clear-build-20261212'
out=root/'output/chapter4-architecture-clear-20261212'
backup=root/'backups/chapter4-architecture-clear-20261212-180847'
def h(p): return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=json.loads((build/'source-hashes.json').read_text(encoding='utf-8-sig'))
mismatch=[k for k,v in manifest.items() if h(root/k)!=v or h(build/k)!=v]
assert not mismatch,mismatch
old=json.loads((backup/'hashes.json').read_text(encoding='utf-8-sig'))
changed=[k for k,v in old.items() if h(root/k)!=v]
allowed=['Components\\main\\chuong_4.tex','Components\\main\\chuong_4_usecases.tex']
assert set(changed)==set(allowed),changed
for k in allowed:
    a=(backup/k).read_text(encoding='utf-8-sig').splitlines(True)
    b=(root/k).read_text(encoding='utf-8-sig').splitlines(True)
    (out/(Path(k).name+'.diff')).write_text(''.join(difflib.unified_diff(a,b,fromfile='before',tofile='after')),encoding='utf-8')
reader=PdfReader(build/'main.pdf')
pages=[p.extract_text() or '' for p in reader.pages]
bad=[i+1 for i,t in enumerate(pages) if '??' in t]
assert not bad,bad
targets=['Mô hình hệ thống đề xuất','Kiến trúc tổng thể','Phân chia các nhóm chức năng','Các bước xử lý một yêu cầu','Mục đích của sơ đồ']
found={}
for term in targets:
    hits=[i+1 for i,t in enumerate(pages) if term in t and i>20]
    found[term]=hits
selected=set()
for hits in found.values():
    selected.update(hits)
selected=sorted(selected)
doc=pdfium.PdfDocument(str(build/'main.pdf'))
for start in range(0,len(selected),4):
    batch=selected[start:start+4]
    canvas=Image.new('RGB',(1240,920*((len(batch)+1)//2)),'#cfcfcf')
    draw=ImageDraw.Draw(canvas)
    for j,n in enumerate(batch):
        im=doc[n-1].render(scale=1.1).to_pil().convert('RGB')
        im.thumbnail((604,880))
        x=(j%2)*620+(620-im.width)//2
        y=(j//2)*920+28
        canvas.paste(im,(x,y))
        draw.text(((j%2)*620+12,(j//2)*920+8),f'PDF page {n}',fill='black')
    canvas.save(out/f'review-{start//4+1}.png')
report={'pages':len(pages),'question_marks':bad,'changed_sources':changed,'source_snapshot_mismatch':mismatch,'headings_pages':found,'review_pages':selected}
(out/'verification-final.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False))

