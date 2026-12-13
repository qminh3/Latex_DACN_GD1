from pathlib import Path
import re,json,difflib

R=Path(r'E:\BCDATN')
O=R/'output/scenario-summary-20261212'
O.mkdir(parents=True,exist_ok=True)
names=['Components/main/chuong_3.tex','Components/main/chuong_4_usecases.tex','appendices/dac_ta_usecase.tex']
old={n:(R/n).read_text(encoding='utf-8-sig') for n in names}
texts=old.copy()
def rep(s,a,b):
    assert s.count(a)==1,(a[:80],s.count(a))
    return s.replace(a,b,1)

n=names[0];s=texts[n]
a=s.index(r'\section{Các kịch bản nghiệp vụ tiêu biểu}')
b=s.index(r'\section{Yêu cầu phi chức năng',a)
summary=r'''\section{Các kịch bản nghiệp vụ tiêu biểu}
\label{sec:c3-use-cases}
Bảng~\ref{tab:c3-scenario-summary} tóm tắt tám kịch bản chính từ lập kế hoạch mua sắm đến sử dụng tài sản. Mỗi kịch bản có thể liên quan đến nhiều use case; các mã UC-01--UC-08 được giữ để đối chiếu yêu cầu, sơ đồ và kiểm thử. Quy trình được phân tích tại Mục~\ref{sec:c3-quy-trinh}; sơ đồ theo nhóm chức năng nằm ở Mục~\ref{sec:ch4-usecases} và đặc tả chi tiết từng use case ở Phụ lục~\ref{app:usecase-specifications}.

\begin{table}[H]
\centering\small
\caption{Tóm tắt các kịch bản nghiệp vụ tiêu biểu}
\label{tab:c3-scenario-summary}
\renewcommand{\arraystretch}{1.15}
\begin{tabularx}{\textwidth}{|p{1.1cm}|p{3.2cm}|p{3.0cm}|X|}\hline
\textbf{Mã} & \textbf{Kịch bản} & \textbf{Tác nhân chính} & \textbf{Kết quả đầu ra} \\ \hline
UC-01 & Tổng hợp và duyệt kế hoạch mua sắm & QLTS, Tài chính, Ban Giám hiệu. & Kế hoạch được tổng hợp từ nhu cầu hợp lệ, qua Tài chính thẩm định và BGH phê duyệt cuối; lưu quyết định và lịch sử. \\ \hline
UC-02 & Doanh nghiệp nộp và rút hồ sơ dự thầu & Giám đốc hoặc nhân viên NCC được cấp quyền. & Hồ sơ, báo giá và tài liệu của công ty được ghi nhận; nộp, rút hoặc sửa theo thời hạn và trạng thái cho phép. \\ \hline
UC-03 & Phê duyệt kết quả và sinh hợp đồng & QLTS, Tài chính, Ban Giám hiệu. & Có kết quả lựa chọn được duyệt và một hợp đồng nháp tương ứng; chưa được xem là hợp đồng đã ký. \\ \hline
UC-04 & Ghi nhận ký và phát hành đơn đặt hàng & Cán bộ QLTS có quyền hợp đồng và PO. & Với luồng kế hoạch đấu thầu, ghi nhận ký tạo một PO nháp theo nguồn hợp lệ; doanh nghiệp xem đơn sau khi phát hành. \\ \hline
UC-05 & Tiếp nhận và nhập kho một phần đợt giao & Cán bộ tiếp nhận, người được phân công nghiệm thu, cán bộ nhập kho. & Phân biệt lượng thực nhận, đạt, không đạt và đã nhập; tạo phiếu nhập chính thức và tài sản từ phần đạt còn lại. \\ \hline
UC-06 & Hoàn tất hoặc đóng thiếu PO & Cán bộ có thẩm quyền quản lý PO. & PO kết thúc khi đủ điều kiện; đóng thiếu có thỏa thuận và căn cứ, giữ lượng đặt gốc, lượng nhập và phần hủy riêng. \\ \hline
UC-07 & Ghi nhận khoản tiền đã thực trả & Cán bộ QLTS có quyền thanh toán theo giấy; NCC tra cứu. & Lưu khoản đã trả, ngày thực trả và chứng từ theo hợp đồng giấy; cập nhật tiến độ thanh toán độc lập với giao nhận. \\ \hline
UC-08 & Cấp phát, bàn giao và thu hồi tài sản & Cán bộ QLTS, người có thẩm quyền duyệt, bên nhận. & Ghi nhận giao, nhận hoặc thu hồi theo hồ sơ; giữ mã tài sản, cập nhật nơi giữ, trách nhiệm sử dụng và lịch sử. \\ \hline
\end{tabularx}
\end{table}

Các chức năng dùng chung, quản trị, email và tổ chức đợt đánh giá tài sản được mô tả tại phần yêu cầu chức năng và phụ lục. Bảng tóm tắt tập trung vào các quy trình liên thông, không liệt kê lại toàn bộ mục tiêu trên từng hình use case.

'''
texts[n]=s[:a]+summary+s[b:]

