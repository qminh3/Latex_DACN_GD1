from pathlib import Path
import re,json,difflib

R=Path(r'E:\BCDATN')
O=R/'output/functional-requirements-20261212'
O.mkdir(parents=True,exist_ok=True)
names=['Components/main/chuong_3.tex','Components/main/chuong_4.tex','Components/main/chuong_5.tex','Components/main/chuong_7.tex','Components/main/usecase_specs/contract.tex']
old={n:(R/n).read_text(encoding='utf-8-sig') for n in names}
texts=old.copy()
def rep(s,a,b):
    assert s.count(a)==1,(a[:100],s.count(a))
    return s.replace(a,b,1)
def row(s,code,body,priority='P1'):
    pattern=r'^([ \t]*)'+re.escape(code)+r' & [^\n]+$'
    found=list(re.finditer(pattern,s,re.M))
    assert len(found)==1,(code,len(found))
    m=found[0]
    return s[:m.start()]+m.group(1)+code+' & '+body+' & '+priority+r' \\ \hline'+s[m.end():]

n=names[0];s=texts[n]
s=rep(s,r'\textbf{FR-44}',r'\textbf{FR-47}')
s=row(s,'FR-13','Phê duyệt, trả lại hoặc từ chối ngân sách đơn vị theo quy trình và thẩm quyền được quy định.')
s=row(s,'FR-15','Quản lý hồ sơ công ty, trạng thái, ngành hàng và đánh giá nhà cung cấp; phân biệt quyền quản lý hồ sơ, thành viên của Giám đốc NCC với quyền của nhân viên.','P0')
s=row(s,'FR-19','Cho doanh nghiệp soạn, nộp, rút hồ sơ dự thầu và xem hợp đồng, PO của công ty mình; nhân viên được xác nhận PO và cập nhật giao nhận theo quyền, trạng thái cho phép.','P0')
s=row(s,'FR-33','Lập các mốc thanh toán theo hợp đồng giấy; ghi số tiền, ngày thực trả và chứng từ. Hỗ trợ trả từng phần, điều chỉnh hoặc hủy ghi nhận theo quyền và lưu lịch sử.')
s=row(s,'FR-42','Theo dõi độc lập tiến độ giao hàng và thanh toán; hiển thị khoản chưa trả, sắp đến hạn, quá hạn và xác định thanh toán sớm, đúng hạn hoặc trễ hạn theo ngày thực trả.')
line=r'        FR-41 & Quản lý cấp phát, bàn giao và thu hồi; cập nhật trạng thái, nơi giữ và bên sử dụng mà không tạo lại tài sản. & P0 \\ \hline'
s=rep(s,line,line+'\n'+r'''        FR-45 & Quản lý mẫu, tiêu chí và mức điểm đánh giá phù hợp với từng nhóm sản phẩm hoặc tài sản. & P1 \\ \hline
        FR-46 & Lập đợt rà soát, đánh giá; chọn tài sản, ghi kết quả và minh chứng; tổng hợp và duyệt đợt theo quyền, trạng thái cho phép. & P1 \\ \hline''')
line=r'        FR-31 & Tải lên và truy xuất tệp gắn đúng hồ sơ, theo giới hạn và quyền của từng loại tài liệu. & P1 \\ \hline'
s=rep(s,line,line+'\n'+r'        FR-47 & Cho người có quyền soạn, chọn người nhận và gửi email thông báo; tra cứu nội dung, thời điểm, trạng thái và lỗi gửi nếu có. & P1 \\ \hline')
s=rep(s,
 'Khi thiết bị hỏng, nhân viên tạo yêu cầu sửa chữa; cán bộ phụ trách ghi nhận xử lý, bảo trì và kết quả theo quyền. Đánh giá tài sản theo bộ tiêu chí hỗ trợ ghi lại tình trạng và kiến nghị.',
 'Khi thiết bị hỏng, nhân viên tạo yêu cầu sửa chữa; cán bộ phụ trách ghi nhận xử lý, bảo trì và kết quả theo quyền. Đánh giá tài sản theo bộ tiêu chí hỗ trợ ghi lại tình trạng và kiến nghị. Người có quyền quản lý mẫu tiêu chí, lập đợt rà soát và chọn các tài sản cần đánh giá. Kết quả từng tài sản được ghi kèm minh chứng, tổng hợp và duyệt theo trạng thái của đợt.')
