from pathlib import Path
import re, json
R=Path(r'E:\BCDATN')
O=R/'output/usecase-update-20261212'
O.mkdir(parents=True,exist_ok=True)
def read(n): return (R/n).read_text(encoding='utf-8-sig')
def write(n,s):
 p=R/n;p.parent.mkdir(parents=True,exist_ok=True)
 p.write_bytes(s.replace('\r\n','\n').replace('\n','\r\n').encode('utf-8'))
def rep(s,a,b):
 assert s.count(a)==1,(a[:70],s.count(a))
 return s.replace(a,b,1)
def fig(image,caption,label,height='.60'):
 return r'\begin{figure}[H]\centering'+'\n'+r'\includegraphics[width=\textwidth,height='+height+r'\textheight,keepaspectratio]{Images/usecase/'+image+'}\n'+r'\caption{'+caption+'}\n'+r'\label{'+label+'}\n'+r'\end{figure}'+'\n'

n='Components/main/chuong_4_usecases.tex'
s=read(n)
s=rep(s,'Bộ sơ đồ use case của nhóm gồm một hình tổng quan và bảy hình chi tiết. Hình tổng quan chia hệ thống thành sáu nhóm chức năng chính cùng các chức năng dùng chung. Phần kho và tài sản được trình bày bằng hai hình: tiếp nhận--nhập kho và cấp phát--điều chuyển--sử dụng, để mỗi hình dễ theo dõi hơn.',
 r'Bộ hình cập nhật gồm một sơ đồ tổng quan và 14 sơ đồ theo chức năng. Trong đó, 12 hình mới được lấy từ thư mục \path{Images/usecase}; ba hình được giữ từ bộ trước là tổng quan, danh mục hàng hóa và tiếp nhận--nghiệm thu--nhập kho. Các hình mới tách rõ góc nhìn nội bộ và cổng nhà cung cấp, đồng thời bổ sung tổng quan số liệu, ngân sách, kiểm kê, quản trị và email. Các khác biệt về phạm vi và ký pháp được đối chiếu tại Phụ lục~\ref{app:diagram-review}.')
s=rep(s,'Toàn bộ 75 bảng đặc tả nằm tại','Toàn bộ 84 bảng đặc tả nằm tại')
s=rep(s,'gồm 4 chức năng dùng chung và 71 chức năng trên các hình chi tiết. Mã UC-C dành cho chức năng chung, UC-M1 đến UC-M6 dành cho các nhóm chức năng; phần tiếp nhận và phần sử dụng tài sản cùng thuộc UC-M6.',
 'gồm 9 chức năng dùng chung, 71 chức năng đã đặc tả trong các nhóm UC-M1--UC-M6 và 4 chức năng bổ sung của nhóm kiểm kê--đánh giá UC-M7. Các mã cũ được giữ nguyên; một mục tiêu tổng hợp trên hình có thể được làm rõ bằng nhiều bảng đặc tả. Phần tiếp nhận và phần sử dụng tài sản cùng thuộc UC-M6.')
s=rep(s,r'Đặc tả UC-C-01--UC-C-04 được trình bày tại Mục~\ref{sec:app-uc-common} của phụ lục.',
 r'''Hình~\ref{fig:ch4-uc-dashboard} bổ sung góc nhìn tổng quan. Nhân viên xem số liệu tóm tắt, biểu đồ và các đơn gần đây, sau đó mở phân hệ cần xử lý. Trang đích vẫn kiểm tra quyền truy cập. Số liệu hiển thị theo lần tải dữ liệu, không được hiểu là cam kết cập nhật thời gian thực.

'''+fig('usecase-quan-ly-tai-san.png','Use case xem tổng quan và báo cáo','fig:ch4-uc-dashboard','.29')+r'''
Đặc tả UC-C-01--UC-C-09 được trình bày tại Mục~\ref{sec:app-uc-common} của phụ lục. Các hình quản trị và email được trình bày riêng ở cuối phần mô hình use case.''')
for old,new in [('Module_2.png','usecase-quan-ly-tai-san-ncc.png'),('Module_3.png','usecase-quan-ly-tai-san-mua-sam.png'),('Module_4.png','dau-thau.png'),('Module_5.png','hop-dong.png'),('Module_7.png','QLTS.png')]:
 s=rep(s,'Images/Usecase_DATN/'+old,'Images/usecase/'+new)
