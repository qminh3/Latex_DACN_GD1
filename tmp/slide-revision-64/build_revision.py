from pathlib import Path
import json,re
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
root=Path(r'E:\BCDATN')
tmp=root/'tmp/slide-revision-64'
slides=json.loads((tmp/'revision.json').read_text(encoding='utf-8'))
out=root/'output/noi-dung-sua-slide-64-trang';out.mkdir(parents=True,exist_ok=True)
main=[1,2,4,8,12,19,24,27,32,33,34,39,40,46,48,54,56,61,62,64]
secs=[20,15,50,40,35,45,50,40,55,50,50,65,40,35,40,300,75,45,60,15]
assert len(slides)==64 and sum(secs)==1125
parts=[(3,10,'1. Tổng quan đề tài'),(11,17,'2. Khảo sát hệ thống liên quan'),(18,25,'3. Phân tích yêu cầu'),(26,30,'4. Công nghệ sử dụng'),(31,34,'5. Thiết kế hệ thống'),(35,54,'6. Hiện thực và demo'),(55,59,'7. Đánh giá hệ thống'),(60,64,'8. Lợi ích thực tế & tổng kết')]
def part(n):
 if n==1:return 'Bìa'
 if n==2:return 'Mục lục'
 return next(t for a,b,t in parts if a<=n<=b)
def source(n):
 if n<=10:return 'Bìa; Chương 1 và mục 3.2 của báo cáo.'
 if n<=17:return 'Mục 3.3–3.4 của báo cáo.'
 if n<=25:return 'Mục 3.5–3.10 và 5.3.4–5.3.5 của báo cáo.'
 if n<=30:return 'Chương 2 và mục 5.1–5.2 của báo cáo.'
 if n<=34:return 'Mục 4.3–4.8 của báo cáo.'
 if n<=54:return 'Chương 5–6; phạm vi đấu thầu theo xác nhận của nhóm.'
 if n<=59:return 'Chương 7; dùng bộ minh chứng có bảng chi tiết.'
 return 'Chương 8 và danh mục tài liệu tham khảo trong báo cáo.'
for s in slides:s['part']=part(s['page']);s['source']=source(s['page'])
# Copy-ready text: separate reusable slide text from implementation instructions.
txt=['NỘI DUNG THAY THẾ CHO 64 TRANG SLIDE UNIASSET','',
'Số trang là thứ tự trang PDF nguồn, không phải số in ở góc slide. Chỉ sao chép tiêu đề, gạch đầu dòng và bảng. Hướng dẫn thay ảnh nằm trong tệp Word đi kèm.','']
for s in slides:
 txt += [f"TRANG PDF {s['page']:02d} — {s['title'].upper()}",f"PHẦN: {s['part']}"]
 if s.get('table'):txt+=[' | '.join(row) for row in s['table']]
 txt+=['• '+v for v in s['body']]+['','']
(out/'Noi-dung-thay-the-tung-trang-UNIASSET.txt').write_text('\n'.join(txt),encoding='utf-8-sig')
md=['# Nội dung sửa theo từng trang slide UNIASSET','','Dùng cho PDF 64 trang người dùng gửi. Trang trong tài liệu là thứ tự trang PDF, không phải số hiển thị ở góc slide. Giữ màu sắc và phong cách; thay chữ, ảnh và bảng theo hướng dẫn.','',
'Phạm vi đã xác nhận: UNIASSET theo dõi gói thầu và ghi nhận kết quả thực hiện bên ngoài; thanh toán chỉ ghi nhận theo hợp đồng giấy.','',
'## Thứ tự tám phần','','| Phần | Trang PDF sau sửa |','| --- | --- |']+['| '+t+' | '+str(a)+'–'+str(b)+' |' for a,b,t in parts]+['',
'## Gợi ý lựa chọn cho 20 phút','',
'Các trang chính: '+', '.join(map(str,main))+'. Thời gian dự kiến 18 phút 45 giây, gồm demo 5 phút; dự phòng 1 phút 15 giây. Các trang khác dùng giải thích hoặc dự phòng, không phải trình bày cả 64 trang.','']
for s in slides:
 md += [f"## Trang PDF {s['page']:02d} — {s['title']}",'',
 '**Phần:** '+s['part'],'','**Cách sửa:** '+s['action'],'','### Nội dung đưa vào Canva','']
 if s.get('table'):
  rows=s['table'];md+=['| '+' | '.join(rows[0])+' |','| '+' | '.join(['---']*len(rows[0]))+' |']+['| '+' | '.join(row)+' |' for row in rows[1:]]+['']
 md+=['- '+v for v in s['body']]+['','**Ảnh và bố cục:** '+s['note'],'','**Căn cứ:** '+s['source'],'']
