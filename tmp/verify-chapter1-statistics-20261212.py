from pathlib import Path
import re, json, hashlib, difflib

ROOT=Path('E:/BCDATN')
BACKUP=ROOT/'backups/chapter1-verified-statistics-20261212-135345'
intro_path=Path('Components/main/Phần mở đầu.tex')
bib_path=Path('references.bib')
for p in (intro_path,bib_path):
    assert (ROOT/p).read_bytes()==(BACKUP/p).read_bytes(), f'Changed after backup: {p}'
intro=(ROOT/intro_path).read_text(encoding='utf-8-sig')
before=intro
bib=(ROOT/bib_path).read_text(encoding='utf-8-sig')
original_bib=bib
changes=[]

def line(prefix,new):
    global intro
    new=new.replace(chr(9)+'extbf{',chr(92)+'textbf{')
    pattern=r'(?m)^'+re.escape(prefix)+r'[^\n]*'
    matches=re.findall(pattern,intro)
    assert len(matches)==1,(prefix,len(matches))
    intro=intro.replace(matches[0],new,1)
    changes.append(prefix)

line('Các trường đại học công lập, với tư cách',
     'Các trường đại học công lập quản lý nhiều loại tài sản phục vụ đào tạo và nghiên cứu, như giảng đường, phòng thí nghiệm, máy tính và thiết bị chuyên dùng. Trong phạm vi đề tài, nhóm tập trung vào thiết bị cần theo dõi theo từng hiện vật, với thông tin về mã tài sản, đơn vị sử dụng, vị trí, tình trạng và lịch sử xử lý.')

old_financial=next(x for x in intro.splitlines() if x.startswith('Về cơ chế tài chính,'))
legal_sentence=old_financial.split(' Trong đó,')[0]
replacement=legal_sentence+' Cơ chế tự chủ đặt ra yêu cầu theo dõi nguồn kinh phí, kế hoạch mua sắm và việc sử dụng tài sản theo trách nhiệm của từng đơn vị.'
replacement+='\n\n'+r'Bản tin VietnamPlus ngày 23/8/2025 dẫn phát biểu tại Hội nghị tổng kết năm học 2024--2025 cho biết chi giáo dục và đào tạo năm 2026 được dự kiến khoảng \textbf{630.000 tỷ đồng}, cao hơn khoảng \textbf{134.000 tỷ đồng} so với năm 2025 \cite{vietnamplus-giao-duc-2026-du-kien}. Con số này mô tả dự kiến ngân sách toàn ngành tại thời điểm công bố, được sử dụng làm bối cảnh về nguồn lực dành cho giáo dục.'
line('Về cơ chế tài chính,',replacement)

line('Tuy nhiên, trong bối cảnh số hóa toàn diện,',
     'Trong công tác quản lý, thông tin tài sản và mua sắm được sử dụng bởi nhiều bộ phận. Khi danh sách thiết bị, hồ sơ đề xuất, chứng từ tiếp nhận và thông tin vị trí được lưu trên các tệp hoặc hệ thống riêng, việc tổng hợp và đối chiếu có thể mất nhiều thao tác. Bài toán của đề tài là liên kết các thông tin này để người phụ trách theo dõi được hồ sơ mua sắm và tài sản hình thành sau khi tiếp nhận.')

old_leads=[x for x in intro.split('\n\n') if x.startswith('Theo các nghiên cứu và báo cáo gần đây')]
assert len(old_leads)==1
intro=intro.replace(old_leads[0], 'Nhóm sử dụng các tình huống sau để phân tích yêu cầu quản lý tài sản và mua sắm khi thông tin được lưu rời rạc giữa các bộ phận:',1)
changes.append('Remove attribution to unverified aggregate reports; present analysis scenarios')

line('\t\\item \\textbf{Quản lý thủ công và thiếu đồng bộ:}',
     r'	\item \textbf{Quản lý thủ công và thiếu đồng bộ:} Khi danh sách thiết bị và chứng từ được lưu trên nhiều tệp, cán bộ phải đối chiếu lại tên hàng, số lượng, tình trạng và nơi sử dụng. Những thay đổi chưa được cập nhật đồng thời có thể làm thông tin giữa các bộ phận khác nhau.'.replace(r'\t','\t',1))
line('\t\\item \\textbf{Khó khăn trong kiểm soát ngân sách:}',
     r'	\item \textbf{Khó khăn trong kiểm soát ngân sách:} Khi số liệu hạn mức và các đề xuất được theo dõi riêng, người phụ trách cần tổng hợp các hồ sơ đang xử lý để xác định phần kinh phí còn có thể sử dụng. Hệ thống cần hỗ trợ tra cứu và đối chiếu các thông tin liên quan.'.replace(r'\t','\t',1))
line('\t\\item \\textbf{Quy trình mua sắm và đấu thầu chậm trễ',
     r'	\item \textbf{Khó theo dõi tiến độ mua sắm:} Một hồ sơ mua sắm đi qua các bước đề xuất, xem xét, lựa chọn nhà cung cấp và tiếp nhận. Nếu chứng từ và quyết định được lưu rời rạc, người dùng khó biết hồ sơ đang ở bước nào, ai phụ trách và thông tin nào cần bổ sung.'.replace(r'\t','\t',1))
line('\t\\item \\textbf{Bảo trì và vận hành cơ sở vật chất thụ động',
     r'	\item \textbf{Khó tổng hợp thông tin bảo trì:} Khi thông tin báo hỏng và kết quả sửa chữa được ghi trên các phiếu riêng, cán bộ khó tra cứu những lần xử lý trước của cùng một thiết bị để đánh giá tình trạng và lựa chọn cách xử lý tiếp theo.'.replace(r'\t','\t',1))