s=rep(s,r'Hình~\ref{fig:ch4-uc-supplier} phân biệt ba công việc: đăng ký tài khoản doanh nghiệp, duy trì hồ sơ pháp nhân và đăng ký nhóm hàng cung cấp.',
 r'Hình~\ref{fig:ch4-uc-supplier} mô tả công việc quản lý nhà cung cấp ở cổng nội bộ. Phần đăng ký và sử dụng tài khoản doanh nghiệp được trình bày thêm tại Hình~\ref{fig:ch4-uc-portal}. Báo cáo phân biệt đăng ký tài khoản, duy trì hồ sơ pháp nhân và đăng ký nhóm hàng cung cấp.')
s=rep(s,r'\caption{Use case quản lý nhà cung cấp và tài khoản doanh nghiệp}',r'\caption{Use case quản lý nhà cung cấp ở cổng nội bộ}')
s=rep(s,r'Hình~\ref{fig:ch4-uc-planning} thể hiện sự liên kết giữa ngân sách đơn vị, nhu cầu mua sắm và kế hoạch tổng hợp.',
 r'Hình~\ref{fig:ch4-uc-planning} thể hiện quá trình lập nhu cầu và tổng hợp kế hoạch mua sắm. Ngân sách đơn vị được trình bày riêng tại Hình~\ref{fig:ch4-uc-budget}.')
s=rep(s,r'\caption{Use case ngân sách, đề xuất và kế hoạch mua sắm}',r'\caption{Use case đề xuất và kế hoạch mua sắm}')
m=r'\subsection{Quản lý đấu thầu}'
s=rep(s,m,r'''\subsection{Theo dõi ngân sách}
Hình~\ref{fig:ch4-uc-budget} tách việc khai báo ngân sách theo năm và đơn vị, xem phân bổ và lịch sử thay đổi. Các mục tiêu này liên quan UC-M3-01, UC-M3-02 và UC-M3-11, phục vụ lập và xét kế hoạch mua sắm.

'''+fig('ngan-sach.png','Use case ngân sách theo năm và đơn vị','fig:ch4-uc-budget','.54')+r'''
Hình gốc còn có các nhãn \textit{sổ thu chi} và \textit{bút toán}. Các nhãn này thuộc góc nhìn phân tích rộng hơn; báo cáo hiện tại chỉ đặc tả ngân sách và theo dõi khoản trả theo hợp đồng giấy. Chưa dùng hình này để khẳng định đã triển khai sổ kế toán.

'''+m)
s=rep(s,r'Hình~\ref{fig:ch4-uc-tender} mô tả nhóm chức năng đấu thầu, từ chuẩn bị gói thầu và hồ sơ mời thầu đến quyết định kết quả.',
 r'Hình~\ref{fig:ch4-uc-tender} mô tả công việc đấu thầu của cán bộ nội bộ, từ chuẩn bị gói thầu và hồ sơ mời thầu đến quyết định kết quả. Phần nộp và theo dõi hồ sơ của doanh nghiệp nằm tại Hình~\ref{fig:ch4-uc-portal}.')
s=rep(s,r'Đặc tả UC-M4-01--UC-M4-12 được trình bày tại',
 r'Ở hình mới, nhãn người có quyền duyệt được hiểu theo tuyến Tài chính thẩm định và BGH quyết định cuối. Thu hồi kết quả, nếu được phép, là một tình huống riêng; không phải hành vi bắt buộc mỗi lần duyệt. Đặc tả UC-M4-01--UC-M4-12 được trình bày tại')
s=rep(s,r'Đặc tả UC-M5-01--UC-M5-12 được trình bày tại',
 r'Hình mới vẫn giữ các nhãn \textit{yêu cầu thanh toán}, \textit{tạm ứng} và \textit{quyết toán} của bản phân tích. Trong phạm vi đồ án, phần được đặc tả là lịch đáo hạn, chứng từ và xác nhận khoản đã trả; chưa bao gồm hạch toán hay đối trừ tạm ứng. Các chức năng cấp phát được giải thích riêng ở nhóm kho và tài sản. Đặc tả UC-M5-01--UC-M5-12 được trình bày tại')