(out/'Ban-sua-chi-tiet-64-trang-UNIASSET.md').write_text('\n'.join(md),encoding='utf-8')
# DOCX guide.
d=Document();sec=d.sections[0]
sec.page_width=Inches(8.27);sec.page_height=Inches(11.69)
sec.left_margin=sec.right_margin=Inches(.72);sec.top_margin=sec.bottom_margin=Inches(.65)
sec.header_distance=sec.footer_distance=Inches(.28)
for name,size in [('Normal',10.5),('Title',20),('Heading 1',13),('Heading 2',11)]:
 st=d.styles[name];st.font.name='Arial';st.font.size=Pt(size);st.font.color.rgb=RGBColor(0,0,0)
 st.paragraph_format.line_spacing=1.05;st.paragraph_format.space_after=Pt(5)
 if name!='Normal':st.font.bold=True;st.paragraph_format.keep_with_next=True
for name in ['List Bullet','List Number']:
 st=d.styles[name];st.font.name='Arial';st.font.size=Pt(10.5)
 st.paragraph_format.space_after=Pt(3);st.paragraph_format.line_spacing=1.0
for st in d.styles:
 for e in list(st.element.iter(qn('w:pBdr'))):e.getparent().remove(e)
h=sec.header.paragraphs[0];h.text='UNIASSET  |  Nội dung sửa theo 64 trang PDF';h.runs[0].font.size=Pt(8)
f=sec.footer.paragraphs[0];f.alignment=WD_ALIGN_PARAGRAPH.RIGHT
f.add_run('Nội dung để cập nhật Canva  •  ').font.size=Pt(8)
field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');f._p.append(field)
def p(text='',bold=False,size=None):
 q=d.add_paragraph();r=q.add_run(text);r.bold=bold
 if size:r.font.size=Pt(size)
 return q
def tbl(rows,small=False):
 n=len(rows[0]);t=d.add_table(rows=1,cols=n);t.autofit=False;t.alignment=WD_TABLE_ALIGNMENT.CENTER
 widths={2:[2.25,4.58],3:[1.68,1.8,3.35],4:[2.65,1.4,1.4,1.38]}.get(n,[6.83/n]*n)
 for j,v in enumerate(rows[0]):t.rows[0].cells[j].text=v
 for row in rows[1:]:
  cells=t.add_row().cells
  for j,v in enumerate(row):cells[j].text=v
 for ri,row in enumerate(t.rows):
  tr=row._tr.get_or_add_trPr();ns=OxmlElement('w:cantSplit');tr.append(ns)
  if ri==0:
   repeat=OxmlElement('w:tblHeader');tr.append(repeat)
  for ci,c in enumerate(row.cells):
   c.width=Inches(widths[ci])
   if ri==0:
    sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'EDF0F3');c._tc.get_or_add_tcPr().append(sh)
   for q in c.paragraphs:
    q.paragraph_format.space_before=Pt(2);q.paragraph_format.space_after=Pt(3);q.paragraph_format.line_spacing=1.0
    for r in q.runs:r.font.size=Pt(9 if small else 9.5);r.bold=ri==0
 return t
d.add_paragraph('Nội dung sửa slide UNIASSET',style='Title')
p('Bản thay thế theo từng trang của PDF 64 trang',bold=True,size=11)
p('Tài liệu cung cấp phần chữ để đưa vào Canva, bám theo báo cáo đồ án và tám phần bạn đã chọn. Số trang bên dưới là thứ tự trang trong PDF; bản slide hiện có số ở góc chưa khớp hoàn toàn với thứ tự này.')
d.add_heading('Phạm vi nội dung',level=1)
p('UNIASSET chỉ theo dõi gói thầu và ghi nhận kết quả thực hiện bên ngoài. Hệ thống ghi lịch và khoản thực trả theo hợp đồng giấy; không thực hiện chuyển tiền. Bản hiện thực vẫn kiểm tra hoàn tất bàn giao ở mốc thanh toán cuối.')
p('Giữ phong cách xanh–trắng của bản hiện tại. Các trang công nghệ và thiết kế được sắp lại đúng mục lục; phần ảnh giao diện được chọn lọc để bổ sung đánh giá và kết luận còn thiếu.')
d.add_heading('Cấu trúc sau khi sửa',level=1)
tbl([['Phần','Vị trí trong PDF']]+[[t,f'Trang {a}–{b}'] for a,b,t in parts])
d.add_heading('Cách áp dụng',level=1)
for v in ['Tìm đúng số trang PDF và tiêu đề tương ứng.','Sao chép gạch đầu dòng hoặc bảng vào vùng nội dung của Canva. Không đưa phần hướng dẫn và căn cứ lên slide.','Với trang ghi cần thay ảnh, chọn ảnh đúng bản hiện thực; đưa ảnh cũ sang dự phòng nếu cần giữ.','Sau khi chọn các trang trình bày, cập nhật số trang tự động trên Canva và kiểm tra lại cỡ chữ.']:
 d.add_paragraph(v,style='List Number')