s=rep(s,
 r'    BR-18 & Giá trị đối chiếu lấy từ hàng nhập chính thức; tính thuế và làm tròn phải bảo toàn tổng khi giao nhiều đợt. & Tổng giá trị 2 lần nhập bằng giá trị đã duyệt của phần hàng đó. \\ \hline',
 r'    BR-18 & Giá trị hàng nhập dựa trên phần nhập chính thức và căn cứ giá, thuế hợp lệ; phân bổ qua nhiều đợt phải giữ đúng tổng giá trị của phần hàng đó. & Quy tắc phục vụ định giá nhập, không xác định số tiền đến hạn theo hợp đồng giấy. \\ \hline')
s=rep(s,
 r'    \item Bảng theo dõi cập nhật tiến độ đáo hạn, tổng đã trả và đối chiếu với hàng nhập lũy kế.',
 r'    \item Bảng theo dõi cập nhật trạng thái mốc thanh toán, tổng đã trả và phần giá trị hợp đồng chưa thanh toán; so sánh ngày thực trả với ngày đến hạn. Việc ghi nhận không phụ thuộc vào giá trị hàng đã nhập.')
s=rep(s,
 r'    FR-18, 20--23, 39, 43; BR-05, 06, 08, 15 & UC-05 & Đặt 10, nhận 6, đạt 5, nhập 5; đúng 5 tài sản; nhập nhiều lần, gửi lặp và hai người cùng lấy phần đạt còn lại. \\ \hline',
 r'    FR-18, 20--23, 39, 43; BR-05, 06, 08, 15, 18 & UC-05 & Đặt 10, nhận 6, đạt 5, nhập 5; đúng 5 tài sản; nhập nhiều lần, gửi lặp, tranh chấp phần đạt và giữ đúng giá trị nhập qua các đợt. \\ \hline')
s=rep(s,
 r'    FR-33, 42; BR-17, 18 & UC-07 & Trả trước/nhận trước; khoản tạm ứng không tính hai lần; trả một phần; hủy có lý do; nhiều đợt nhập bảo toàn giá trị và thuế. \\ \hline',
 r'    FR-33, 42; BR-17 & UC-07 & Ghi khoản đã trả theo hợp đồng giấy, kể cả trước khi nhận hàng; trả một phần, hủy có lý do và chống ghi lặp; xác định sớm, đúng hạn hoặc quá hạn theo mốc thanh toán. \\ \hline')
line=r'    FR-27--31; BR-10, 19, 20 & Xuyên suốt & Tệp đúng hồ sơ và quyền; lỗi lưu trữ; email lỗi sau giao dịch; lịch sử, tìm kiếm, dữ liệu rỗng và báo cáo có phạm vi. \\ \hline'
s=rep(s,line,line+'\n'+r'''    FR-45, 46 & Đánh giá theo đợt & Mẫu, tiêu chí và tài sản thuộc đợt hợp lệ; lưu kết quả, minh chứng, tổng hợp và duyệt theo quyền; đối chiếu các đặc tả UC-M7 ở phụ lục. \\ \hline
    FR-47 & Thông báo email & Người có quyền soạn, chọn người nhận và gửi; tra cứu kết quả; dữ liệu thiếu hoặc lỗi gửi không được hiển thị thành công. \\ \hline''')
texts[n]=s