m=r'\subsection{Quản lý kho, tiếp nhận và nghiệm thu}'
s=rep(s,m,r'''\subsection{Kho và cấp phát theo nhu cầu}
Hình~\ref{fig:ch4-uc-allocation} bổ sung góc nhìn từ PO đến tiếp nhận hàng và cấp phát. Nhân viên đơn vị gửi nhu cầu; trưởng đơn vị xác nhận theo quyền; cán bộ kho phân bổ tài sản và lập phiếu giao nhận. Người nhận xác nhận kết quả thực tế. Các mục tiêu này liên quan UC-M5-04--UC-M5-05 và UC-M6-05--UC-M6-12.

'''+fig('kho.png','Use case kho và cấp phát theo nhu cầu','fig:ch4-uc-allocation','.64')+r'''
Sơ đồ kho là góc nhìn tổng hợp. Với hàng mua theo hợp đồng, phiếu nhập chính thức phải sử dụng phần đã nghiệm thu đạt còn lại. Các bước lưu kho tạm và nghiệm thu được làm rõ ở hình tiếp theo.

'''+m)
s=rep(s,r'\caption{Use case cấp phát, điều chuyển và theo dõi vòng đời tài sản}',r'\caption{Use case tra cứu, luân chuyển và sửa chữa tài sản}')
s=rep(s,r'Hình~\ref{fig:ch4-uc-lifecycle} mở rộng phần tài sản sau nhập kho.',
 r'Hình~\ref{fig:ch4-uc-lifecycle} mô tả tra cứu, luân chuyển và sửa chữa tài sản sau nhập kho. Phần cấp phát và xác nhận nhận tài sản được trình bày tại Hình~\ref{fig:ch4-uc-allocation}.')
