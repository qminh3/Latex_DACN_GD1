from pathlib import Path
import re,json,hashlib
from collections import Counter
from pypdf import PdfReader
import pypdfium2 as pdfium
from PIL import Image,ImageDraw
R=Path('E:/BCDATN');O=R/'output/scenario-terminology-style-20261213'
state=json.loads((O/'state.json').read_text(encoding='utf-8'))
build=Path(state['build']);B=Path(state['backup'])
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
before=json.loads((B/'hashes.json').read_text(encoding='utf-8'))
changed=[k for k,v in before.items() if h(R/k)!=v]
assert set(changed)==set(state['changed_sources']),changed
snapshot=json.loads((build/'source-hashes.json').read_text(encoding='utf-8'))
assert all(h(R/k)==v and h(build/k)==v for k,v in snapshot.items())
protected=re.compile(state['protected_code_pattern'])
for name in state['changed_sources']:
    old=(B/name).read_text(encoding='utf-8-sig');new=(R/name).read_text(encoding='utf-8-sig')
    assert protected.findall(old)==protected.findall(new),name
    assert re.findall(r'\\label\{[^}]+\}',old)==re.findall(r'\\label\{[^}]+\}',new),name
    assert re.findall(r'\\cite\{[^}]+\}',old)==re.findall(r'\\cite\{[^}]+\}',new),name
    if name in state['scenario_replacements']:
        assert re.sub(r'\bUC-0([1-8])\b',r'KB-0\1',old)==new,name
c4old=(B/'Components/main/chuong_4.tex').read_text(encoding='utf-8-sig')
c4new=(R/'Components/main/chuong_4.tex').read_text(encoding='utf-8-sig')
marker=r'\section{Thiết kế giao dịch và xử lý lỗi}'
assert c4old[:c4old.index(marker)]==c4new[:c4new.index(marker)]
seen=set();active=[]
def visit(p):
    p=p.resolve()
    if p in seen:return
    seen.add(p);s=p.read_text(encoding='utf-8-sig');s=re.sub(r'(?<!\\)%[^\n]*','',s);active.append(s)
    for inc in re.findall(r'\\(?:input|include)\{([^}]+)\}',s):
        q=build/inc
        if not q.suffix:q=q.with_suffix('.tex')
        if q.exists():visit(q)
visit(build/'main.tex')
s='\n'.join(active)
assert not re.search(r'\bUC-0[1-8]\b',s)
labels=re.findall(r'\\label\{([^}]+)\}',s)
refs=set(re.findall(r'\\(?:ref|pageref|autoref|eqref)\{([^}]+)\}',s))
missing=sorted(refs-set(labels)-{'LastPage'})
assert not missing,missing
duplicates=[k for k,v in Counter(labels).items() if v>1]
assert not duplicates,duplicates
reader=PdfReader(build/'main.pdf');texts=[p.extract_text() or '' for p in reader.pages]
assert not any('??' in t for t in texts)
terms=['Cơ sở lý thuyết của đề tài tập trung','Mô hình phân lớp giúp phân định','Tiểu kết chương 2','Kiểm soát phiên bản và ngăn ghi nhận trùng','Làm mới phiên đăng nhập','Lựa chọn thiết kế và giới hạn áp dụng','Tám kịch bản KB-01','Các KB-01']
found={}
pages=set()
for term in terms:
    hits=[i+1 for i,t in enumerate(texts) if term in t and i>10]
    found[term]=hits;pages.update(hits)
# Include representative appendix tables with corrected references.
for i,t in enumerate(texts):
    if i>110 and ('quy trình tổng hợp KB-01' in t or 'mốc nhập chính thức trong KB-05' in t or 'nhánh đủ hàng của KB-06' in t):
        pages.add(i+1)
erd=[i+1 for i,p in enumerate(reader.pages) if p.rotation]
baseline=PdfReader(B/'main.pdf')
baseline_erd=[p for p in baseline.pages if p.rotation]
assert len(erd)==len(baseline_erd)==1
ep=reader.pages[erd[0]-1]
assert ep.rotation==baseline_erd[0].rotation
assert ep.mediabox==baseline_erd[0].mediabox
pages=sorted(pages);doc=pdfium.PdfDocument(str(build/'main.pdf'))
for start in range(0,len(pages),4):
    batch=pages[start:start+4];canvas=Image.new('RGB',(1320,960*((len(batch)+1)//2)),'#ddd')
    draw=ImageDraw.Draw(canvas)
    for j,n in enumerate(batch):
        im=doc[n-1].render(scale=1.1).to_pil().convert('RGB');im.thumbnail((640,914))
        canvas.paste(im,(j%2*660+(660-im.width)//2,j//2*960+28))
        draw.text((j%2*660+12,j//2*960+8),f'PDF page {n}',fill='black')
    canvas.save(O/f'review-{start//4+1}.png')
log=(build/'main.log').read_text(encoding='utf-8',errors='replace')
warnings=[x for x in log.splitlines() if re.search(r'undefined|Please.*run|Overfull|Float too large|LaTeX Error|^!',x)]
report={'pages':len(texts),'scenario_replacements':state['total_replacements'],'protected_codes_unchanged':True,'chapter4_prefix_unchanged':True,'changed_sources':changed,'missing_labels':missing,'duplicate_labels':duplicates,'review_pages':pages,'term_pages':found,'erd_page':erd[0],'erd_rotation':ep.rotation,'warnings':warnings}
(O/'verification-final.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False))