n=names[1];s=texts[n]
s=rep(s,
 r'''\subsection{Theo dõi thanh toán và định giá nhập}
Lịch thanh toán lưu mốc, số tiền, hạn và tình trạng. Khoản thực trả có loại tạm ứng/thanh toán; khoản chưa trả không làm tăng tổng đã trả. Việc trả một phần giữ phần còn lại và khóa chống lặp. Giá trị hàng nhập lấy từ số lượng chính thức cùng căn cứ giá/thuế, bảo toàn tổng khi phân bổ nhiều đợt.

Hai chỉ số nợ theo hàng nhập và tạm ứng còn dư được tính theo công thức ở Mục~\ref{subsec:c3-hai-truc}. Thiếu căn cứ định giá phải được hiển thị là chưa đủ dữ liệu thay vì ngầm coi giá trị bằng không. Việc đã kết thúc bàn giao không tự chuyển khoản tiền chưa trả thành đã trả.''',
 r'''\subsection{Theo dõi thanh toán theo hợp đồng giấy}
Theo Mục~\ref{subsec:c3-hai-truc}, lịch thanh toán lưu nội dung, số tiền, ngày đến hạn và trạng thái của từng mốc trong hợp đồng giấy. Khoản đã trả lưu ngày thực trả và chứng từ; tổng đã trả chỉ tính những khoản ghi nhận còn hiệu lực. Khi trả một phần, hệ thống giữ rõ phần chưa trả và nhận diện yêu cầu gửi lại để tránh ghi trùng.

Ngày đến hạn và ngày thực trả là căn cứ xác định tiến độ thanh toán. Phần giá trị hợp đồng chưa trả được tính từ giá trị hợp đồng và tổng khoản đã trả, không lấy giá trị hàng nhập làm căn cứ xác định khoản đến hạn. Kết thúc bàn giao không tự chuyển mốc chưa trả thành đã trả.

Giá trị nhập kho được xác định riêng từ số lượng nhập chính thức và căn cứ giá, thuế. Phân bổ qua nhiều đợt phải giữ đúng tổng giá trị của phần hàng tương ứng; thiếu căn cứ định giá được hiển thị là chưa đủ dữ liệu. Quy tắc này phục vụ hồ sơ hàng nhập, tách khỏi lịch thanh toán.''')
texts[n]=s

n=names[2];s=texts[n]
s=rep(s,r'\section{Thanh toán, chứng từ và đối chiếu}',r'\section{Theo dõi thanh toán và chứng từ}')
s=rep(s,
 r'\path{contract-tracking.ts} cung cấp phần theo dõi giao hàng và lịch trả. Ghi tiền nhận loại khoản trả, số tiền, ngày thực trả, hạn và chứng từ theo điều kiện. Client gợi ý theo công nợ/khả năng ghi nhận, nhưng backend tiếp tục kiểm tra phạm vi và số tiền. Một khoản tạm ứng không bị cộng thêm lần thứ hai khi đối chiếu với hàng nhập.',
 r'\path{contract-tracking.ts} cung cấp phần theo dõi giao hàng và lịch thanh toán. Thao tác ghi nhận nhận số tiền, ngày thực trả, hạn thanh toán, loại khoản trả và chứng từ; backend kiểm tra quyền, mốc được chọn và phần tiền còn có thể ghi nhận. Mỗi yêu cầu có mã nhận diện để gửi lại không làm tăng tổng đã trả. Khi trả một phần, mã hiện có tách phần đã trả và giữ phần còn lại của mốc.')
s=rep(s,
 r'''\subsection{Giá trị hàng nhập và thuế}
Giá trị đối chiếu dựa trên phiếu nhập chính thức; lưu kho tạm và nghiệm thu chưa làm tăng giá trị nhập. Với giá có phân tách thuế, phân bổ qua các lần nhập phải giữ tổng tiền nguồn sau làm tròn. Bảng đối chiếu hiển thị tổng đã trả, nợ theo hàng nhập, tạm ứng còn dư và phần giá trị hợp đồng chưa trả như các chỉ số khác nhau.''',
 r'''\subsection{Giá trị hàng nhập và phần cần điều chỉnh}
Định giá hàng nhập sử dụng phiếu nhập chính thức và căn cứ giá, thuế. Lưu kho tạm hoặc nghiệm thu chưa làm tăng giá trị nhập chính thức; phân bổ qua nhiều lần nhập phải giữ đúng tổng tiền nguồn.

Phiên bản mã nguồn được đối chiếu còn có bảng so sánh tiền đã trả với giá trị hàng nhập trong \path{contract-tracking-settlement.ts} và điều kiện bàn giao cho mốc thanh toán cuối trong \path{contract-tracking.ts}. Các cơ chế này cần được điều chỉnh để khớp FR-33 và FR-42: việc ghi nhận khoản đã trả dựa trên hợp đồng giấy, độc lập với giá trị hàng nhập. Lần chỉnh báo cáo này chưa thay đổi mã ứng dụng; các phép thử của cơ chế cũ không được dùng để kết luận yêu cầu mới đã đạt.''')
s=rep(s,
 r'''Giá trị hàng nhập / tổng đã trả & 5 triệu / 3 triệu đồng. \\ \hline
Nợ theo hàng nhập & 2 triệu đồng. \\ \hline
Giá trị hợp đồng chưa trả & 7 triệu đồng; không đồng nhất với nợ hàng nhập. \\ \hline''',
 r'''Giá trị hợp đồng theo giấy & 10 triệu đồng. \\ \hline
Khoản tạm ứng đã ghi nhận & 3 triệu đồng, theo thỏa thuận giấy. \\ \hline
Phần giá trị hợp đồng chưa trả & 7 triệu đồng; hạn trả theo các mốc hợp đồng. \\ \hline''')
texts[n]=s