m=r'\subsection{Liên kết sơ đồ với các kịch bản ở Chương 3}'
s=rep(s,m,r'''\subsection{Kiểm kê và đánh giá tài sản}
Hình~\ref{fig:ch4-uc-inventory} bổ sung việc lập đợt, chọn thiết bị và tiêu chí, ghi kết quả từng tài sản và tổng hợp kết quả. Trong phiên bản mã nguồn được đối chiếu, nhóm chức năng này được tổ chức bằng mẫu tiêu chí, yêu cầu đánh giá và kết quả đánh giá theo tài sản. Khi dùng tên kiểm kê, báo cáo hiểu là rà soát danh sách và tình trạng thiết bị; chưa khẳng định có tự động xử lý chênh lệch sổ kế toán.

'''+fig('KK-DG.png','Use case kiểm kê và đánh giá tình trạng tài sản','fig:ch4-uc-inventory','.52')+r'''
Người phụ trách xác định tên đợt, thời gian và các tài sản cần đánh giá. Người có quyền ghi nhận tình trạng, điểm theo tiêu chí và minh chứng. Kết quả được tổng hợp để xem xét, duyệt đợt theo trạng thái. Đặc tả UC-M7-01--UC-M7-04 ở Mục~\ref{sec:app-uc-inventory} bổ sung góc nhìn theo đợt; UC-M6-18 vẫn mô tả việc đánh giá từng tài sản.

\subsection{Quản trị phòng ban, người dùng và cấu hình}
Hình~\ref{fig:ch4-uc-admin} bổ sung công việc quản trị đơn vị, vị trí, tài khoản và các cấu hình được cung cấp trên hệ thống. Quyền quản trị cấu hình không thay cho quyền duyệt hồ sơ hay phân công nghiệm thu.

'''+fig('QLPB-NV.png','Use case quản trị phòng ban, người dùng và cấu hình','fig:ch4-uc-admin','.49')+r'''
Quản lý tài khoản và gán quyền được đặc tả ở UC-C-02; quản lý vị trí và kho ở UC-M6-01. UC-C-07 và UC-C-08 bổ sung phần đơn vị và cấu hình. Các quan hệ trên hình là cách nhóm chức năng; không yêu cầu sửa phòng ban, quyền và email cùng lúc trong một thao tác.

\subsection{Thông báo email}
Hình~\ref{fig:ch4-uc-email} mô tả hai công việc: xem lịch sử gửi và soạn thông báo. Người có quyền chọn người nhận, nhập nội dung, gửi và xem kết quả. Trạng thái gửi thành công được hiểu theo kết quả dịch vụ trả về; chưa chứng minh người nhận đã đọc.

'''+fig('TB_EMAIL.png','Use case soạn thông báo và tra cứu email','fig:ch4-uc-email','.40')+r'''
UC-C-03 mô tả thông báo tự động từ sự kiện nghiệp vụ; UC-C-06 mô tả gửi chủ động; UC-C-09 mô tả tra cứu lịch sử. Với thông báo tự động, việc gửi thư thực hiện sau khi giao dịch nghiệp vụ hoàn tất; lỗi SMTP được theo dõi riêng với kết quả xử lý hồ sơ.

\subsection{Cổng nhà cung cấp}
Hình~\ref{fig:ch4-uc-portal} tập hợp các chức năng doanh nghiệp sử dụng: hồ sơ công ty, đăng ký nhóm hàng, xem thông báo, nộp và theo dõi hồ sơ dự thầu, xem hợp đồng, đơn hàng, giao nhận và khoản trả. Đây là góc nhìn theo người dùng; các đặc tả tương ứng vẫn nằm trong nhóm chức năng nghiệp vụ đã có.

'''+fig('NCC.png','Use case cổng nhà cung cấp','fig:ch4-uc-portal','.78')+r'''
Nhân viên doanh nghiệp được nộp, rút hồ sơ và xác nhận PO theo trạng thái cho phép. Giám đốc có thêm quyền quản lý hồ sơ công ty và thành viên. Hai loại tài khoản chỉ làm việc trong công ty mình. Trên hình gốc, đường nối giữa hai tác nhân cần thể hiện bằng quan hệ khái quát hóa nếu muốn nói Giám đốc kế thừa các hành vi chung; quyền cụ thể vẫn theo đặc tả và cấu hình hệ thống.

\begin{table}[H]\centering\small
\caption{Đối chiếu chức năng cổng nhà cung cấp với đặc tả}
\label{tab:ch4-uc-portal-mapping}
\begin{tabularx}{\textwidth}{|p{5.8cm}|X|}\hline
\textbf{Nhóm mục tiêu trên hình} & \textbf{Đặc tả liên quan} \\ \hline
Hồ sơ công ty, ngành hàng, thành viên và điểm tín nhiệm & UC-M2-03, UC-M2-05, UC-M2-07, UC-M2-09, UC-M2-11. \\ \hline
Thông báo, soạn, nộp, rút và theo dõi hồ sơ thầu & UC-M4-02, UC-M4-04, UC-M4-06, UC-M4-10. \\ \hline
Hợp đồng, đơn hàng, giao nhận và khoản trả & UC-M5-02, UC-M5-06, UC-M5-08. \\ \hline
Phiên và chứng từ & UC-C-01, UC-C-04; quyền tài khoản được kiểm tra trong từng thao tác. \\ \hline
\end{tabularx}
\end{table}

'''+m)
s=rep(s,r'UC-02 & Hình~\ref{fig:ch4-uc-tender}',r'UC-02 & Hình~\ref{fig:ch4-uc-portal}')
s=rep(s,r'UC-08 & Hình~\ref{fig:ch4-uc-lifecycle}',r'UC-08 & Hình~\ref{fig:ch4-uc-allocation}, \ref{fig:ch4-uc-lifecycle}')
write(n,s)

