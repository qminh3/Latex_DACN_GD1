from pathlib import Path
import re,json,hashlib
from collections import Counter
from pypdf import PdfReader
import pypdfium2 as pdfium
from PIL import Image,ImageDraw
R=Path('E:/BCDATN');O=R/'output/chapter5-be-fe-20261213'
state=json.loads((O/'state.json').read_text(encoding='utf-8'));build=Path(state['build']);B=Path(state['backup'])
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
before=json.loads((B/'hashes.json').read_text(encoding='utf-8'))
changed=[k for k,v in before.items() if h(R/k)!=v]
allowed=[state['modified_source']]+state.get('reference_repairs',[])
assert set(changed)=={str(Path(x)) for x in allowed},changed
for repair in state.get('reference_repairs',[]):
    before_text=(B/repair).read_text(encoding='utf-8-sig')
    after_text=(R/repair).read_text(encoding='utf-8-sig')
    if repair.endswith('chuong_4.tex'):
        line=r'Hình~\ref{fig:ch4-contract-screen} minh họa cách bố trí thông tin trên trang hợp đồng ở mức thiết kế giao diện.'
        assert before_text.replace(line,'% '+line,1)==after_text
    else:
        expected=before_text.replace(r'\ref{tab:ch4-module-database}',r'\ref{tab:ch4-module-database-initial}',1).replace(r'\label{tab:ch4-module-database}',r'\label{tab:ch4-module-database-initial}',1)
        assert expected==after_text
snapshot=json.loads((build/'source-hashes.json').read_text(encoding='utf-8'))
assert all(h(R/k)==v and h(build/k)==v for k,v in snapshot.items())
old=(B/state['modified_source']).read_text(encoding='utf-8-sig')
new=(R/state['modified_source']).read_text(encoding='utf-8-sig')
marker=state['business_tail_marker']
assert old[old.index(marker):]==new[new.index(marker):]
audit=json.loads((O/'code-source-audit.json').read_text(encoding='utf-8'))
for repo,hashes in audit['source_hashes'].items():
    for name,value in hashes.items():assert h(Path(audit['roots'][repo])/name)==value,(repo,name)
seen=set();chunks=[]
def visit(p):
    p=p.resolve()
    if p in seen:return
    seen.add(p);s=p.read_text(encoding='utf-8-sig')
    # Verbatim content is excluded from label/reference discovery.
    s=re.sub(r'\\begin\{Verbatim\}.*?\\end\{Verbatim\}','',s,flags=re.S)
    s=re.sub(r'(?<!\\)%[^\n]*','',s)
    chunks.append(s)
    for inc in re.findall(r'\\(?:input|include)\{([^}]+)\}',s):
        q=build/inc
        if not q.suffix:q=q.with_suffix('.tex')
        if q.exists():visit(q)
visit(build/'main.tex')
active='\n'.join(chunks)
labels=re.findall(r'\\label\{([^}]+)\}',active)
refs=set(re.findall(r'\\(?:ref|pageref|autoref|eqref)\{([^}]+)\}',active))
missing=sorted(refs-set(labels)-{'LastPage'})
dupes=[k for k,v in Counter(labels).items() if v>1]
assert not missing,missing
assert not dupes,dupes
reader=PdfReader(build/'main.pdf');texts=[p.extract_text() or '' for p in reader.pages]
assert not any('??' in t for t in texts)
start=[i for i,t in enumerate(texts) if 'Công nghệ và tổ chức hiện thực' in t and i>50]
backend=[i for i,t in enumerate(texts) if '5.2 Hiện thực phía máy chủ' in t and i>50]
frontend=[i for i,t in enumerate(texts) if '5.3 Hiện thực phía giao diện' in t and i>50]
end=[i for i,t in enumerate(texts) if '5.4 Tài khoản, phiên và cổng doanh nghiệp' in t and i>50]
assert len(start)==len(backend)==len(frontend)==len(end)==1,(start,backend,frontend,end)
pages=list(range(start[0]+1,end[0]+2))
# Confirm new code listings and documented behavior are present in the PDF.
alltext='\n'.join(texts[start[0]:end[0]+1])
for term in ['Đoạn mã 1','Đoạn mã 2','Đoạn mã 3','internalList','TanStack Router','HTTP 200','localStorage']:
    assert term in alltext,term
doc=pdfium.PdfDocument(str(build/'main.pdf'))
for offset in range(0,len(pages),4):
    batch=pages[offset:offset+4];canvas=Image.new('RGB',(1320,960*((len(batch)+1)//2)),'#ddd');draw=ImageDraw.Draw(canvas)
    for j,n in enumerate(batch):
        im=doc[n-1].render(scale=1.15).to_pil().convert('RGB');im.thumbnail((640,914))
        canvas.paste(im,(j%2*660+(660-im.width)//2,j//2*960+28));draw.text((j%2*660+12,j//2*960+8),f'PDF page {n}',fill='black')
    canvas.save(O/f'review-{offset//4+1}.png')
log=(build/'main.log').read_text(encoding='utf-8',errors='replace')
warnings=[x for x in log.splitlines() if re.search(r'undefined|Please.*run|Overfull|Float too large|Missing character|LaTeX Error|^!',x)]
report={'pages':len(texts),'new_content_pdf_pages':pages,'backend_starts_pdf_page':backend[0]+1,'frontend_starts_pdf_page':frontend[0]+1,'business_content_unchanged':True,'reviewed_source_files':state['source_files_reviewed'],'verified_code_snippets':3,'modified_sources':changed,'missing_labels':missing,'duplicate_labels':dupes,'warnings':warnings}
(O/'verification-final.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False))