n=names[3];s=texts[n]
s=rep(s,
 r'Đối chiếu & Phân biệt nợ theo hàng nhập với giá trị hợp đồng chưa trả trong nội dung render. \\ \hline',
 r'Đối chiếu ở phạm vi cũ & Phân biệt nợ theo hàng nhập với giá trị hợp đồng chưa trả trong nội dung render; không dùng kết quả này để xác nhận FR-42 đã được điều chỉnh. \\ \hline')
s=rep(s,
 r'IT-05 & Đặt 10, nhận 6, đạt 5; nhập 5 sinh đúng 5 tài sản và nguồn; nhập lặp/vượt bị chặn. & Giao dịch và giao diện. \\ \hline',
 r'IT-05 & Đặt 10, nhận 6, đạt 5; nhập 5 sinh đúng 5 tài sản và nguồn; chặn nhập lặp/vượt và đối chiếu giá trị nhập qua nhiều đợt. & Giao dịch và giao diện. \\ \hline')
s=rep(s,
 r'IT-08 & Tạm ứng trước nhập, trả từng phần, hủy ghi nhận; đối chiếu đúng và thuế nhiều đợt giữ tổng. & Database thử, API thật. \\ \hline',
 r'IT-08 & Ghi khoản đã trả theo hợp đồng giấy trước hoặc sau nhận hàng; trả từng phần, hủy có lý do, chống ghi lặp và xác định tiến độ theo ngày đến hạn. & Database thử, API thật. \\ \hline')
line=r'IT-12 & Quyết định commit có outbox; SMTP lỗi không đảo quyết định; worker ghi kết quả thật. & SMTP nhận thử và worker. \\ \hline'
s=rep(s,line,line+'\n'+r'''IT-13 & Lập mẫu và đợt đánh giá; chọn tài sản, ghi điểm và minh chứng, tổng hợp và duyệt đúng quyền, trạng thái. & API, database và giao diện thử. \\ \hline
IT-14 & Soạn, gửi và tra cứu email; kiểm tra người nhận, quyền gửi, trạng thái và lỗi SMTP. & Tài khoản thử và SMTP nhận thử. \\ \hline''')
texts[n]=s

n=names[4];s=texts[n]
s=rep(s,
 r'Hệ thống đối chiếu phần còn lại và yêu cầu chống lặp.',
 r'Hệ thống kiểm tra phần tiền còn lại của mốc theo hợp đồng giấy và nhận diện yêu cầu chống lặp.')
texts[n]=s

# Validate the completed edits before writing any report source.
s=texts[names[0]]
requirements=s.split(r'\section{Đặc tả yêu cầu chức năng}',1)[1].split(r'\section{Các quy tắc nghiệp vụ}',1)[0]
codes=re.findall(r'^\s*(FR-\d+)\s*&',requirements,re.M)
assert len(codes)==47 and len(set(codes))==47
assert set(codes)=={f'FR-{i:02d}' for i in range(1,48)}
for pattern in ['nợ theo hàng nhập','nợ hàng nhập','hàng nhập lũy kế','tạm ứng còn dư']:
    assert pattern not in s,pattern
assert r'\label{fig:c3-hai-truc}' in s
assert texts[names[1]].count(r'\ref{subsec:c3-hai-truc}')>=1
for n,s in texts.items():
    assert s!=old[n],n
    (R/n).write_bytes(s.replace('\r\n','\n').replace('\n','\r\n').encode('utf-8'))
    (O/(Path(n).name+'.diff')).write_text(''.join(difflib.unified_diff(old[n].splitlines(True),s.splitlines(True),fromfile=n+' (before)',tofile=n+' (after)')),encoding='utf-8')
(O/'verification-source.json').write_text(json.dumps({'functionalRequirementCount':len(codes),'newRequirements':['FR-45','FR-46','FR-47'],'changedSources':names,'applicationChanged':False,'databaseChanged':False},ensure_ascii=False,indent=2),encoding='utf-8')
print('Updated 47 functional requirements, related design/implementation text, appendix specification and planned tests. Historical test counts unchanged.')