def spec(code,title,actor,trigger,pre,steps,alt,err,post):
 rows=[('Mục tiêu',title+'.'),('Tác nhân',actor),('Kích hoạt',trigger),('Tiền điều kiện',pre),
 ('Luồng chính',r' \newline '.join(r'\textbf{'+str(i+1)+'.} '+v for i,v in enumerate(steps))),
 ('Luồng thay thế',alt),('Ngoại lệ',err),('Hậu điều kiện',post)]
 return (r'\par\addvspace{8pt}\noindent\begin{minipage}{\textwidth}'+'\n'
 +r'\subsubsection*{Đặc tả '+code+': '+title+'}\n'
 +r'{\small\setlength{\parskip}{0pt}\renewcommand{\arraystretch}{1.12}\captionsetup{hypcap=false}'+'\n'
 +r'\captionof{table}{Đặc tả '+code+': '+title+r'}\label{tab:spec-'+code.lower()+'}\n'
 +r'\begin{tabularx}{\textwidth}{|>{\raggedright\arraybackslash}p{2.55cm}|>{\raggedright\arraybackslash}X|}\hline'+'\n'
 +r'\textbf{Thành phần} & \textbf{Nội dung} \\ \hline'+'\n'
 +'\n'.join(k+' & '+v+r' \\ \hline' for k,v in rows)+'\n'
 +r'\end{tabularx}}'+'\n'+r'\end{minipage}\par\addvspace{8pt}'+'\n\n')
