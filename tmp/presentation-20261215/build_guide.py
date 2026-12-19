from pathlib import Path
import json,re,shutil,zipfile
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from pypdf import PdfReader
root=Path(r'E:\BCDATN')
tmp=root/'tmp/presentation-20261215'
out=root/'output/thuyet-trinh-UNIASSET-20-phut'
out.mkdir(parents=True,exist_ok=True)
slides=json.loads((tmp/'slides.json').read_text(encoding='utf-8'))
demo=[
('0:00–0:40','Bối cảnh và hợp đồng','Mở hồ sơ gói thầu có kết quả đã ghi nhận từ bên ngoài; chuyển sang hợp đồng và PO liên quan.'),
('0:40–2:10','Tiếp nhận và nhập kho','Mở một đợt có phần nghiệm thu đạt, chỉ rõ thực nhận/đạt/đã nhập. Nếu đã thử trước trên dữ liệu demo, xác nhận nhập phần đạt; nếu không, mở phiếu nhập mẫu để đối chiếu.'),
('2:10–3:25','Tài sản và truy nguồn','Mở tài sản từ phiếu nhập, xem mã, vị trí và hồ sơ nguồn. Chuyển tới cấp phát đã chuẩn bị; phân biệt hồ sơ có sẵn với thao tác mới.'),
('3:25–4:25','Cổng nhà cung cấp','Đổi sang tài khoản doanh nghiệp hoặc cửa sổ đã đăng nhập riêng; xem hợp đồng, PO, giao nhận và khoản đã thanh toán của công ty đó.'),
('4:25–5:00','Kết lại luồng','Quay về thiết bị hoặc sơ đồ: từ hồ sơ mua sắm đến thiết bị có mã và lịch sử. Nếu còn thời gian, mở hồ sơ đóng thiếu đã chuẩn bị, không nhập toàn bộ biểu mẫu mới.')
]
rules=[
'Khổ Canva 16:9; giữ màu xanh và trắng, vị trí logo và số trang nhất quán như bản mẫu.',
'Tiêu đề khoảng 32–40 pt; nội dung khoảng 24–28 pt. Nếu phải giảm quá nhỏ, tách slide hoặc chuyển chi tiết sang phần dự phòng.',
'Mỗi slide tập trung một ý chính. Ưu tiên sơ đồ ngắn, bảng ít cột hoặc ảnh giao diện đủ lớn; lời giải thích chi tiết đặt trong ghi chú thuyết trình.',
'Không cần lặp tám trang phân cách chương như bản mẫu 49 slide; dùng nhãn nhóm nhỏ trên các slide nội dung để giữ thời gian cho demo.',
'Chỉ đưa bảng quan hệ dữ liệu chính lên phần trình bày; ERD đầy đủ, chi tiết transaction và độ bao phủ để ở phần dự phòng.',
'Giữ thuật ngữ: nhà cung cấp (NCC), đơn đặt hàng (PO), nghiệm thu, nhập kho chính thức, tài sản cá biệt; dùng “trường hợp kiểm thử” và “kịch bản kiểm thử E2E”.',
'Không sử dụng số đo của BKEUTY cho UNIASSET: 100 người dùng đồng thời, khoảng 400 ms, điểm PageSpeed hoặc các tỷ lệ giảm thao tác trong bản mẫu đều không phải kết quả của đồ án này.',
'Đấu thầu trong bản thuyết trình chỉ là theo dõi gói thầu và ghi nhận kết quả bên ngoài. Các mô tả nộp thầu trực tuyến còn xuất hiện ở một số đoạn của báo cáo không được đưa vào slide hoặc demo.',
'Thanh toán là ghi nhận theo hợp đồng giấy. Hai tiến độ hiển thị riêng, nhưng bản hiện thực vẫn kiểm tra hoàn tất bàn giao ở mốc thanh toán cuối.',
'Mailpit là hộp thư thử nghiệm. Không mô tả thư đã tới Gmail/Outlook hoặc người nhận đã đọc nếu chưa có minh chứng.',
'Không trình bày đã hoàn thiện toàn bộ vòng đời tài sản đến thanh lý; báo mất, xử lý tài sản và mở rộng kiểm kê còn thuộc hướng phát triển.',
'Số liệu chính lấy theo bảng chi tiết Chương 7: 273/273 backend; 103/103 Vitest; 12 nhóm tích hợp; 10/10 và 1/1 E2E. Không cộng thành tổng chung hoặc trộn với mốc 106/106 và 21 dòng PASS ở phần tổng kết.'
]
assets=out/'hinh-tu-bao-cao';assets.mkdir(exist_ok=True)
source=Path(r'C:\Users\quang\OneDrive\Documents\da\HK261-DATN-036_2212019_2211850_2210986.pdf')
reader=PdfReader(str(source))
manifest=[]
for page_no in [104,106,107,109]:
 for j,obj in enumerate(reader.pages[page_no-1].images,1):
  im=obj.image
  if im.width<500 or im.height<180: continue
  name=f'bao-cao-trang-PDF-{page_no}-hinh-{j}.png'
  im.save(assets/name)
  manifest.append((name,im.width,im.height,page_no))