d.add_page_break()
d.add_heading('Các điểm đã được điều chỉnh',level=1)
checks=[
('Số liệu chưa có căn cứ','Bỏ 75%, 7–15 ngày, số 630K và ước tính tổng giá trị tài sản.'),
('So sánh sản phẩm','Bỏ khẳng định thiếu chức năng, chi phí 500 triệu–2 tỷ và đánh giá vượt trội chưa được kiểm chứng.'),
('Phạm vi nghiệp vụ','Bỏ đấu thầu trực tuyến, ký hợp đồng điện tử, kế toán chuyên sâu và thanh lý như kết quả đã hoàn thành.'),
('Kiến trúc và frontend','Thống nhất Modular Monolith và TanStack Router; tách công nghệ khỏi thiết kế.'),
('Nguồn vốn','Theo mô tả nguồn kinh phí trong bản hiện thực mới, không giữ cam kết trừ ngân sách thời gian thực theo năm/quý.'),
('Kết quả kiểm thử','Dùng 273/273 backend, 103/103 Vitest, 12 nhóm tích hợp, 10/10 và 1/1 E2E theo bảng chi tiết.'),
('Ảnh và thời điểm','Thay các ảnh không còn khớp nội dung; đổi trang kế hoạch/tiến độ thành kết quả hiện thực và vận hành.')
]
tbl([['Nội dung','Cách chỉnh']]+[[a,b] for a,b in checks])
d.add_heading('Chọn nội dung để trình bày trong 20 phút',level=1)
p('Nên dùng 20 trang chính: '+', '.join(map(str,main))+'. Thời gian dự kiến 18 phút 45 giây, gồm demo 5 phút; còn 1 phút 15 giây dự phòng. Các trang còn lại phục vụ giải thích hoặc trả lời câu hỏi.')
p('Không trình bày lần lượt toàn bộ 64 trang trong 20 phút. Trang phân cách có thể lướt nhanh; không cần tạo thêm tám trang phân cách ngoài bộ này.')
p('Trong demo, mở cùng một chuỗi hồ sơ đã chuẩn bị. Phân biệt dữ liệu có sẵn với thao tác trực tiếp; chỉ thực hiện nhập kho nếu đã thử trước trên dữ liệu dành cho demo.')
d.add_heading('Nguồn đối chiếu',level=1)
p('PDF slide: Bản sao của Đồ án tốt nghiệp hk261.pdf — 64 trang. Báo cáo: HK261-DATN-036_2212019_2211850_2210986.pdf — 205 trang. Mẫu BKEUTY chỉ dùng tham khảo cách tổ chức, không dùng số đo của mẫu cho UNIASSET.',size=9)
p('Bộ nội dung này không thay đổi trực tiếp thiết kế Canva hoặc các tệp báo cáo nguồn.',size=9)
for i,s in enumerate(slides):
 if i%2==0:d.add_page_break()
 d.add_heading(f"Trang PDF {s['page']:02d}  {s['title']}",level=1)
 p(s['part']+'  |  '+s['action'],bold=True,size=9)
 if s.get('table'):tbl(s['table'],small=True)
 for v in s['body']:d.add_paragraph(v,style='List Bullet')
 q=d.add_paragraph();q.add_run('Ảnh và bố cục. ').bold=True;q.add_run(s['note'])
 q=p('Căn cứ: '+s['source'],size=8);q.paragraph_format.space_after=Pt(10)
d.save(out/'Noi-dung-sua-64-trang-UNIASSET.docx')
print('Output:',out)
print('Pages covered:',len(slides),'Tables:',len(d.tables))
print('Main presentation time:',sum(secs),'seconds; demo',secs[main.index(54)],'seconds')