common=[
('UC-C-05','Xem tổng quan và mở phân hệ','Nhân viên nội bộ.','Người dùng mở trang tổng quan.','Có phiên nội bộ hợp lệ.',
 ['Hệ thống lấy số liệu tóm tắt, biểu đồ và đơn gần đây.','Người dùng xem số liệu và chọn liên kết đến đối tượng cần xử lý.','Phân hệ đích kiểm tra quyền trước khi hiển thị hồ sơ.'],
 'Chưa có dữ liệu thì hiển thị trạng thái rỗng; người dùng có thể tải lại.',
 'Phiên hết hạn hoặc dịch vụ lỗi: thông báo; không hiển thị lỗi như số liệu hợp lệ.',
 'Người dùng xem được số liệu ở lần tải và mở phân hệ theo quyền.'),
('UC-C-06','Soạn và gửi email thông báo','Người dùng có quyền gửi email.','Người dùng chọn soạn thông báo.','Có phiên hợp lệ, quyền gửi và cấu hình thư phù hợp.',
 ['Chọn người nhận, nhập tiêu đề và nội dung.','Hệ thống kiểm tra địa chỉ, nội dung bắt buộc và quyền gửi.','Gửi thư qua dịch vụ email và lưu kết quả để tra cứu.'],
 'Có thể chọn mẫu được cung cấp hoặc gửi nội dung tự soạn.',
 'Thiếu người nhận, nội dung không hợp lệ hoặc SMTP lỗi: hiển thị kết quả tương ứng.',
 'Có kết quả gửi hoặc lỗi; việc gửi thư không tự thay đổi hồ sơ nghiệp vụ.'),
('UC-C-07','Quản lý phòng ban và đơn vị','Quản trị viên có quyền quản lý đơn vị.','Người dùng mở danh sách phòng ban.','Có phiên hợp lệ và quyền thao tác phù hợp.',
 ['Tra cứu đơn vị và xem thông tin hiện hành.','Nhập hoặc cập nhật mã, tên và thông tin đơn vị được phép chỉnh.','Hệ thống kiểm tra dữ liệu và lưu thay đổi.'],
 'Chỉ xem thông tin khi không cần cập nhật.',
 'Trùng mã, thiếu thông tin hoặc có dữ liệu tham chiếu ngăn thao tác: từ chối và nêu lý do.',
 'Thông tin đơn vị được lưu hoặc giữ nguyên nếu bị từ chối.'),
('UC-C-08','Quản lý cấu hình được cung cấp','Quản trị viên hoặc cán bộ có quyền cấu hình tương ứng.','Người dùng mở trang cấu hình.','Có quyền trên loại cấu hình cần thay đổi.',
 ['Chọn nhóm cấu hình như tiêu chí đánh giá, tham số hoặc email.','Xem giá trị hiện hành và cập nhật trường được phép.','Hệ thống kiểm tra, lưu và hiển thị kết quả.'],
 'Chỉ tra cứu hoặc kiểm tra kết nối khi có chức năng tương ứng.',
 'Giá trị không hợp lệ, thiếu quyền hoặc lỗi kết nối: thông báo theo kết quả kiểm tra.',
 'Cấu hình hợp lệ được lưu; thông tin bí mật không được đưa vào báo cáo.'),
('UC-C-09','Tra cứu lịch sử gửi email','Người dùng có quyền tra cứu email.','Người dùng mở danh sách email.','Có phiên hợp lệ và quyền xem lịch sử.',
 ['Tìm thư theo các bộ lọc được cung cấp.','Chọn thư để xem người nhận, nội dung, thời điểm và trạng thái gửi.','Đọc thông tin lỗi nếu có để xác định cách xử lý.'],
 'Không có thư phù hợp thì hiển thị danh sách rỗng.',
 'Thư không tồn tại hoặc không thuộc phạm vi xem: từ chối truy cập.',
 'Người dùng biết kết quả gửi đã lưu; kết quả này không xác nhận người nhận đã đọc thư.')
]
write('Components/main/usecase_specs/common_supplement.tex',''.join(spec(*x) for x in common))
inventory=[
('UC-M7-01','Quản lý mẫu và tiêu chí đánh giá','Cán bộ có quyền quản lý mẫu đánh giá.','Người dùng mở danh sách mẫu hoặc tiêu chí.','Đã đăng nhập và có quyền quản lý mẫu.',
 ['Chọn hoặc tạo mẫu, xác định sản phẩm áp dụng và tiêu chí.','Khai báo mức điểm và nội dung đánh giá theo chức năng được cung cấp.','Kiểm tra và lưu mẫu làm căn cứ đánh giá tài sản.'],
 'Dùng mẫu đã có nếu đáp ứng nhu cầu.',
 'Dữ liệu thiếu, mức điểm không hợp lệ hoặc không có quyền: từ chối lưu.',
 'Có mẫu tiêu chí để dùng khi ghi nhận kết quả.'),
('UC-M7-02','Lập yêu cầu rà soát và đánh giá tài sản','Cán bộ có quyền lập yêu cầu đánh giá.','Phát sinh nhu cầu kiểm tra theo đợt.','Có danh sách tài sản cần đánh giá và quyền lập yêu cầu.',
 ['Nhập tên, loại yêu cầu, mô tả và thời gian dự kiến.','Chọn tài sản thuộc đợt; đối chiếu phạm vi và danh sách.','Lưu yêu cầu; bổ sung tài sản hoặc minh chứng theo trạng thái cho phép.'],
 'Điều chỉnh thông tin hoặc danh sách khi yêu cầu còn cho phép thay đổi.',
 'Thiếu tên, tài sản không tồn tại hoặc không được phép sửa: từ chối thao tác.',
 'Có yêu cầu và danh sách tài sản làm căn cứ ghi nhận kết quả.'),
('UC-M7-03','Ghi kết quả đánh giá từng tài sản','Người có quyền ghi nhận đánh giá.','Người dùng chọn tài sản trong yêu cầu.','Tài sản thuộc yêu cầu đánh giá; thao tác được phép ở trạng thái hiện hành.',
 ['Đối chiếu tài sản, chọn tiêu chí và ghi điểm, tình trạng, khả năng sử dụng.','Bổ sung nhận xét, hình ảnh và khuyến nghị xử lý nếu có.','Hệ thống kiểm tra, lưu kết quả và liên kết với tài sản, yêu cầu, người đánh giá.'],
 'Nếu điều chỉnh kết luận tính từ tiêu chí, ghi lý do theo yêu cầu hệ thống.',
 'Thiếu yêu cầu nguồn, giá trị không hợp lệ hoặc không có quyền: từ chối lưu.',
 'Có kết quả truy về đúng tài sản và đợt; xem thêm UC-M6-18.'),
('UC-M7-04','Tổng hợp và duyệt đợt đánh giá','Cán bộ có quyền xem và duyệt yêu cầu đánh giá.','Người dùng mở chi tiết đợt đã có kết quả.','Yêu cầu tồn tại; người dùng có quyền và trạng thái cho phép thao tác.',
 ['Xem danh sách thiết bị, kết quả và minh chứng của đợt.','Đối chiếu phần đã đánh giá, phần còn thiếu và các kết luận.','Duyệt đợt khi đủ điều kiện; lưu người duyệt, thời điểm và ghi chú.'],
 'Nếu còn thiếu kết quả, tiếp tục bổ sung theo trạng thái cho phép.',
 'Điều kiện duyệt chưa đạt hoặc đợt đã xử lý: thông báo và giữ nguyên dữ liệu.',
 'Có kết quả tổng hợp và quyết định duyệt; không tự sinh bút toán điều chỉnh tài sản.')
]
write('Components/main/usecase_specs/inventory.tex',''.join(spec(*x) for x in inventory))

