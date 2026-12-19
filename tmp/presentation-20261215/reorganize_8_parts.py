from pathlib import Path
import json,copy,re,shutil
root=Path(r'E:\BCDATN')
prior=root/'tmp/presentation-20261215'
tmp=root/'tmp/presentation-8-phan';tmp.mkdir(exist_ok=True)
old=json.loads((prior/'slides.json').read_text(encoding='utf-8'))
by={s['n']:s for s in old}
parts=['Tổng quan đề tài','Khảo sát hệ thống liên quan','Phân tích yêu cầu','Công nghệ sử dụng','Thiết kế hệ thống','Hiện thực và demo','Đánh giá hệ thống','Lợi ích thực tế & tổng kết']
agenda={'title':'Nội dung trình bày','body':[f'{i+1}. {v}' for i,v in enumerate(parts)],'visual':'Dùng chính bố cục bạn gửi: hai cột, mỗi cột bốn mục. Các slide nội dung sau đó ghi nhãn phần tương ứng.','notes':'Bài trình bày gồm tám phần theo mục lục. Nhóm đi từ bài toán và yêu cầu đến thiết kế, hiện thực và demo; cuối cùng trình bày kết quả đánh giá, lợi ích và hướng hoàn thiện.','source':'Cấu trúc do người dùng cung cấp trong ảnh mục lục.'}
nfr={'title':'Yêu cầu phi chức năng','body':['Kiểm soát quyền theo vai trò và phạm vi dữ liệu.','Giữ nhất quán số lượng và liên kết nguồn khi cập nhật hồ sơ.','Hạn chế tạo trùng khi người dùng gửi lại yêu cầu.','Giao diện thể hiện trạng thái và công việc tiếp theo.','Tổ chức mã theo mô-đun để thuận tiện bảo trì.'],'visual':'Trình bày 4–5 tiêu chí ngắn. Không đưa số đo độ trễ hoặc tải chưa được kiểm chứng vào slide yêu cầu.','notes':'Ngoài chức năng, nhóm chú trọng quyền thao tác, tính chính xác của dữ liệu và khả năng theo dõi trạng thái. Mức độ đáp ứng được đối chiếu với kiểm thử ở phần bảy; các yêu cầu về tải và phục hồi vẫn cần đo bổ sung.','source':'Mục 3.10; mục 7.7 và 8.4.'}
implementation={'title':'Hiện thực backend và frontend','table':[['Thành phần','Nội dung hiện thực'],['Backend theo mô-đun','Tài khoản, danh mục, nhà cung cấp, kế hoạch, hợp đồng, PO và tài sản'],['Ghi nhận kết quả bên ngoài','Theo dõi gói thầu; phê duyệt kết quả và tạo hợp đồng nháp'],['Tầng dữ liệu','PostgreSQL, Sequelize; GenDB sinh model theo Database-first'],['Frontend','Hai cổng; biểu mẫu, danh sách và thao tác theo quyền']],'body':['Phiếu nhập, tài sản và liên kết nguồn được lưu cùng transaction.'],'visual':'Bảng hai cột; bên trái có nhãn BE / FE. Không chèn đoạn code dài; minh họa bằng luồng API và giao diện.','notes':'Backend được tổ chức theo các nhóm nghiệp vụ và kiểm tra quyền trước khi xử lý. Frontend cung cấp hai cổng sử dụng chung API. Phần đấu thầu chỉ ghi nhận thông tin và kết quả bên ngoài; sau khi được duyệt, hệ thống tạo hợp đồng nháp để tiếp tục mua sắm.','source':'Mục 5.1–5.3; phạm vi đấu thầu đã xác nhận.'}
benefits={'title':'Lợi ích và hướng hoàn thiện','table':[['Lợi ích trong phạm vi đồ án','Nội dung cần hoàn thiện'],['Tập trung và liên kết hồ sơ mua sắm','Kiểm thử tạo mới toàn chuỗi với nhiều vai trò'],['Truy nguồn và lịch sử từng thiết bị','Mở rộng kiểm kê và xử lý tài sản'],['Theo dõi trạng thái và công việc theo quyền','Đo hiệu năng, kiểm tra đồng thời và phục hồi']],'body':['Đã có bản trình diễn và minh chứng kiểm thử theo phạm vi.','Chưa có số đo định lượng mức giảm thời gian hoặc sai sót.'],'visual':'Dùng bảng hai cột để nối lợi ích với hướng hoàn thiện. Giữ lợi ích ở mức chức năng thực hiện được; tránh gán tỷ lệ cải thiện chưa đo.','notes':'Lợi ích thể hiện qua khả năng nối hồ sơ, tra cứu lịch sử và phân công công việc. Đây là kết quả hiện thực trong phạm vi đồ án. Để đánh giá hiệu quả vận hành, nhóm cần thử toàn quy trình, đo thời gian xử lý và kiểm tra phục hồi dữ liệu.','source':'Mục 8.1, 8.4–8.5; phần giới hạn ở Chương 7.'}
closing={'title':'Tổng kết','body':['UNIASSET liên kết hồ sơ mua sắm với từng tài sản.','Hai cổng hỗ trợ nhà trường và nhà cung cấp theo quyền.','Hướng tiếp theo: mở rộng kiểm chứng và hoàn thiện vận hành.','Nhóm xin cảm ơn và lắng nghe câu hỏi.'],'visual':'Giữ tên UNIASSET và hai địa chỉ uniasset.info.vn / supplier.uniasset.info.vn ở cuối slide.','notes':'Nhóm đã xây dựng hệ thống kết nối quy trình mua sắm với quản lý thiết bị cá biệt. Các bước tiếp theo tập trung vào kiểm chứng toàn quy trình và khả năng vận hành. Nhóm xin cảm ơn quý thầy cô và mong nhận được câu hỏi, góp ý.','source':'Mục 8.5; mục 6.2.'}
mapping=[by[1],agenda,by[2],by[3],by[4],by[5],by[6],nfr,by[8],by[7],by[9],by[10],by[12],implementation,by[14],by[15],by[17],by[16],benefits,closing]
durations=[20,15,50,40,35,45,50,35,40,55,50,50,65,45,40,35,300,75,70,25]
partnums=[None,None,1,1,2,3,3,3,4,5,5,5,5,6,6,6,6,7,8,8]
slides=[]
for i,(src,dur,part) in enumerate(zip(mapping,durations,partnums),1):
 s=copy.deepcopy(src);s.update(n=i,sec=dur)
 s['part']=f'{part}. {parts[part-1]}' if part else ('Mở đầu' if i==1 else 'Mục lục')
 slides.append(s)
