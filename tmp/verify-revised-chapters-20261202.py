from pathlib import Path
from collections import Counter
from pypdf import PdfReader, PdfWriter
import hashlib, json, re, shutil

root = Path('E:/BCDATN')
out = root / 'output/pdf/ch3-ch4-revised-20261202'
backup = root / 'backups/plain-language-ch3-ch4-20261202-182502'
r = PdfReader(root / 'main.pdf')
texts = [p.extract_text() or '' for p in r.pages]
starts = {n: next(i for i,t in enumerate(texts) if 'CHƯƠNG '+str(n) in t) for n in (3,4,5)}
app_start = next(i for i,t in enumerate(texts) if 'PHỤ LỤC E' in t)
w = PdfWriter()
for p in r.pages[starts[3]:starts[5]]:
    w.add_page(p)
with (out/'Chuong_3_va_4_da_chinh.pdf').open('wb') as f:
    w.write(f)
shutil.copy2(root/'main.pdf',out/'main.pdf')
sources = json.loads((root/'tmp/plain-language-ch3-ch4-change-log.json').read_text(encoding='utf-8'))['files']
source_text = '\n'.join((root/p).read_text(encoding='utf-8-sig') for p in sources)
labels = re.findall(r'\\label\{([^}]+)\}',source_text)
assert not [k for k,n in Counter(labels).items() if n>1]
detail_files = list((root/'Components/main/usecase_specs').glob('*.tex'))
detail_count = sum(p.read_text(encoding='utf-8-sig').count('\\captionof{table}') for p in detail_files)
assert detail_count == 75
spec_ids = re.findall(r'\\captionof\{table\}\{Đặc tả (UC-[^:]+):', '\n'.join(p.read_text(encoding='utf-8-sig') for p in detail_files))
spec_pages = {code:[i+1 for i,t in enumerate(texts) if 'Đặc tả '+code+':' in t] for code in spec_ids}
assert all(len(pages)==1 and pages[0]>=app_start+1 for pages in spec_pages.values()),spec_pages
log = (root/'main.log').read_text(encoding='utf-8',errors='replace')
checks = {'missing_references':len(re.findall(r'Reference .* undefined',log)),
          'undefined_citations':len(re.findall(r'Citation .* undefined',log)),
          'duplicate_label_warnings':len(re.findall('multiply defined',log)),
          'overfull_boxes':len(re.findall('Overfull',log)),
          'missing_glyphs':len(re.findall('Missing character',log))}
assert not any(checks.values()), checks
old4 = (backup/'Components/main/chuong_4.tex').read_text(encoding='utf-8-sig')
new4 = (root/'Components/main/chuong_4.tex').read_text(encoding='utf-8-sig')
opening = r'\section{Kiến trúc tổng thể}'
assert old4.split(opening)[0] == new4.split(opening)[0]
for pat in (r'\\includegraphics(?:\[[^]]*\])?\{[^}]+\}', r'\\input\{[^}]+\}'):
    assert re.findall(pat,old4)==re.findall(pat,new4)
assert (backup/'main.tex').read_bytes()==(root/'main.tex').read_bytes()
report = {'full_pdf_pages':len(r.pages),'chapter3_pdf_range':[starts[3]+1,starts[4]],
          'chapter4_pdf_range':[starts[4]+1,starts[5]],'chapter3_pages':starts[4]-starts[3],
          'chapter4_pages':starts[5]-starts[4], 'combined_pages':starts[5]-starts[3],
          'usecase_specifications':detail_count,'all_specifications_in_appendix_E':True,
          'chapter4_user_opening_preserved':True,'all_diagrams_and_inputs_preserved':True,
          'main_structure_unchanged':True,'backup':str(backup),**checks,
          'remaining_typesetting_messages':[l for l in log.splitlines() if 'ignored error:' in l or 'Package csquotes Warning:' in l],
          'source_hashes':{p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in sources},
          'specification_pages':spec_pages}
(out/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
(out/'changes.txt').write_text('Đã chỉnh cách diễn đạt Chương 3 và Chương 4.\n'
    'Bỏ phần hiện trạng bị lặp; thống nhất quy trình phê duyệt; giữ tám kịch bản nghiệp vụ.\n'
    'Giữ nguyên phần mở đầu và định hướng thiết kế Chương 4 do người dùng chỉnh.\n'
    'Giữ các sơ đồ, 75 đặc tả use case và cấu trúc báo cáo.\n'
    'Các thay đổi chỉ áp dụng cho nội dung báo cáo và các tệp được tạo khi biên dịch.\n'
    'Bản trước khi sửa: '+str(backup)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k not in ('specification_pages','source_hashes','remaining_typesetting_messages')},ensure_ascii=False))