(assets/'nguon-anh.txt').write_text('Ảnh trích nguyên từ PDF báo cáo người dùng cung cấp; số trang trong tên là số trang PDF, không phải số trang in.\n'+''.join(f'{a} — {b}×{c} — trang PDF {d}\n' for a,b,c,d in manifest)+'\nCác ảnh là tài liệu nguồn để chọn đặt trong Canva, không chứng minh phiên bản trực tuyến đã được kiểm tra lại. Khi dùng ảnh, chọn vùng hợp đồng/PO/giao nhận theo phạm vi đã xác nhận; không giới thiệu nộp thầu trực tuyến.\n',encoding='utf-8')
def fmt(sec):
 return f'{sec//60}:{sec%60:02d}'
# Plain copy text contains only slide-facing content.
plain=[]
for slide in slides[:20]:
 plain+=['SLIDE '+str(slide['n']).zfill(2)+' — '+slide['title'].upper()]
 if slide.get('table'):
  plain+=[' | '.join(row) for row in slide['table']]
 plain+=['• '+v for v in slide.get('body',[])]
 plain+=['','']
(out/'Noi-dung-20-slide-de-dua-vao-Canva.txt').write_text('\n'.join(plain),encoding='utf-8-sig')
# Full guide with all notes and sources.
md=['# Nội dung thuyết trình UNIASSET trong 20 phút','',
'Bản soạn ngày 15/12/2026 theo báo cáo người dùng gửi. Gồm 20 slide chính và 5 slide dự phòng. Tổng thời gian dự kiến 19 phút 05 giây, trong đó demo 5 phút; còn 55 giây dự phòng.','',
'Phạm vi đấu thầu đã xác nhận: UNIASSET chỉ theo dõi gói thầu và ghi nhận kết quả thực hiện bên ngoài.','']
for slide in slides:
 md += [f"## Slide {slide['n']:02d} — {slide['title']}",'',f"Thời gian: {fmt(slide['sec'])}" if 'sec' in slide else 'Dự phòng — không tính vào 20 phút.','',
 '### Nội dung trên slide','']
 if slide.get('table'):
  rows=slide['table'];md+=['| '+' | '.join(rows[0])+' |','| '+' | '.join(['---']*len(rows[0]))+' |']+['| '+' | '.join(r)+' |' for r in rows[1:]]+['']
 md+=['- '+x for x in slide.get('body',[])]+['','**Bố cục gợi ý:** '+slide['visual'],'','**Lời trình bày gợi ý:** '+slide['notes'],'','**Căn cứ:** '+slide['source'],'']
md+=['## Kịch bản demo trong 5 phút','','| Thời gian | Điểm trình diễn | Thao tác |','| --- | --- | --- |']
md+=['| '+' | '.join(row)+' |' for row in demo]
md+=['','## Kiểm tra trước khi bảo vệ','',
'- Chuẩn bị hồ sơ cùng một chuỗi nguồn; ghi lại mã gói thầu, hợp đồng, PO, phiếu nhập và tài sản để mở nhanh.',
'- Dùng tài khoản có đúng phân công và quyền; để cổng nội bộ và cổng doanh nghiệp ở hai cửa sổ có phiên riêng.',
'- Thử lại luồng demo trên dữ liệu dành riêng cho trình diễn, tránh sửa dữ liệu đang vận hành.',
'- Mở sẵn các thẻ theo trình tự; tránh dành thời gian nhập nhiều biểu mẫu hoặc chuyển vai trò liên tục.',
'- Chuẩn bị video/ảnh dự phòng nếu mất mạng; nói rõ đang mở hồ sơ mẫu hay đang thực hiện thao tác mới.',
'- Dừng demo ở phút thứ 5 để còn trình bày hạn chế và kết luận.','',
'## Gợi ý thiết kế và các điểm cần giữ đúng','']
md+=['- '+x for x in rules]+['','## Nguồn sử dụng','',
'1. DATN Presentation (1).pdf — 49 trang, tham khảo bố cục và cách nhóm nội dung.',
'2. HK261-DATN-036_2212019_2211850_2210986.pdf — 205 trang, nguồn nội dung UNIASSET.',
'3. Xác nhận của người dùng ngày 15/12/2026 về thời gian và phạm vi đấu thầu.',
'','Tài liệu này không thay đổi nội dung báo cáo LaTeX hoặc thiết kế Canva hiện có. Các gợi ý demo là kế hoạch trình diễn, không phải kết quả kiểm thử mới.']
(out/'Huong-dan-noi-dung-thuyet-trinh-UNIASSET.md').write_text('\n'.join(md),encoding='utf-8')