for src in old[20:]+[by[11]]:
 s=copy.deepcopy(src);s['n']=len(slides)+1;s.pop('sec',None)
 s['part']='Dự phòng';slides.append(s)
# Define abbreviations at the first functional overview.
slides[5]['table'][2]=['Cán bộ quản lý tài sản (QLTS)','Kế hoạch, hợp đồng, đơn đặt hàng (PO), tiếp nhận và tài sản']
assert sum(s.get('sec',0) for s in slides)==1140
(tmp/'slides.json').write_text(json.dumps(slides,ensure_ascii=False,indent=2),encoding='utf-8')
builder=(prior/'build_guide.py').read_text(encoding='utf-8')
builder=builder.replace("tmp=root/'tmp/presentation-20261215'","tmp=root/'tmp/presentation-8-phan'")
builder=builder.replace("out=root/'output/thuyet-trinh-UNIASSET-20-phut'","out=root/'output/thuyet-trinh-UNIASSET-8-phan'")
builder=builder.replace('20 slide chính và 5 slide dự phòng','20 slide chính và 6 slide dự phòng')
builder=builder.replace('20 slide chính, lời trình bày gợi ý, bố cục và 5 slide dự phòng','20 slide chính theo 8 phần trong mục lục, lời trình bày gợi ý, bố cục và 6 slide dự phòng')
builder=builder.replace('Tổng thời gian dự kiến 19 phút 05 giây','Tổng thời gian dự kiến 19 phút')
builder=builder.replace('còn 55 giây dự phòng','còn 1 phút dự phòng')
builder=builder.replace('Không cần lặp tám trang phân cách chương như bản mẫu 49 slide; dùng nhãn nhóm nhỏ trên các slide nội dung để giữ thời gian cho demo.','Giữ đúng tám phần của mục lục đã chọn. Ghi nhãn phần ở đầu các slide, nhưng không cần thêm tám trang phân cách riêng.')
# Reuse existing verified image pack; do not re-extract logos and repeated images.
a=builder.index("reader=PdfReader(str(source))")
b=builder.index("def fmt(sec):",a)
builder=builder[:a]+"""previous_assets=root/'output/thuyet-trinh-UNIASSET-20-phut/hinh-tu-bao-cao'
for source_image in previous_assets.iterdir():
 if source_image.is_file(): shutil.copy2(source_image,assets/source_image.name)
manifest=[p.name for p in assets.iterdir() if p.suffix.lower()=='.png']
"""+builder[b:]
builder=builder.replace("plain+=['SLIDE '+str(slide['n']).zfill(2)+' — '+slide['title'].upper()]","plain+=['SLIDE '+str(slide['n']).zfill(2)+' — '+slide['title'].upper(), 'PHẦN: '+slide['part']]")
builder=builder.replace("'Thời gian: {fmt(slide['sec'])}","'Thời gian: {fmt(slide['sec'])}") # unchanged format retained
builder=builder.replace("'### Nội dung trên slide','']","'**Phần:** '+slide['part'],'','### Nội dung trên slide','']")
old_timing="table([['Phần trình bày','Thời gian dự kiến'],['Slide 1–6 • Bài toán, phạm vi và quy trình','4 phút'],['Slide 7–12 • Kiến trúc, dữ liệu và nghiệp vụ trọng tâm','5 phút 30 giây'],['Slide 13–16 • Tài sản, giao diện, triển khai và kiểm thử','3 phút 05 giây'],['Slide 17 • Demo','5 phút'],['Slide 18–20 • Hạn chế và kết luận','1 phút 30 giây'],['Dự phòng chuyển màn hình','55 giây'],['Tổng','20 phút']])"
new_timing="table([['Phần trình bày và slide','Thời gian dự kiến'],['Bìa và mục lục • Slide 1–2','35 giây'],['1. Tổng quan đề tài • Slide 3–4','1 phút 30 giây'],['2. Khảo sát hệ thống liên quan • Slide 5','35 giây'],['3. Phân tích yêu cầu • Slide 6–8','2 phút 10 giây'],['4. Công nghệ sử dụng • Slide 9','40 giây'],['5. Thiết kế hệ thống • Slide 10–13','3 phút 40 giây'],['6. Hiện thực và demo • Slide 14–17','7 phút, gồm demo 5 phút'],['7. Đánh giá hệ thống • Slide 18','1 phút 15 giây'],['8. Lợi ích thực tế & tổng kết • Slide 19–20','1 phút 35 giây'],['Dự phòng chuyển màn hình','1 phút'],['Tổng','20 phút']])"
assert old_timing in builder
builder=builder.replace(old_timing,new_timing)
builder=builder.replace("para('Thời gian '+fmt(s['sec']) if 'sec' in s else 'Slide dự phòng',bold=True,size=9)","para(s['part']+'  |  '+('Thời gian '+fmt(s['sec']) if 'sec' in s else 'Slide dự phòng'),bold=True,size=9)")
builder=builder.replace('Sao chép phần “Nội dung trên slide” vào Canva.','Đưa các gạch đầu dòng và bảng của từng slide vào Canva.')
builder=builder.replace("doc.save(out/'Noi-dung-thuyet-trinh-UNIASSET-20-phut.docx')","""for st in doc.styles:
 for node in list(st.element.iter(qn('w:pBdr'))):node.getparent().remove(node)
doc.save(out/'Noi-dung-thuyet-trinh-UNIASSET-20-phut.docx')""")
(tmp/'build_guide.py').write_text(builder,encoding='utf-8')
exec(compile(builder,str(tmp/'build_guide.py'),'exec'),{})
print('PART ORDER VERIFIED:',[s['part'] for s in slides[:20]])

