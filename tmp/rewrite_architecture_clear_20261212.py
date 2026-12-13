from pathlib import Path
import re,json,difflib
R=Path(r'E:\BCDATN')
O=R/'output/chapter4-architecture-clear-20261212'
O.mkdir(parents=True,exist_ok=True)
B=Path((R/'tmp/chapter4-architecture-clear-backup.txt').read_text(encoding='utf-8'))
n='Components/main/chuong_4.tex'
assert (R/n).read_bytes()==(B/n).read_bytes(),'Chapter changed after backup'
old=(R/n).read_text(encoding='utf-8-sig')
a=old.index(r'\section{Mô hình hệ thống đề xuất}')
b=old.index(r'\input{Components/main/chuong_4_usecases}',a)
section=r'''\section{Mô hình hệ thống đề xuất}
\label{sec:ch4-kien-truc}
\subsection{Kiến trúc tổng thể}
\label{subsec:ch4-kien-truc-tong-the}
UNIASSET gồm giao diện sử dụng trên trình duyệt, chương trình xử lý trên máy chủ và nơi lưu dữ liệu. Cán bộ nhà trường sử dụng cổng nội bộ; doanh nghiệp sử dụng cổng nhà cung cấp. Hai cổng kết nối đến cùng chương trình máy chủ, nhưng mỗi tài khoản chỉ được xem và xử lý dữ liệu trong phạm vi được giao.

Khi người dùng xem đơn hàng, nộp hồ sơ hoặc xác nhận nhập kho, giao diện gửi yêu cầu đến máy chủ. Máy chủ kiểm tra tài khoản, quyền thao tác và tình trạng hồ sơ, sau đó xử lý và trả kết quả để giao diện hiển thị. Hình~\ref{fig:ch4-architecture} trình bày các thành phần tham gia quá trình này.

\begin{figure}[H]\centering
\includegraphics[width=\textwidth,height=.62\textheight,keepaspectratio]{Images/kientruc.png}
\caption{Các thành phần chính của hệ thống UNIASSET}
\label{fig:ch4-architecture}
\end{figure}

Thông tin được lưu theo từng loại:
\begin{itemize}
    \item \textbf{PostgreSQL:} lưu dữ liệu như tài khoản, sản phẩm, gói thầu, hợp đồng, phiếu nhập và tài sản.
    \item \textbf{Redis:} lưu thông tin cần thiết để duy trì trạng thái đăng nhập và hỗ trợ làm mới phiên.
    \item \textbf{S3/MinIO:} lưu các tệp như báo giá, biên bản, hợp đồng và hình ảnh. Cơ sở dữ liệu giữ thông tin để xác định tệp thuộc hồ sơ nào.
\end{itemize}

Các thông báo được hiển thị trên ứng dụng hoặc gửi qua email theo chức năng và cấu hình triển khai. Người dùng vẫn có thể tra cứu trạng thái hồ sơ đã lưu để biết kết quả xử lý.

\subsection{Phân chia các nhóm chức năng}
Chương trình máy chủ được chia thành các nhóm công việc như Bảng~\ref{tab:ch4-decisions}. Các nhóm này chạy trong cùng một ứng dụng và phối hợp xử lý dữ liệu liên quan. Cách tổ chức đó được gọi là \textit{Modular Monolith}, tức ứng dụng được chia thành các mô-đun chức năng.

\begin{table}[H]
\centering\small
\caption{Các nhóm chức năng và công việc phụ trách}
\label{tab:ch4-decisions}
\begin{tabularx}{\textwidth}{|p{3.7cm}|X|}\hline
\textbf{Nhóm chức năng} & \textbf{Công việc phụ trách} \\ \hline
Tài khoản và tổ chức & Đăng nhập, quản lý người dùng, phòng ban và quyền sử dụng. \\ \hline
Ngân sách và kế hoạch & Ghi nhận nhu cầu, theo dõi ngân sách và tổng hợp kế hoạch mua sắm. \\ \hline
Nhà cung cấp và đấu thầu & Quản lý doanh nghiệp, công bố gói thầu, tiếp nhận hồ sơ và xử lý kết quả lựa chọn. \\ \hline
Hợp đồng và đơn đặt hàng & Hoàn thiện hợp đồng, quản lý PO và ghi nhận thanh toán theo hợp đồng giấy. \\ \hline
Giao nhận và nhập kho & Ghi thực nhận, lưu kho tạm, nghiệm thu và nhập phần hàng đạt yêu cầu. \\ \hline
Quản lý tài sản & Theo dõi thiết bị, vị trí, cấp phát, thu hồi, điều chuyển, đánh giá và sửa chữa. \\ \hline
Thông báo và báo cáo & Gửi thông báo, lưu kết quả gửi và tổng hợp số liệu phục vụ tra cứu. \\ \hline
\end{tabularx}
\end{table}

Ví dụ, nhóm nhập kho cần đọc thông tin PO, kết quả nghiệm thu và kho nhận, sau đó ghi phiếu nhập cùng danh sách tài sản. Vì các dữ liệu này được liên kết, người dùng có thể tra cứu một thiết bị để biết thiết bị đó được nhập theo đơn hàng và hợp đồng nào.

Hình~\ref{fig:ch4-component-architecture} trình bày cách các nhóm chức năng và bộ phận xử lý được tổ chức bên trong chương trình máy chủ.

\begin{figure}[H]\centering
\includegraphics[width=\textwidth,height=.72\textheight,keepaspectratio]{Images/archi.png}
\caption{Các nhóm chức năng và bộ phận xử lý của chương trình máy chủ}
\label{fig:ch4-component-architecture}
\end{figure}

\subsection{Các bước xử lý một yêu cầu}
Một yêu cầu từ giao diện được xử lý theo các bước ở Bảng~\ref{tab:ch4-cac-lop-backend}. Cách chia này giúp xác định phần nào nhận thông tin, phần nào kiểm tra nghiệp vụ và phần nào đọc hoặc ghi dữ liệu.

\begin{table}[H]
\centering\small
\caption{Các bước xử lý yêu cầu từ người dùng}
\label{tab:ch4-cac-lop-backend}
\begin{tabularx}{\textwidth}{|p{3.7cm}|X|}\hline
\textbf{Bước} & \textbf{Nội dung xử lý} \\ \hline
1. Tiếp nhận yêu cầu & Nhận thông tin từ giao diện, xác định chức năng cần gọi và kiểm tra dữ liệu bắt buộc. \\ \hline
2. Kiểm tra điều kiện & Kiểm tra người thao tác, quyền, phạm vi dữ liệu, trạng thái hồ sơ và điều kiện nghiệp vụ. \\ \hline
3. Đọc hoặc ghi dữ liệu & Lấy dữ liệu cần dùng hoặc lưu các thay đổi liên quan trong cùng giao dịch khi nghiệp vụ yêu cầu. \\ \hline
4. Trả kết quả & Gửi kết quả về giao diện; nếu không thực hiện được thì nêu lý do và thông tin cần sửa. \\ \hline
\end{tabularx}
\end{table}

Chẳng hạn, khi cán bộ xác nhận nhập kho phần hàng đã nghiệm thu đạt, máy chủ kiểm tra quyền và số lượng còn được nhập. Nếu hợp lệ, hệ thống lưu phiếu nhập và tạo tài sản tương ứng trong cùng một giao dịch. Nếu một bước ghi dữ liệu thất bại, giao dịch được hủy để tránh tình trạng có phiếu nhập nhưng thiếu tài sản hoặc tạo thừa thiết bị.

Đăng nhập, kiểm tra quyền, kết nối dữ liệu, lưu tệp và gửi thông báo là các chức năng dùng chung. Trong mã nguồn, công việc được thực hiện bằng controller, các lớp xử lý TypeScript, model hoặc hàm SQL tùy chức năng. Cách hiện thực cụ thể được trình bày ở Chương~\ref{chap:hien-thuc}.

'''
before=old[a:b]
labels=re.findall(r'\\label\{([^}]+)\}',before)
assert set(labels)==set(re.findall(r'\\label\{([^}]+)\}',section))
images=lambda s:re.findall(r'\\includegraphics[^{}]*\{([^}]+)\}',s)
assert sorted(images(before))==sorted(images(section))
assert section.count(r'\begin{table}')==before.count(r'\begin{table}')
new=old[:a]+section+old[b:]
(R/n).write_bytes(new.replace('\r\n','\n').replace('\n','\r\n').encode('utf-8'))
(O/'chuong_4.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=n+' (before)',tofile=n+' (after)')),encoding='utf-8')
(O/'verification-source.json').write_text(json.dumps({'changedSource':n,'section':'Mô hình hệ thống đề xuất','labelsPreserved':labels,'imagePathsPreserved':images(section),'beforeWords':len(before.split()),'afterWords':len(section.split()),'databaseChanged':False,'applicationChanged':False},ensure_ascii=False,indent=2),encoding='utf-8')
print('Rewrote architecture section in plain Vietnamese; kept both images and all reference labels.')