line('\t\\item \\textbf{Thiếu minh bạch và truy vết:}',
     r'	\item \textbf{Khó tra cứu lịch sử xử lý:} Khi chứng từ cấp phát, thu hồi hoặc điều chuyển chưa liên kết với tài sản, người quản lý khó xác định thiết bị đã được bàn giao cho ai, chuyển đến đâu và căn cứ quyết định là hồ sơ nào.'.replace(r'\t','\t',1))

line('Từ những hạn chế nêu trên có thể thấy rằng,',
     'Các tình huống trên cho thấy nhu cầu liên kết thông tin giữa mua sắm, tiếp nhận và quản lý tài sản. Vì vậy, đề tài tập trung xây dựng một hệ thống web để lưu hồ sơ theo quy trình, hỗ trợ tra cứu trạng thái và xác định nguồn hình thành của từng thiết bị.')
line('Theo khảo sát tổng hợp từ báo cáo của Bộ Giáo dục',
     'Tính cần thiết của đề tài được xác định từ nhu cầu phối hợp giữa các bộ phận và theo dõi thông tin xuyên suốt các bước công việc. Chẳng hạn, khi một đơn vị đề xuất mua thiết bị, cán bộ cần biết hồ sơ đã được duyệt hay chưa, nhà cung cấp nào thực hiện, hàng đã được tiếp nhận đến đâu và thiết bị đang được sử dụng tại vị trí nào. Một hệ thống lưu trữ tập trung giúp hỗ trợ việc tra cứu và hạn chế nhập lại thông tin giữa các bước.')
line('Mặc dù trên thị trường đã tồn tại các hệ thống ERP',
     'Các phần mềm thương mại như MISA QLTS và SAP có thể được tham khảo khi xây dựng giải pháp. Chi phí áp dụng phụ thuộc vào phạm vi chức năng, số người dùng, hình thức triển khai và dịch vụ đi kèm. Trong phạm vi đồ án, nhóm lựa chọn hiện thực các chức năng phù hợp với bài toán quản lý thiết bị; việc so sánh các hệ thống liên quan được trình bày ở Chương 3.')

assert intro.split(r'\section{Định hướng giải pháp của đề tài}',1)[1]==before.split(r'\section{Định hướng giải pháp của đề tài}',1)[1]
for value in ('36\\%','75\\%','7–15','2–5','500 triệu','2 tỷ đồng','hàng trăm nghìn tỷ','hàng nghìn tỷ','50 triệu','bo-gddt-2024','bo-tc-2026'):
    assert value not in intro,value

# Remove the two unverifiable report records once they are no longer cited by the active chapter.
for key in ('bo-gddt-2024','bo-tc-2026'):
    pattern=r'(?ms)^@misc\{'+re.escape(key)+r',\n.*?^\}\n\n?'
    bib,count=re.subn(pattern,'',bib)
    assert count==1,key
entry=r'''@online{vietnamplus-giao-duc-2026-du-kien,
  author       = {{Phạm Mai}},
  title        = {Năm 2026, tổng chi ngân sách cho giáo dục dự kiến tăng thêm 134.000 tỷ đồng},
  organization = {{VietnamPlus -- Thông tấn xã Việt Nam}},
  date         = {2025-08-23},
  url          = {https://www.vietnamplus.vn/nam-2026-tong-chi-ngan-sach-cho-giao-duc-du-kien-tang-them-134000-ty-dong-post1057464.vnp},
  urldate      = {2026-12-12},
  note         = {Thông tin dự kiến cho năm 2026, công bố tại hội nghị ngày 22/8/2025; phạm vi toàn ngành giáo dục và đào tạo}
}

'''
assert 'vietnamplus-giao-duc-2026-du-kien' not in bib
bib=bib.rstrip()+'\n\n'+entry

out=ROOT/'output/pdf/chapter1-statistics-20261212'
out.mkdir(parents=True,exist_ok=True)
for p,new in ((intro_path,intro),(bib_path,bib)):
    assert (ROOT/p).read_bytes()==(BACKUP/p).read_bytes(),f'Concurrent edit: {p}'
    old=(ROOT/p).read_bytes()
    nl='\r\n' if b'\r\n' in old else '\n'
    bom=b'\xef\xbb\xbf' if old.startswith(b'\xef\xbb\xbf') else b''
    (ROOT/p).write_bytes(bom+new.replace('\n',nl).encode('utf-8'))

report={'backup':str(BACKUP),'edited_files':[str(intro_path),str(bib_path)],
        'verified_source':{'url':'https://www.vietnamplus.vn/nam-2026-tong-chi-ngan-sach-cho-giao-duc-du-kien-tang-them-134000-ty-dong-post1057464.vnp','published':'2025-08-23','accessed':'2026-12-12','decision':'Retained 630000/134000 as historical forecast for all education, not actual spending or university-only funding'},
        'removed_unverified':['VNU 36%','75% survey','7-15 versus 2-5 days','ERP 500 million to 2 billion VND','hundreds of trillions in university fixed assets','individual universities thousands of billions','unsupported 50 million VND procurement split'],
        'preserved_from_section_1_3_onwards':True,'targeted_changes':changes}
(out/'source-check.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
diff='\n'.join(difflib.unified_diff(before.splitlines(),intro.splitlines(),fromfile='before/chapter1',tofile='after/chapter1',lineterm=''))
(out/'chapter1.diff').write_text(diff,encoding='utf-8')
(out/'bibliography.diff').write_text('\n'.join(difflib.unified_diff(original_bib.splitlines(),bib.splitlines(),fromfile='before/references.bib',tofile='after/references.bib',lineterm='')),encoding='utf-8')
print(json.dumps({'edited_files':report['edited_files'],'backup':str(BACKUP),'targeted_changes':len(changes)},ensure_ascii=False))
