from pathlib import Path
import difflib,json

R=Path(r'E:\BCDATN')
O=R/'output/chapter4-introduction-20261212'
O.mkdir(parents=True,exist_ok=True)
n='Components/main/chuong_4.tex'
old=(R/n).read_text(encoding='utf-8-sig')
opening='Chương 3 đã trình bày các quy trình nghiệp vụ và những chức năng mà UNIASSET cần hỗ trợ. Từ các yêu cầu đó, chương này mô tả cách nhóm tổ chức hệ thống, chia các chức năng thành từng phân hệ, thiết kế cơ sở dữ liệu và xây dựng cơ chế xử lý các nghiệp vụ quan trọng. Nội dung được trình bày theo thứ tự từ kiến trúc tổng thể đến thiết kế chi tiết, giúp người đọc hình dung cách các thành phần phối hợp với nhau trước khi tìm hiểu mã nguồn.'
assert old.count(opening)==1
new=r'''\section{Mục tiêu của chương}
\label{sec:ch4-muc-tieu}
Chương này trình bày cách thiết kế UNIASSET từ các yêu cầu đã xác định ở Chương 3. Nội dung gồm mô hình hệ thống đề xuất, kiến trúc tổng thể, use case, dữ liệu, phân quyền và các luồng xử lý chính.

Thiết kế tập trung liên kết ngân sách, nhu cầu mua sắm, đấu thầu, hợp đồng và đơn đặt hàng với tiếp nhận, nghiệm thu, nhập kho và quản lý tài sản. Các sơ đồ kiến trúc, quy trình, tuần tự và mô hình dữ liệu làm rõ trách nhiệm của từng thành phần, là cơ sở cho phần hiện thực và kiểm thử ở các chương sau.

\section{Giới thiệu ứng dụng UNIASSET}
\label{sec:ch4-gioi-thieu-uniasseT}
\subsection{Tên và ý nghĩa}
UNIASSET là ứng dụng quản lý tài sản và mua sắm dành cho môi trường giáo dục đại học. Tên gọi được ghép từ hai thành phần:
\begin{itemize}
    \item \textbf{UNI:} gợi từ \textit{University} (trường đại học), thể hiện môi trường sử dụng mà đề tài hướng đến.
    \item \textbf{ASSET:} nghĩa là tài sản, thể hiện đối tượng quản lý cốt lõi là các thiết bị được định danh riêng.
\end{itemize}

Tên gọi thể hiện định hướng kết nối hoạt động mua sắm với quản lý từng thiết bị. Thông tin từ nhu cầu, lựa chọn nhà cung cấp, hợp đồng và nhập kho được liên kết với hồ sơ tài sản để tiếp tục theo dõi cấp phát, thu hồi, điều chuyển, sửa chữa và đánh giá tình trạng.

\subsection{Cách tổ chức sử dụng}
Ứng dụng được tổ chức thành hai cổng giao diện theo nhóm người dùng:
\begin{itemize}
    \item \textbf{Cổng nội bộ:} cán bộ nhà trường lập và xử lý hồ sơ mua sắm, theo dõi ngân sách, lựa chọn nhà cung cấp, quản lý hợp đồng, tiếp nhận và quản lý tài sản. Mỗi người thực hiện công việc theo đơn vị, quyền và nhiệm vụ được giao.
    \item \textbf{Cổng nhà cung cấp:} doanh nghiệp quản lý hồ sơ công ty theo quyền, đăng ký nhóm hàng, tham gia dự thầu và theo dõi hợp đồng, đơn hàng, giao nhận cùng các khoản thanh toán của công ty mình.
\end{itemize}

Hai cổng dùng chung dữ liệu nghiệp vụ và liên kết hồ sơ nguồn. Hệ thống tập trung thông tin, trạng thái, lịch sử và chứng từ để các bên tra cứu, phối hợp xử lý. Các khoản thanh toán được ghi nhận theo hợp đồng giấy và chứng từ chuyển tiền ngoài hệ thống, độc lập với tiến độ bàn giao thiết bị.
'''
s=old.replace(opening,new,1)
heading=r'\section{Kiến trúc tổng thể}'+'\n'+r'\label{sec:ch4-kien-truc}'
assert s.count(heading)==1
s=s.replace(heading,r'''\section{Mô hình hệ thống đề xuất}
\label{sec:ch4-kien-truc}
\subsection{Kiến trúc tổng thể}
\label{subsec:ch4-kien-truc-tong-the}''',1)
# Keep existing architecture images, use case inputs and labels unchanged.
assert s.count(r'\input{Components/main/chuong_4_usecases}')==1
assert s.count(r'\label{sec:ch4-dinh-huong}')==1
assert s.count(r'\label{sec:ch4-kien-truc}')==1
s=s.replace('sec:ch4-gioi-thieu-uniasseT','sec:ch4-gioi-thieu-uniasset')
(R/n).write_bytes(s.replace('\r\n','\n').replace('\n','\r\n').encode('utf-8'))
(O/'chuong_4.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),s.splitlines(True),fromfile=n+' (before)',tofile=n+' (after)')),encoding='utf-8')
(O/'verification-source.json').write_text(json.dumps({'changedSource':n,'addedSections':['Mục tiêu của chương','Giới thiệu ứng dụng UNIASSET'],'renamedSection':{'before':'Kiến trúc tổng thể','after':'Mô hình hệ thống đề xuất'},'existingLabelsPreserved':True,'imagesChanged':False},ensure_ascii=False,indent=2),encoding='utf-8')
print('Added chapter objective, application introduction and proposed-system heading; existing design content preserved.')
