from pathlib import Path
import json,re,difflib,hashlib
R=Path(r'E:\BCDATN');O=R/'output/erd-review-20261212'
B=Path((R/'tmp/erd-database-backup-path.txt').read_text(encoding='utf-8'))
names=['main.tex','Components/main/chuong_4.tex','Components/main/chuong_4_data_dictionary.tex','appendices/doi_chieu_so_do.tex']
for n in names:
    assert (R/n).read_bytes()==(B/n).read_bytes(), 'Source changed after backup: '+n
old={n:(R/n).read_text(encoding='utf-8-sig') for n in names}
section=(O/'database-design-prepared.tex').read_text(encoding='utf-8')
dictionary=(O/'dictionary-prepared.tex').read_text(encoding='utf-8')
review=(O/'appendix-review-prepared.tex').read_text(encoding='utf-8')
s=old[names[1]];a=s.index(r'\section{Thiết kế dữ liệu và liên kết nguồn}');b=s.index(r'\section{Thiết kế giao dịch',a)
chapter=s[:a]+r'\input{Components/main/chuong_4_database_design}'+'\n\n'+s[b:]
main=old['main.tex']
if r'\usepackage{pdflscape}' not in main:
    assert main.count(r'\usepackage{placeins}')==1
    main=main.replace(r'\usepackage{placeins}',r'\usepackage{placeins}'+'\n'+r'\usepackage{pdflscape}',1)
appendix=old[names[3]]
matches=list(re.finditer(r'^Các sơ đồ gốc[^\n]*',appendix,re.M));assert len(matches)==1
m=matches[0]
paragraph=r'ERD tổng quan hiện dùng trong Chương 4 là \path{Images/diagram/ERD_HT.png}, gồm 29 thực thể chính. Hình hợp đồng--tiếp nhận rút gọn bổ sung các liên kết của luồng hiện thực. Các ảnh gốc và bản ERD cũ được giữ trong bộ nguồn để đối chiếu; số thực thể trên hình không được dùng làm tổng số bảng của database vận hành.'
appendix=appendix[:m.start()]+paragraph+appendix[m.end():]
marker=r'\section{Ánh xạ tên và ranh giới dữ liệu}';assert appendix.count(marker)==1
appendix=appendix.replace(marker,review+'\n'+marker,1)
changes={'main.tex':main,'Components/main/chuong_4.tex':chapter,'Components/main/chuong_4_database_design.tex':section,'Components/main/chuong_4_data_dictionary.tex':dictionary,'appendices/doi_chieu_so_do.tex':appendix}
assert dictionary.count(r'\caption{Thuộc tính chính của ')==29
assert section.count(r'\label{fig:ch4-erd-chen}')==1
assert 'Images/diagram/ERD_HT.png' in section
for n,text in changes.items():
    before=old.get(n,'');p=R/n
    p.write_bytes(text.replace('\r\n','\n').replace('\n','\r\n').encode('utf-8'))
    (O/(p.name+'.diff')).write_text(''.join(difflib.unified_diff(before.splitlines(True),text.splitlines(True),fromfile=n+' (before)',tofile=n+' (after)')),encoding='utf-8')
report={'erdEntities':29,'dataGroups':8,'dictionaryTables':29,'selectedAttributes':195,'verifiedGeneratedModels':28,'inspectionTableRuntimeStatus':'not verified; conditional cleanup and controller references both present','primaryERD':'Images/diagram/ERD_HT.png','sourceImageChanged':False,'applicationChanged':False,'databaseChanged':False,'changedSources':list(changes)}
(O/'verification-source.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
notes='''# Kiểm tra ERD và thiết kế dữ liệu UNIASSET

ERD_HT.png có 29 thực thể. Đã đối chiếu thuộc tính chính với 28 model sinh sẵn; riêng bảng kiểm tra từng thiết bị được đối chiếu qua controller và migration dọn bảng rỗng. Chưa kết nối database local/server.

Những điểm cần chỉnh trên bản vẽ:

1. Giữ CATEGORIES tương ứng categories; không nhầm với product_categories/product_groups.
2. Đổi quan hệ gói thầu ký hợp đồng thành hình thành hợp đồng; ghi nhận giới hạn một hợp đồng chưa thu hồi theo migration.
3. Nhu cầu cấp phát có thể liên kết đề xuất, không bắt buộc tự sinh đề xuất theo 1:1.
4. Xác minh warehouse_receipt_inspection_units trước khi coi là bảng đang hoạt động vì có migration cleanup điều kiện.
5. Làm rõ users.full_name với first_name/last_name; thống nhất khung đôi và thuộc tính suy diễn với schema.
6. Bổ sung hoặc dẫn sang hình đợt giao–lưu kho tạm–nghiệm thu–nhập phần đạt; giữ nguồn tài sản.
7. ERD tổng quan chưa có đầy đủ bảng ngân sách, ngành hàng NCC, lịch thanh toán và tổ chức đợt đánh giá.

Đã dùng ERD mới làm hình tổng quan, viết lại thiết kế theo 8 nhóm, bổ sung bảng thuộc tính chính cho 29 thực thể và phần đối chiếu các bảng hỗ trợ.
Ảnh gốc, ứng dụng và database không thay đổi.
'''
(O/'Kiem_tra_ERD.md').write_text(notes,encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