n='appendices/dac_ta_usecase.tex';s=read(n)
s=rep(s,'75 đặc tả chi tiết','84 đặc tả chi tiết')
s=rep(s,'Các mã UC-C-01--UC-C-04 dành cho chức năng dùng chung.',
 'Các mã UC-C-01--UC-C-09 dành cho chức năng dùng chung, tổng quan, quản trị và email. UC-M7-01--UC-M7-04 bổ sung việc tổ chức đợt rà soát, đánh giá tài sản.')
s=rep(s,'gồm 4 use case về phiên, quản trị quyền, thông báo và chứng từ.',
 r'gồm 9 use case về phiên, quản trị quyền, thông báo, chứng từ, tổng quan và cấu hình. Các hình bổ sung là Hình~\ref{fig:ch4-uc-dashboard}, \ref{fig:ch4-uc-admin} và \ref{fig:ch4-uc-email}.')
s=rep(s,r'\input{Components/main/usecase_specs/common}','\\input{Components/main/usecase_specs/common}\n\\input{Components/main/usecase_specs/common_supplement}')
for label,extra,count in [('supplier','portal',11),('planning','budget',11),('tender','portal',12),('lifecycle','allocation',10)]:
 s=rep(s,r'Liên quan Hình~\ref{fig:ch4-uc-'+label+'}; gồm '+str(count),
       r'Liên quan Hình~\ref{fig:ch4-uc-'+label+r'} và \ref{fig:ch4-uc-'+extra+'}; gồm '+str(count))
s+=r'''

\section{Tổ chức đợt kiểm kê và đánh giá tài sản}
\label{sec:app-uc-inventory}
Liên quan Hình~\ref{fig:ch4-uc-inventory}; gồm 4 đặc tả bổ sung về mẫu tiêu chí, yêu cầu, kết quả và duyệt đợt. Phạm vi là rà soát và đánh giá tình trạng thiết bị qua các chức năng hiện có, không mở rộng thành đối chiếu và điều chỉnh sổ kế toán. UC-M6-18 tiếp tục đặc tả việc đánh giá từng tài sản.
\input{Components/main/usecase_specs/inventory}
'''
write(n,s)
n='appendices/doi_chieu_so_do.tex';s=read(n)
s=rep(s,'Nhóm đã xây dựng sơ đồ use case tổng quan, năm sơ đồ theo mô-đun và tệp Draw.io gồm 15 trang ERD, kiến trúc và các góc nhìn dữ liệu.',
 r'Bộ hình use case dùng trong Chương 4 gồm hình tổng quan và 14 hình theo chức năng. Trong lần cập nhật này, 12 hình PNG trong \path{Images/usecase} được bổ sung hoặc dùng thay hình chi tiết cũ; hình tổng quan, danh mục và tiếp nhận--nghiệm thu vẫn lấy từ \path{Images/Usecase_DATN}. Nhóm còn có tệp Draw.io gồm 15 trang ERD, kiến trúc và các góc nhìn dữ liệu.')
