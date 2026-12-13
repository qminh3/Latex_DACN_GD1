from pathlib import Path
import re,json,hashlib,difflib
from pypdf import PdfReader
import pypdfium2 as pdfium
from PIL import Image,ImageDraw
R=Path('E:/BCDATN')
O=R/'output/database-design-report-20261212'
state=json.loads((O/'state.json').read_text(encoding='utf-8'))
B=Path(state['backup']);build=Path(state['build'])
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
before=json.loads((B/'hashes.json').read_text(encoding='utf-8'))
changed=[k for k,v in before.items() if h(R/k)!=v]
assert {str(Path(x)) for x in changed}=={str(Path(x)) for x in state['allowed']},changed
snapshot=json.loads((build/'source-hashes.json').read_text(encoding='utf-8'))
mismatch=[k for k,v in snapshot.items() if h(R/k)!=v or h(build/k)!=v]
assert not mismatch,mismatch
for name in state['allowed']:
    a=(B/name).read_text(encoding='utf-8-sig')
    b=(R/name).read_text(encoding='utf-8-sig')
    old_labels=set(re.findall(r'\\label\{([^}]+)\}',a))
    new_labels=set(re.findall(r'\\label\{([^}]+)\}',b))
    assert old_labels==new_labels,(name,old_labels-new_labels,new_labels-old_labels)
for k,v in state['model_source_hashes'].items():
    assert h(Path(k))==v,k
# Read only active LaTeX sources, and verify the referenced labels.
seen=set();sources=[]
def visit(p):
    p=p.resolve()
    if p in seen:return
    seen.add(p)
    text=p.read_text(encoding='utf-8-sig')
    text=re.sub(r'(?<!\\)%[^\n]*','',text)
    sources.append(text)
    for inc in re.findall(r'\\(?:input|include)\{([^}]+)\}',text):
        target=build/inc
        if not target.suffix:target=target.with_suffix('.tex')
        if target.exists():visit(target)
visit(build/'main.tex')
active='\n'.join(sources)
labels=re.findall(r'\\label\{([^}]+)\}',active)
refs=set(re.findall(r'\\(?:ref|pageref|autoref|eqref)\{([^}]+)\}',active))
missing=sorted(refs-set(labels)-{'LastPage'})
assert not missing,missing
log=(build/'main.log').read_text(encoding='utf-8',errors='replace')
warnings=[line for line in log.splitlines() if re.search(r'undefined|Please.*run|Overfull|Float too large|LaTeX Error|^!',line)]
reader=PdfReader(build/'main.pdf')
texts=[p.extract_text() or '' for p in reader.pages]
unresolved=[i+1 for i,t in enumerate(texts) if '??' in t]
assert not unresolved,unresolved
start=[i for i,t in enumerate(texts) if '4.8 Thiết kế cơ sở dữ liệu' in t and i>20]
assert len(start)==1,start
end=[i for i,t in enumerate(texts) if '4.9 Thiết kế giao dịch' in t and i>start[0]]
assert end,end
section_pages=list(range(start[0]+1,end[0]+2))
erd_pages=[i+1 for i,t in enumerate(texts) if 'Sơ đồ độ phân giải cao:' in t]
assert len(erd_pages)==1,erd_pages
erd=reader.pages[erd_pages[0]-1]
assert erd.rotation==270,erd.rotation
assert float(erd.mediabox.width)>float(erd.mediabox.height),erd.mediabox
links=[]
for annot in erd.get('/Annots',[]):
    action=annot.get_object().get('/A',{})
    if action.get('/URI'):links.append(str(action['/URI']))
expected='https://drive.google.com/file/d/1EYMwHiJX64vIpvHhDxKvVNqpYD4T_Qev/view'
assert expected in links,links
doc=pdfium.PdfDocument(str(build/'main.pdf'))
for offset in range(0,len(section_pages),4):
    batch=section_pages[offset:offset+4]
    canvas=Image.new('RGB',(1320,960*((len(batch)+1)//2)),'#d4d4d4')
    draw=ImageDraw.Draw(canvas)
    for j,n in enumerate(batch):
        im=doc[n-1].render(scale=1.1).to_pil().convert('RGB');im.thumbnail((642,914))
        x=j%2*660+(660-im.width)//2;y=j//2*960+28
        canvas.paste(im,(x,y));draw.text((j%2*660+12,j//2*960+8),f'PDF page {n}',fill='black')
    canvas.save(O/f'review-{offset//4+1}.png')
doc[erd_pages[0]-1].render(scale=1.7).to_pil().save(O/'erd-landscape-review.png')
report={'pages':len(reader.pages),'database_section':'4.8','section_pdf_pages':section_pages,
'erd_pdf_page':erd_pages[0],'erd_rotation':erd.rotation,'erd_links':links,
'active_source_count':len(seen),'missing_labels':missing,'unresolved_pdf_refs':unresolved,
'changed_sources':changed,'source_snapshot_mismatch':mismatch,'selected_attributes':state['attributes'],
'verified_models':state['verifiedModels'],'log_warnings':warnings}
(O/'verification-final.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False))

