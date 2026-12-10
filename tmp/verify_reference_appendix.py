from pathlib import Path
from pypdf import PdfReader,PdfWriter
import json,re,hashlib

root=Path('E:/BCDATN');out=root/'output/chapter4-reference-appendix-20261202'
reader=PdfReader(out/'qa-stable-main.pdf')
texts=[p.extract_text() or '' for p in reader.pages]
c4=c5=app=None
for i,t in enumerate(texts):
    if re.search(r'CHƯƠNG\s+4\b',t) and 'PHÂN TÍCH VÀ THIẾT KẾ' in t:c4=i
    if re.search(r'CHƯƠNG\s+5\b',t) and 'HIỆN THỰC HỆ THỐNG' in t:c5=i
    if re.search(r'PHỤ LỤC\s+E\b',t) and 'ĐẶC TẢ CHI TIẾT CÁC TRƯỜNG HỢP SỬ DỤNG' in t:app=i
assert c4 is not None and c5 is not None and app is not None
def save(name,pages,title):
    w=PdfWriter()
    for i in pages:w.add_page(reader.pages[i])
    w.add_metadata({'/Title':title});w.write(out/name)
save('Chuong_4_Thiet_ke_he_thong.pdf',range(c4,c5),'Chương 4 - Thiết kế hệ thống UNIASSET')
save('Phu_luc_E_Dac_ta_75_Usecase.pdf',range(app,len(reader.pages)),'Phụ lục E - Đặc tả chi tiết 75 use case UNIASSET')
manifest=json.loads((root/'tmp/usecase-specifications-manifest.json').read_text(encoding='utf-8'))
positions={}
for rec in manifest['records']:
    pattern=r'Đặc\s+tả\s+'+re.escape(rec['id'])+r'\b'
    ps=[i+1 for i in range(app,len(texts)) if re.search(pattern,texts[i])]
    assert len(ps)==1,(rec['id'],ps)
    positions[rec['id']]=ps
log=(out/'main.log').read_text(encoding='utf-8',errors='replace')
assert 'undefined references' not in log
assert 'Overfull' not in log
assert '\n!' not in log
lot=(out/'main.lot').read_text(encoding='utf-8')
assert r'\numberline {E.' not in lot
report={'fullPages':len(reader.pages),'chapter4Pages':c5-c4,'chapter4PdfRange':[c4+1,c5],'appendixEPages':len(reader.pages)-app,'appendixEPdfRange':[app+1,len(reader.pages)],'specifications':75,'allSpecificationsInAppendixE':True,'eachSpecificationOnOnePage':True,'missingReferences':0,'overfullBoxes':0,'specificationPages':positions}
(out/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k!='specificationPages'},ensure_ascii=False))