m=r'\section{Đối chiếu use case và trách nhiệm}'
s=rep(s,m,r'''\section{Các điểm cần thống nhất ở bộ hình mới}
Các hình được chèn đúng tệp nhóm cung cấp; bản ảnh gốc được giữ nguyên. Những điểm dưới đây được diễn giải theo phạm vi đồ án trong phần mô tả và đặc tả:
\begin{itemize}
\item Hình ngân sách còn nhãn sổ thu chi, bút toán; hình hợp đồng còn tạm ứng, quyết toán. Báo cáo chỉ sử dụng phần ngân sách, chứng từ và ghi nhận khoản đã trả theo hợp đồng giấy.
\item Một số quan hệ \textit{include} đang nhóm các thao tác có thể thực hiện độc lập, ví dụ xem hồ sơ với đánh giá, lập yêu cầu với gửi yêu cầu, hoặc duyệt với thu hồi kết quả. Khi chỉnh lại hình, cần tách các mục tiêu này hoặc nêu điều kiện phù hợp; không dùng \textit{include} để biểu diễn thứ tự xử lý.
\item Tác nhân người có quyền duyệt ở hình mua sắm và đấu thầu cần được đọc theo tuyến Tài chính thẩm định--BGH phê duyệt cuối trong đặc tả.
\item Hình cổng NCC cần mũi tên khái quát hóa có đầu tam giác rỗng nếu thể hiện Giám đốc kế thừa hành vi của tài khoản NCC. Quyền sửa hồ sơ công ty và quản lý thành viên vẫn dành cho Giám đốc.
\item Hình kiểm kê được đối chiếu với mẫu, yêu cầu và kết quả đánh giá tài sản hiện có. Chưa xem đây là bằng chứng đã có quy trình xử lý chênh lệch kế toán.
\item Một số nhãn tác nhân ở mép trái xuống dòng quá hẹp; hình đấu thầu có đường nối cắt qua nhãn. Khi chỉnh tệp Draw.io, nên nới vùng tác nhân và bố trí lại đường nối để dễ đọc khi in.
\end{itemize}

'''+m)
write(n,s)
write('output/usecase-update-20261212/Kiem_tra_usecase.md',
'''# Kiểm tra use case bổ sung ngày 12/12/2026

- Đã dùng đủ 12 PNG mới trong Images/usecase.
- Giữ 3 hình cũ: tổng quan, danh mục, tiếp nhận–nghiệm thu–nhập kho.
- Tổng: 15 hình và 84 đặc tả (giữ nguyên 75 cũ, bổ sung 9).
- Bổ sung 5 chức năng chung (tổng quan, gửi email chủ động, phòng ban, cấu hình, lịch sử email) và 4 chức năng tổ chức đợt đánh giá tài sản.
- Không sửa ảnh gốc, ứng dụng hoặc database.

## Cần chỉnh trong bản vẽ gốc

1. Nhãn sổ thu chi/bút toán, tạm ứng/quyết toán đang rộng hơn phạm vi đã chốt.
2. Include giữa xem/đánh giá, lập/gửi và duyệt/thu hồi chưa thể hiện đúng hành vi bắt buộc.
3. Làm rõ Tài chính thẩm định, BGH duyệt cuối.
4. Cổng NCC: dùng khái quát hóa nếu Giám đốc kế thừa tác nhân NCC; phân quyền sửa hồ sơ công ty/quản lý thành viên.
5. Nới nhãn tác nhân; bố trí lại đường nối cắt nhãn.
6. Kiểm kê hiện đối chiếu theo đợt và kết quả đánh giá tài sản; chưa nhận là đã xử lý chênh lệch kế toán.

Các lưu ý này cũng đã được đưa vào phụ lục Đối chiếu sơ đồ.
''')
ids=re.findall(r'\\subsubsection\*\{Đặc tả (UC-[^:]+):','\n'.join(p.read_text(encoding='utf-8') for p in (R/'Components/main/usecase_specs').glob('*.tex')))
assert len(ids)==84 and len(set(ids))==84,(len(ids),len(set(ids)))
images=re.findall(r'\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}',read('Components/main/chuong_4_usecases.tex'))
assert len(images)==15,len(images)
assert sum('/usecase/' in p for p in images)==12
assert all((R/p).is_file() for p in images)
(O/'verification-source.json').write_text(json.dumps({'specifications':len(ids),'figures':len(images),'newImages':[p for p in images if '/usecase/' in p]},ensure_ascii=False,indent=2),encoding='utf-8')
print('Updated 3 existing sources, added 2 specification files; 84 specifications and 15 figures.')