doc=Document()
sec=doc.sections[0];sec.page_width=Inches(8.27);sec.page_height=Inches(11.69)
sec.top_margin=Inches(.65);sec.bottom_margin=Inches(.65);sec.left_margin=Inches(.75);sec.right_margin=Inches(.75)
sec.header_distance=Inches(.28);sec.footer_distance=Inches(.3)
for name,size in [('Normal',10.5),('Title',21),('Heading 1',14),('Heading 2',11),('Heading 3',10.5)]:
 st=doc.styles[name];st.font.name='Arial';st.font.size=Pt(size);st.font.color.rgb=RGBColor(0,0,0)
 st.paragraph_format.space_after=Pt(5)
 st.paragraph_format.line_spacing=1.08
doc.styles['Title'].font.bold=True
for name in ['Heading 1','Heading 2','Heading 3']:doc.styles[name].paragraph_format.keep_with_next=True
for name in ['List Bullet','List Number']:
 st=doc.styles[name];st.font.name='Arial';st.font.size=Pt(10.5)
 st.paragraph_format.space_after=Pt(3);st.paragraph_format.line_spacing=1.02
sec.header.paragraphs[0].text='UNIASSET  |  Nội dung thuyết trình dành cho Canva'
sec.header.paragraphs[0].runs[0].font.size=Pt(8)
fp=sec.footer.paragraphs[0];fp.alignment=WD_ALIGN_PARAGRAPH.RIGHT
fp.add_run('15/12/2026  •  ')
field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');fp._p.append(field)
for r in fp.runs:r.font.size=Pt(8)
def para(text='',bold=False,size=None):
 p=doc.add_paragraph()
 r=p.add_run(text);r.bold=bold
 if size:r.font.size=Pt(size)
 return p
def table(rows):
 t=doc.add_table(rows=1, cols=len(rows[0]));t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.autofit=False
 widths={2:[2.2,4.55],3:[1.5,1.7,3.55]}.get(len(rows[0]),[6.75/len(rows[0])]*len(rows[0]))
 for i,cell in enumerate(t.rows[0].cells):cell.text=rows[0][i]
 for row in rows[1:]:
  cells=t.add_row().cells
  for i,txt in enumerate(row):cells[i].text=txt
 for ri,row in enumerate(t.rows):
  trpr=row._tr.get_or_add_trPr();ns=OxmlElement('w:cantSplit');trpr.append(ns)
  for ci,cell in enumerate(row.cells):
   cell.width=Inches(widths[ci])
   for p in cell.paragraphs:
    p.paragraph_format.space_after=Pt(3);p.paragraph_format.space_before=Pt(2);p.paragraph_format.line_spacing=1
    for r in p.runs:r.font.size=Pt(9);r.bold=ri==0
   if ri==0:
    sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'EDEFF2');cell._tc.get_or_add_tcPr().append(sh)
  if ri==0:
   repeat=OxmlElement('w:tblHeader');trpr.append(repeat)
 return t