n=names[1];s=texts[n]
s=rep(s,
 r'Tám kịch bản UC-01--UC-08 tại Mục~\ref{sec:c3-use-cases} minh họa quy trình đi qua nhiều chức năng, giúp đặt các use case vào công việc thực tế.',
 r'Bảng~\ref{tab:c3-scenario-summary} tại Mục~\ref{sec:c3-use-cases} tóm tắt tám kịch bản UC-01--UC-08 theo tác nhân và kết quả đầu ra. Các kịch bản kết nối nhiều chức năng, còn phụ lục đặc tả riêng từng use case.')
s=rep(s,
 'Một kịch bản nghiệp vụ có thể liên quan đến nhiều use case. Chẳng hạn, UC-03 ở Chương 3 minh họa quá trình lập phương án, thẩm định, phê duyệt và tạo hợp đồng; phụ lục đặc tả riêng các mục tiêu tương ứng tại UC-M4-07, UC-M4-09, UC-M4-11 và UC-M4-12.',
 'Một kịch bản nghiệp vụ có thể liên quan đến nhiều use case. Chẳng hạn, UC-03 trong bảng tóm tắt ở Chương 3 có kết quả là quyết định lựa chọn và hợp đồng nháp. Các chức năng lập phương án, thẩm định, phê duyệt và tạo hợp đồng được đặc tả riêng tại UC-M4-07, UC-M4-09, UC-M4-11 và UC-M4-12 của phụ lục.')
texts[n]=s

n=names[2];s=texts[n]
s=rep(s,
 r'Tám kịch bản UC-01--UC-08 tại Mục~\ref{sec:c3-use-cases} minh họa quy trình đi qua nhiều chức năng. Các bảng trong phụ lục đặc tả riêng từng use case tham gia các quy trình đó.',
 r'Tám kịch bản UC-01--UC-08 được tóm tắt theo tác nhân và kết quả tại Bảng~\ref{tab:c3-scenario-summary}, Mục~\ref{sec:c3-use-cases}. Các bảng trong phụ lục trình bày chi tiết từng use case tham gia các quy trình đó.')
texts[n]=s

chapter=texts[names[0]]
assert chapter.count(r'\label{sec:c3-use-cases}')==1
assert chapter.count(r'\label{tab:c3-scenario-summary}')==1
assert len(re.findall(r'^UC-0[1-8] &',chapter,re.M))==8
assert r'\subsection{UC-' not in chapter
requirements=chapter.split(r'\section{Đặc tả yêu cầu chức năng}',1)[1].split(r'\section{Các quy tắc nghiệp vụ}',1)[0]
assert len(re.findall(r'^\s*FR-\d+\s*&',requirements,re.M))==47
for deleted in ['tab:c3-uc03','tab:c3-uc05']:
    assert all(r'\ref{'+deleted+'}' not in text for text in texts.values())
for n,s in texts.items():
    (R/n).write_bytes(s.replace('\r\n','\n').replace('\n','\r\n').encode('utf-8'))
    (O/(Path(n).name+'.diff')).write_text(''.join(difflib.unified_diff(old[n].splitlines(True),s.splitlines(True),fromfile=n+' (before)',tofile=n+' (after)')),encoding='utf-8')
(O/'verification-source.json').write_text(json.dumps({'scenarioCount':8,'functionalRequirementCount':47,'sectionLabelPreserved':True,'changedSources':names,'imagesChanged':False,'detailedSpecificationsChanged':False},ensure_ascii=False,indent=2),encoding='utf-8')
print('Replaced detailed scenarios with an 8-row summary; updated chapter 4 and appendix references.')