doc.add_paragraph('Nội dung thuyết trình UNIASSET',style='Title')
para('Bản soạn để đưa vào Canva • Thời lượng 20 phút, gồm demo',size=11)
para('Tài liệu gồm 20 slide chính, lời trình bày gợi ý, bố cục và 5 slide dự phòng. Nội dung lấy từ báo cáo PDF bạn cung cấp; mẫu BKEUTY chỉ được dùng để tham khảo cách tổ chức.')
doc.add_heading('Phân bổ thời gian',level=1)
table([['Phần trình bày','Thời gian dự kiến'],['Slide 1–6 • Bài toán, phạm vi và quy trình','4 phút'],['Slide 7–12 • Kiến trúc, dữ liệu và nghiệp vụ trọng tâm','5 phút 30 giây'],['Slide 13–16 • Tài sản, giao diện, triển khai và kiểm thử','3 phút 05 giây'],['Slide 17 • Demo','5 phút'],['Slide 18–20 • Hạn chế và kết luận','1 phút 30 giây'],['Dự phòng chuyển màn hình','55 giây'],['Tổng','20 phút']])
doc.add_heading('Phạm vi đã thống nhất',level=1)
para('UNIASSET chỉ theo dõi gói thầu và ghi nhận kết quả thực hiện bên ngoài. Không đưa chức năng nộp hồ sơ dự thầu trực tuyến vào nội dung thuyết trình hoặc demo.')
para('Thanh toán chỉ ghi nhận theo hợp đồng giấy và chứng từ thực trả. Hai tiến độ được hiển thị riêng; bản hiện thực còn điều kiện hoàn tất bàn giao cho mốc thanh toán cuối.')
doc.add_heading('Cách sử dụng tài liệu',level=1)
para('Sao chép phần “Nội dung trên slide” vào Canva. Phần “Lời trình bày” dùng trong ghi chú, không đưa nguyên văn lên slide. Sau slide 20 là phần dự phòng khi trả lời câu hỏi.')
para('Tệp TXT đi kèm chỉ chứa nội dung của 20 slide chính. Thư mục ảnh cung cấp một số ảnh giao diện trích từ chính PDF báo cáo, để bạn lựa chọn khi thiết kế.')
for idx,s in enumerate(slides):
 if idx%2==0:doc.add_page_break()
 title=f"Slide {s['n']:02d}  {s['title']}"
 doc.add_heading(title,level=1)
 para('Thời gian '+fmt(s['sec']) if 'sec' in s else 'Slide dự phòng',bold=True,size=9)
 if s.get('table'):table(s['table'])
 for x in s.get('body',[]):doc.add_paragraph(x,style='List Bullet')
 p=doc.add_paragraph();p.add_run('Bố cục gợi ý. ').bold=True;p.add_run(s['visual'])
 p=doc.add_paragraph();p.add_run('Lời trình bày. ').bold=True;p.add_run(s['notes'])
 p=para('Căn cứ: '+s['source'],size=8)
 p.paragraph_format.space_after=Pt(10)
doc.add_page_break()
doc.add_heading('Kịch bản demo trong 5 phút',level=1)
table([['Thời gian','Nội dung','Thao tác']]+[list(x) for x in demo])
doc.add_heading('Chuẩn bị trước khi trình bày',level=1)
for x in [
'Chuẩn bị các hồ sơ liên kết cùng một chuỗi nguồn; ghi lại mã gói thầu, hợp đồng, PO, phiếu nhập và tài sản.',
'Kiểm tra tài khoản đúng phân công và quyền. Mở cổng nội bộ và cổng doanh nghiệp trong hai cửa sổ có phiên đăng nhập riêng.',
'Thử lại luồng ghi trên dữ liệu demo trước buổi bảo vệ. Tránh tạo mới toàn bộ quy trình hoặc sửa dữ liệu vận hành trong lúc trình bày.',
'Mở sẵn các thẻ theo trình tự; chuẩn bị video hoặc ảnh dự phòng khi mất mạng.',
'Nói rõ hồ sơ nào có sẵn và thao tác nào thực hiện trực tiếp. Kết thúc demo sau 5 phút.'
]:doc.add_paragraph(x,style='List Bullet')
doc.add_page_break()
doc.add_heading('Thiết kế trên Canva và nguồn sử dụng',level=1)
for x in rules:doc.add_paragraph(x,style='List Bullet')
doc.add_heading('Tài liệu nguồn',level=2)
para('DATN Presentation (1).pdf — 49 trang: tham khảo bố cục và cách nhóm nội dung.',size=9)
para('HK261-DATN-036_2212019_2211850_2210986.pdf — 205 trang: nguồn nội dung, hình minh họa và số liệu của UNIASSET.',size=9)
para('Xác nhận ngày 15/12/2026: thời lượng 20 phút gồm demo; đấu thầu chỉ theo dõi và ghi nhận kết quả bên ngoài.',size=9)
para('Bộ tài liệu này không sửa báo cáo LaTeX hoặc thiết kế Canva hiện có; kịch bản demo là đề xuất, chưa phải kết quả chạy thử mới.',size=9)
doc.save(out/'Noi-dung-thuyet-trinh-UNIASSET-20-phut.docx')
print('OUTPUT',out)
print('ASSETS',manifest)
print('MAIN SLIDES',len([s for s in slides if 'sec' in s]),'BACKUP',len([s for s in slides if 'sec' not in s]))
print('TOTAL SECONDS',sum(s.get('sec',0) for s in slides))

