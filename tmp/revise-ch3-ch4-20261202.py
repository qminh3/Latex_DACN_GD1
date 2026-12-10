from pathlib import Path
import hashlib
import json
import re

ROOT = Path('E:/BCDATN')
BACKUP = ROOT / 'backups/plain-language-ch3-ch4-20261202-182502'
changes = []

def read(relative):
    path = ROOT / relative
    data = path.read_bytes()
    if data != (BACKUP / relative).read_bytes():
        raise RuntimeError(f'File changed since backup: {relative}')
    return data.decode('utf-8-sig').replace('\r\n', '\n')

def paragraph(text, prefix, replacement):
    matches = re.findall(r'(?m)^' + re.escape(prefix) + r'[^\n]*', text)
    if len(matches) != 1:
        raise RuntimeError(f'Expected one paragraph: {prefix[:100]} ({len(matches)})')
    changes.append(prefix[:110])
    return text.replace(matches[0], replacement, 1)

def exact(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError(f'Expected one occurrence: {old[:100]} ({text.count(old)})')
    changes.append(old[:110])
    return text.replace(old, new, 1)

c3_path = 'Components/main/chuong_3.tex'
c3 = read(c3_path)
marker = r'\section{Hiện trạng và những vấn đề cần giải quyết}'
first = c3.index(marker)
second = c3.index(marker, first + len(marker))
end = c3.index(r'\section{Đối tượng sử dụng và phạm vi hệ thống}', second)
if c3[first:c3.index(r'\section{Khảo sát các hệ thống liên quan}', first)].strip() != c3[second:end].strip():
    raise RuntimeError('Repeated sections differ; inspect manually')
c3 = c3[:second] + c3[end:]
changes.append('Remove second identical current-state section and duplicate labels')
c3 = exact(c3, 'Chuỗi duyệt đúng L1--L3 của UNIASSET', 'Phê duyệt theo loại hồ sơ và thẩm quyền')
c3 = exact(c3, r'\subsection{Phạm vi và ranh giới dữ liệu}', r'\subsection{Phạm vi chức năng và dữ liệu}')
c3 = paragraph(c3, 'Hệ thống có hai cổng sử dụng:', 'Hệ thống có hai cổng sử dụng: cổng nội bộ dành cho cán bộ nhà trường và cổng doanh nghiệp dành cho nhà cung cấp. Các nhóm người dùng được xác định theo công việc và đơn vị phụ trách. Quyền xử lý một hồ sơ còn phụ thuộc vào nhiệm vụ được giao; chẳng hạn, một trưởng đơn vị không mặc nhiên được thẩm định hồ sơ thay cho Phòng Tài chính.')
c3 = paragraph(c3, 'Một doanh nghiệp có thể có nhiều tài khoản,', 'Một doanh nghiệp có thể có nhiều tài khoản, còn một loại sản phẩm có thể tương ứng với nhiều thiết bị thực tế. Ví dụ, danh mục có một sản phẩm máy tính nhưng khi nhập 10 máy, hệ thống cần quản lý 10 hồ sơ tài sản với mã riêng. Người dùng doanh nghiệp chỉ được xem hồ sơ của công ty mình; người dùng nội bộ xem và xử lý tài sản theo đơn vị, vị trí và quyền được giao.')
c3 = paragraph(c3, 'Các nghiệp vụ định khoản,', 'Hệ thống không thực hiện định khoản kế toán, lập sổ cái, chuyển tiền qua ngân hàng hoặc phát hành hóa đơn điện tử. Phần thanh toán chỉ ghi nhận lịch đến hạn, khoản đã trả ngoài hệ thống và chứng từ liên quan. Bất động sản, dự án xây dựng và quản lý vật tư tiêu hao chuyên sâu cũng nằm ngoài phạm vi. Quy trình mua sắm được trình bày trong báo cáo tập trung vào đấu thầu; các hồ sơ RFQ cũ chỉ được giữ để tra cứu và xử lý tương thích.')
c3 = paragraph(c3, 'Quy trình được xác định từ loại hồ sơ,', r'Quy trình phê duyệt phụ thuộc vào loại hồ sơ và đơn vị phụ trách. Với kế hoạch mua sắm, nhu cầu của đơn vị phải được trưởng đơn vị xem xét trước khi bộ phận QLTS tổng hợp. Kế hoạch sau đó được Phòng Tài chính thẩm định và Ban Giám hiệu phê duyệt, như Bảng~\ref{tab:c3-cap-duyet}. Phương án kết quả lựa chọn nhà cung cấp cũng đi qua hai cấp này. Những loại hồ sơ khác có quy trình xét duyệt riêng.')
c3 = paragraph(c3, 'Máy chủ phải kiểm tra lại trạng thái', 'Hệ thống chỉ cho phép người có thẩm quyền xử lý hồ sơ ở đúng bước đang chờ. Khi hồ sơ đã được người khác cập nhật, người xử lý cần xem lại nội dung mới trước khi quyết định. Các thao tác trả lại, từ chối hoặc rút hồ sơ phải lưu lý do. Đối với phương án kết quả đấu thầu, Ban Giám hiệu có thể trả về bước Tài chính; nếu cần sửa nhà cung cấp được đề xuất hoặc căn cứ lựa chọn, hồ sơ phải được trả về QLTS để hoàn thiện và trình lại.')
c3 = paragraph(c3, 'Kế hoạch được duyệt theo phương thức đấu thầu', 'Kế hoạch được duyệt theo phương thức đấu thầu là căn cứ tạo gói thầu. Hệ thống cần phân biệt số lượng đề nghị, số lượng được duyệt, số lượng đã đưa vào kế hoạch và phần còn có thể mua. Với đơn đặt hàng lập từ đề xuất, số lượng trong đơn nháp cũng được tính vào phần đã phân bổ; khi hủy nháp đúng điều kiện, số lượng này mới được sử dụng cho đơn khác. Tổng số lượng đặt không được vượt số lượng được duyệt, kể cả khi nhiều người cùng lập đơn.')
c3 = paragraph(c3, 'Ngân sách trong hệ thống phục vụ', 'Thông tin ngân sách phục vụ lập và theo dõi kế hoạch mua sắm. Khi sử dụng hoặc điều chỉnh hạn mức, hệ thống cần kiểm tra phần còn lại theo quy định của đơn vị. Số tiền dự toán và số tiền đã thanh toán là hai thông tin khác nhau, cần được trình bày riêng.')
c3 = paragraph(c3, 'Phê duyệt cuối đồng thời cập nhật kết quả,', 'Khi Ban Giám hiệu phê duyệt cuối, hệ thống ghi nhận kết quả lựa chọn, cập nhật các hồ sơ tham gia, tạo hợp đồng nháp và lưu lịch sử. Các thông tin này phải được ghi nhận đầy đủ cùng nhau; nếu có lỗi, hệ thống không được báo chốt thầu thành công. Gửi lại cùng một quyết định không được tạo thêm hợp đồng. Thông báo kết quả được gửi sau khi lưu thành công; lỗi gửi email không làm mất kết quả đã duyệt.')
c3 = paragraph(c3, 'Với luồng đấu thầu có kế hoạch nguồn', r'Với hợp đồng đấu thầu có kế hoạch nguồn và bảng hàng hợp lệ, khi cán bộ ghi nhận đã ký, hệ thống tạo một \textbf{đơn đặt hàng (PO) ở trạng thái nháp}. Cán bộ QLTS kiểm tra và phát hành đơn để nhà cung cấp thực hiện; đơn nháp chưa hiển thị trên cổng doanh nghiệp. Một đơn có thể chứa nhiều sản phẩm, mỗi sản phẩm có nhiều thiết bị và được giao thành nhiều đợt. Ví dụ, hợp đồng mua 10 máy tính và 2 máy in có thể dùng chung một PO. Với hợp đồng cũ thiếu dữ liệu nguồn, cán bộ cần kiểm tra hồ sơ trước khi tiếp tục, thay vì để hệ thống tự bổ sung giá hoặc số lượng.')
c3 = paragraph(c3, 'Đơn đã phát hành giữ nguyên căn cứ', 'Đơn đã phát hành sử dụng số lượng và giá đã được duyệt. Với PO kế hoạch được tạo từ hợp đồng đấu thầu, nhà trường có thể lập đợt giao sau khi phát hành mà không phải chờ nhà cung cấp bấm xác nhận. Nếu nhà cung cấp chưa phản hồi, hệ thống vẫn thể hiện đúng tình trạng đó. Các PO cũ hoặc đơn lập theo cách phân bổ khác được xử lý theo điều kiện tương ứng.')
c3 = paragraph(c3, 'Màn hình tiếp nhận cần trình bày chuỗi', 'Màn hình tiếp nhận cần hiển thị các bước giao hàng, lưu kho tạm, nghiệm thu và nhập kho trong cùng một đơn đặt hàng. Ở mỗi bước, người dùng nhìn thấy số lượng đã xử lý, phần còn lại và thao tác tiếp theo. Nếu chưa đủ điều kiện thực hiện, màn hình phải nêu rõ thông tin hoặc chứng từ cần bổ sung.')
c3 = exact(c3, r'\section{Đặc tả các trường hợp sử dụng trọng tâm}', r'\section{Các kịch bản nghiệp vụ tiêu biểu}')
c3 = paragraph(c3, 'Các trường hợp sử dụng dưới đây mô tả', r'Tám kịch bản dưới đây minh họa cách người dùng phối hợp để giải quyết những công việc chính, từ lập kế hoạch đến sử dụng tài sản. Mỗi kịch bản nêu tác nhân, điều kiện thực hiện, các bước chính, kết quả và tình huống cần lưu ý. Các mã UC-01--UC-08 được giữ để đối chiếu trong báo cáo. Sơ đồ use case theo nhóm chức năng được trình bày tại Mục~\ref{sec:ch4-usecases}; đặc tả chi tiết từng use case nằm ở Phụ lục~\ref{app:usecase-specifications}. Một kịch bản có thể đi qua nhiều use case, chẳng hạn quy trình lựa chọn nhà cung cấp bao gồm lập phương án, thẩm định và phê duyệt kết quả.')
c3 = exact(c3, 'Đặc tả UC-03: Phê duyệt kết quả và sinh hợp đồng', 'Kịch bản UC-03: Phê duyệt kết quả và sinh hợp đồng')
c3 = exact(c3, 'Đặc tả UC-05: Tiếp nhận và nhập kho một phần đợt giao', 'Kịch bản UC-05: Tiếp nhận và nhập kho một phần đợt giao')
c3 = exact(c3, '(5) Hệ thống chốt kết quả, bên thắng/thua, hợp đồng nháp, lịch sử và sự kiện thông báo trong cùng giao dịch.', '(5) Hệ thống ghi kết quả, cập nhật các bên tham gia, tạo hợp đồng nháp và lưu lịch sử. (6) Thông báo kết quả được gửi đến các bên liên quan.')
c3 = exact(c3, 'Lỗi ghi một phần bắt buộc: hoàn tác giao dịch.', 'Nếu không lưu đầy đủ kết quả và hợp đồng, hệ thống thông báo chưa hoàn tất để người dùng xử lý lại.')
c3 = exact(c3, 'Đối chiếu phương án, gói thầu, bên tham gia, hợp đồng, lịch sử và outbox sau thành công; thử sai quyền, gửi lặp và lỗi giữa giao dịch. Liên kết IT-03 ở Chương 7.', 'Sau phê duyệt có đúng một hợp đồng nháp, kết quả và lịch sử khớp nhau. Các trường hợp kiểm thử được trình bày ở Chương 7, kịch bản IT-03.')
c3 = exact(c3, '(6) Hệ thống tạo phiếu nhập, tài sản, liên kết nguồn và tiến độ trong một giao dịch.', '(6) Hệ thống tạo phiếu nhập và hồ sơ tài sản, đồng thời cập nhật tiến độ của đơn hàng.')
c3 = exact(c3, 'Gửi lại cùng yêu cầu không làm tăng lượng. Lỗi giữa giao dịch: hoàn tác các thay đổi liên quan.', 'Gửi lại cùng yêu cầu không được làm tăng số lượng đã nhập; nếu có lỗi, hệ thống không được tạo phiếu nhập hoặc tài sản thiếu thông tin nguồn.')
c3 = exact(c3, 'Với dữ liệu thử đặt 10, nhận 6, đạt 5, nhập 5: tạo 5 tài sản, không tạo cho máy lỗi hoặc hàng chưa giao; thử nhập lặp và hai yêu cầu cạnh tranh. Liên kết IT-05, IT-06 ở Chương 7.', 'PO đặt 10 máy, nhận 6, trong đó 5 máy đạt: nhập chính thức 5 máy và có đúng 5 hồ sơ tài sản. Phần chưa giao và máy lỗi được theo dõi riêng. Xem IT-05 và IT-06 ở Chương 7.')
c3 = exact(c3, 'hệ thống ghi nhận ký và tạo một PO nháp trong cùng giao dịch.', 'hệ thống ghi nhận đã ký và tạo một PO nháp; hai kết quả phải được lưu đầy đủ cùng nhau.')
c3 = exact(c3, 'Duyệt cuối tạo kết quả và hợp đồng nguyên tử.', 'Phê duyệt cuối phải ghi đầy đủ kết quả và hợp đồng nháp cùng nhau.')
c3 = exact(c3, 'gửi lại quyết định không enqueue trùng sự kiện.', 'gửi lại cùng quyết định không tạo trùng yêu cầu thông báo.')
c3 = paragraph(c3, 'Các yêu cầu dưới đây xác định cách đánh giá chất lượng.', 'Các yêu cầu phi chức năng mô tả chất lượng mà hệ thống cần đáp ứng bên cạnh các thao tác nghiệp vụ. Bảng dưới đây nêu yêu cầu và tiêu chí đánh giá tương ứng. Với chỉ tiêu cần đo như thời gian phản hồi, cần xác định trước mức chấp nhận, cấu hình và bộ dữ liệu dùng để đo; kết quả thực tế được trình bày riêng trong chương kiểm thử.')
c3 = c3.replace(r'\textbf{Minh chứng cần có}', r'\textbf{Tiêu chí đánh giá}')
nfr = {
'NFR-01': ('Phản hồi', 'Danh sách hỗ trợ tìm kiếm, lọc và phân trang; thao tác thông thường phản hồi trong thời gian phù hợp với mục tiêu đã đặt cho môi trường thử nghiệm.', 'Đo thời gian phản hồi và tỷ lệ lỗi trên bộ dữ liệu, mức tải xác định.'),
'NFR-02': ('Xử lý đồng thời', 'Nhiều người cùng thao tác không làm vượt số lượng được duyệt, nhập trùng hàng hoặc tạo trùng kết quả.', 'Số lượng và hồ sơ vẫn chính xác khi các yêu cầu trùng thời điểm.'),
'NFR-03': ('Xác thực', 'Chỉ tài khoản hợp lệ được sử dụng hệ thống; phiên hết hạn được làm mới theo điều kiện cho phép; đăng xuất hoặc khóa tài khoản phải chấm dứt quyền truy cập tương ứng.', 'Kiểm tra đăng nhập, làm mới phiên, đăng xuất và khóa tài khoản.'),
'NFR-04': ('Phân quyền', 'Người dùng chỉ xem và xử lý dữ liệu thuộc đơn vị, doanh nghiệp và nhiệm vụ được giao, kể cả khi truy cập trực tiếp API.', 'Tài khoản ngoài phạm vi không xem hoặc sửa được hồ sơ.'),
'NFR-05': ('Dữ liệu chính xác', 'Các cập nhật liên quan trong một nghiệp vụ phải cùng được lưu hoặc cùng được hủy khi có lỗi; tổng số lượng và số tiền khớp với hồ sơ nguồn.', 'Đối chiếu kết quả, hợp đồng, phiếu nhập và tài sản sau thao tác.'),
'NFR-06': ('Lịch sử xử lý', 'Những thao tác quan trọng lưu người thực hiện, thời điểm, quyết định và chứng từ để tra cứu về sau.', 'Tra được quá trình xử lý và nguồn hình thành tài sản.'),
'NFR-07': ('Dễ sử dụng', 'Giao diện tiếng Việt, trạng thái rõ ràng; thông báo lỗi chỉ ra thông tin cần sửa và bước tiếp theo.', 'Người dùng theo dõi được từ đơn hàng đến nhập kho, không nhầm hàng tạm với tài sản.'),
'NFR-08': ('Dễ bảo trì', 'Chức năng được tổ chức theo nhóm, dùng chung cơ chế xác thực và xử lý lỗi; thay đổi dữ liệu được quản lý theo phiên bản.', 'Xác định được phần cần sửa và các chức năng bị ảnh hưởng.'),
'NFR-09': ('Sao lưu và phục hồi', 'Cơ sở dữ liệu và tài liệu nghiệp vụ được sao lưu; có thể phục hồi để tiếp tục tra cứu và xử lý.', 'Phục hồi trên môi trường riêng, đối chiếu hồ sơ và tệp liên quan.'),
'NFR-10': ('Dịch vụ hỗ trợ', 'Lỗi lưu tệp hoặc gửi email được thông báo, lưu lại và xử lý phù hợp; không làm sai kết quả nghiệp vụ đã ghi nhận.', 'Phân biệt kết quả nghiệp vụ với tình trạng tệp và email.'),
}
for code, fields in nfr.items():
    pattern = r'(?m)^    ' + code + r' & .*? \\\\ \\hline$'
    row = '    ' + code + ' & ' + ' & '.join(fields) + r' \\ \hline'
    c3, count = re.subn(pattern, lambda m: row, c3)
    if count != 1:
        raise RuntimeError(f'NFR row not found: {code}')
c3 = exact(c3, r'\section{Truy vết yêu cầu và kịch bản kiểm chứng}', r'\section{Đối chiếu yêu cầu với kịch bản nghiệp vụ}')
c3 = paragraph(c3, r'Bảng~\ref{tab:c3-traceability} liên kết', r'Bảng~\ref{tab:c3-traceability} liên kết các nhóm yêu cầu với tám kịch bản tiêu biểu. Bảng giúp xác định mỗi yêu cầu được thể hiện ở công việc nào và cần kiểm tra kết quả gì. Cách tổ chức kiểm thử, môi trường và kết quả đạt hoặc chưa đạt được trình bày ở Chương 7.')
c3 = exact(c3, 'rollback nếu tạo PO lỗi', 'không ghi nhận ký thành công nếu chưa tạo được PO')
c3 = c3.replace(r'\textbf{Kịch bản trọng tâm}', r'\textbf{Nội dung cần đánh giá}')
c3 = paragraph(c3, 'Một kịch bản xuyên suốt nên dùng kế hoạch', 'Có thể minh họa toàn bộ quy trình bằng một kế hoạch mua hai mặt hàng với hai doanh nghiệp tham gia dự thầu. Sau khi duyệt kết quả, ký hợp đồng và phát hành PO, nhà cung cấp giao hàng thành hai đợt. Đợt đầu có một thiết bị không đạt để thể hiện cách theo dõi hàng lỗi và nhập phần đạt. Song song, nhà trường ghi nhận khoản tạm ứng và khoản thanh toán theo chứng từ giấy. Cuối cùng, một tài sản được cấp phát cho đơn vị sử dụng và tra cứu lại nguồn nhập. Tình huống đóng thiếu được trình bày trên hồ sơ riêng để phân biệt với trường hợp giao đủ.')
c3 = paragraph(c3, 'Các ca bảo mật và tranh chấp cần', 'Việc đánh giá cần bao gồm cả trường hợp hợp lệ và trường hợp bị từ chối, chẳng hạn tài khoản sai đơn vị, hồ sơ quá hạn hoặc số lượng vượt phần được phép. Chỉ kết luận hệ thống đáp ứng yêu cầu khi có kết quả kiểm tra tương ứng; các số liệu hiệu năng và mức giảm thao tác phải dựa trên phép đo thực tế.')
c3 = paragraph(c3, 'Chương này chuyển bài toán quản lý thiết bị', 'Chương này đã xác định các vấn đề cần giải quyết, nhóm người dùng, phạm vi chức năng và những quy trình chính của UNIASSET. Từ đó, các yêu cầu chức năng, quy tắc nghiệp vụ và yêu cầu chất lượng được mô tả để làm căn cứ thiết kế và kiểm thử. Tám kịch bản tiêu biểu minh họa cách các bộ phận phối hợp từ lập kế hoạch, lựa chọn nhà cung cấp, tiếp nhận hàng đến sử dụng tài sản.')

c4_path = 'Components/main/chuong_4.tex'
c4 = read(c4_path)
# Keep the user's opening and design-orientation section byte-for-byte in content.
c4_prefix = c4[:c4.index(r'\section{Kiến trúc tổng thể}')]
c4 = paragraph(c4, 'UNIASSET sử dụng một backend theo hướng', r'UNIASSET tổ chức phần xử lý phía máy chủ (backend) thành các mô-đun chạy trong cùng một ứng dụng. Cổng nội bộ và cổng doanh nghiệp gửi yêu cầu đến các API theo quyền của từng tài khoản. PostgreSQL lưu dữ liệu nghiệp vụ; Redis hỗ trợ quản lý phiên đăng nhập và làm mới phiên; S3/MinIO lưu tài liệu, hình ảnh và chứng từ. Hình~\ref{fig:ch4-architecture} trình bày các thành phần và cách chúng kết nối với nhau.')
c4 = paragraph(c4, r'Hình~\ref{fig:ch4-component-architecture} trình bày', r'Hình~\ref{fig:ch4-component-architecture} cho thấy cách chia công việc trong backend thành lớp nhận yêu cầu, lớp xử lý nghiệp vụ và lớp truy cập dữ liệu. Các lớp này cùng chạy trong một ứng dụng. Tùy chức năng, phần xử lý được viết trong controller, lớp TypeScript, model hoặc hàm SQL. Những công việc dùng chung như xác thực, lưu tệp và gửi email được các mô-đun sử dụng lại.')
c4 = paragraph(c4, 'Trong sơ đồ thành phần, các kết nối', 'Các kết nối thông báo trong sơ đồ hỗ trợ cập nhật cho người dùng sau khi có thay đổi nghiệp vụ. Thông báo trong ứng dụng và email được sử dụng theo cấu hình triển khai. Các thành phần xác thực, kiểm tra quyền, kết nối dữ liệu, lưu tệp và xử lý lỗi được dùng chung để các mô-đun có cách xử lý thống nhất.')
c4 = exact(c4, r'\subsection{Ranh giới mô-đun}', r'\subsection{Phân chia các mô-đun}')
c4 = c4.replace('database.', 'cơ sở dữ liệu.')
c4 = exact(c4, 'Quyền, validation và lỗi có thể nằm ở nhiều lớp; cần chỉ rõ trách nhiệm và test tích hợp.', 'Kiểm tra quyền, dữ liệu đầu vào và lỗi nằm ở nhiều lớp; cần phân công rõ trách nhiệm và kiểm thử phối hợp.')
c4 = exact(c4, 'Sự kiện được lưu cùng quyết định; SMTP lỗi không buộc đảo hồ sơ đã chốt.', 'Yêu cầu gửi email được lưu cùng quyết định; lỗi gửi thư không làm mất hồ sơ đã chốt.')
c4 = exact(c4, 'Cần worker, theo dõi trạng thái và xử lý trường hợp gửi chưa rõ kết quả.', 'Cần tiến trình gửi thư nền và theo dõi kết quả gửi.')
c4 = paragraph(c4, 'Backend được chia theo miền công việc:', 'Backend được chia theo nhóm công việc: xác thực và tổ chức; ngân sách và nhu cầu; kế hoạch; nhà cung cấp; đấu thầu; hợp đồng và PO; giao nhận; tài sản và vị trí; thông báo và báo cáo. Mỗi nhóm phụ trách các chức năng có liên quan, đồng thời có thể dùng dữ liệu của nhóm khác qua các thành phần xử lý chung.')
c4 = paragraph(c4, 'Một nghiệp vụ có thể sử dụng dữ liệu', 'Một nghiệp vụ có thể sử dụng dữ liệu của nhiều mô-đun. Ví dụ, nhập kho cần đọc bảng hàng hợp đồng và kết quả nghiệm thu, sau đó ghi phiếu nhập, tạo tài sản và lưu nguồn hình thành. Các bước cập nhật được đặt trong cùng một giao dịch, nghĩa là cùng được lưu khi thành công hoặc cùng được hủy khi có lỗi. Cơ sở dữ liệu dùng chung giúp thực hiện việc này thuận tiện hơn.')
c4 = exact(c4, r'\subsection{Các lớp xử lý và thành phần chung}', r'\subsection{Các lớp xử lý trong backend}')
c4 = paragraph(c4, 'Mã hiện tại kết hợp model sinh bằng GenDB,', r'Ứng dụng có cả model được sinh bằng GenDB và model được khai báo riêng. Controller nhận yêu cầu và gọi phần xử lý phù hợp; các hàm kiểm tra hoặc nghiệp vụ dùng chung được đặt trong \path{config/lib}. Cách tổ chức này cho phép tận dụng mã hiện có, đồng thời tách các quy tắc cần dùng ở nhiều chức năng.')
c4 = paragraph(c4, 'Trong sơ đồ thành phần, nhóm chức năng dùng chung', 'Các mô-đun cùng sử dụng cơ chế quản lý phiên, kiểm tra quyền, kết nối PostgreSQL, truy cập Redis, lưu tệp và chuyển đổi lỗi. Chẳng hạn, chức năng đấu thầu và nhập kho đều cần nhận diện người thao tác nhưng có điều kiện xử lý khác nhau. Phần dùng chung xác định người dùng; mô-đun nghiệp vụ kiểm tra người đó có được quyết định trên hồ sơ cụ thể hay không.')
c4 = paragraph(c4, 'Chẳng hạn, thành phần kết nối dữ liệu', 'Thành phần kết nối dữ liệu cung cấp cách bắt đầu và kết thúc giao dịch. Mô-đun quản lý PO quyết định đơn đã đủ điều kiện hoàn tất hay chưa bằng cách đối chiếu lượng hàng nhập và các vấn đề giao nhận. Tương tự, một người thuộc Phòng Tài chính chỉ được thẩm định khi hồ sơ đang chờ đúng bước và nằm trong phạm vi được giao.')
c4 = exact(c4, r'\subsection{Liên kết giữa các miền chức năng}', r'\subsection{Liên kết giữa các nhóm chức năng}')
c4 = paragraph(c4, r'Hình~\ref{fig:ch4-component-architecture} phân chia', r'Sơ đồ kiến trúc trình bày chín nhóm thành phần theo công việc xử lý, còn bộ sơ đồ use case chia chức năng người dùng thành sáu nhóm chính. Một số thành phần như xác thực, thông báo và báo cáo phục vụ nhiều nhóm chức năng. Bảng~\ref{tab:ch4-functional-boundaries} trình bày nhiệm vụ và dữ liệu trao đổi của các thành phần đó.')
c4 = exact(c4, 'email là tác dụng sau giao dịch qua cơ chế outbox.', 'yêu cầu gửi email được lưu để xử lý sau khi nghiệp vụ thành công.')
c4 = paragraph(c4, 'Đầu ra của một miền trở thành đầu vào', 'Thông tin đã được xác nhận ở bước trước được sử dụng cho bước tiếp theo. Ví dụ, kết quả lựa chọn nhà cung cấp cung cấp công ty và giá trúng thầu cho hợp đồng; kết quả nghiệm thu cung cấp số lượng đạt cho phiếu nhập; tài sản đã nhập được chọn để cấp phát. Tên hàng và giá tại thời điểm chốt được lưu theo hồ sơ, giúp tra cứu lại đúng nội dung đã thỏa thuận dù danh mục sau này thay đổi.')
c4 = exact(c4, r'\subsection{Quyền chức năng và quyền theo ngữ cảnh}', r'\subsection{Quyền thao tác và phạm vi dữ liệu}')
c4 = paragraph(c4, 'Người dùng nội bộ và doanh nghiệp được nhận diện riêng.', r'Hệ thống phân biệt tài khoản nội bộ với tài khoản doanh nghiệp ngay từ bước xác thực. Khi nhận một yêu cầu, backend kiểm tra quyền sử dụng chức năng, sau đó kiểm tra tài khoản, đơn vị, doanh nghiệp, hồ sơ và nhiệm vụ được phân công. Trong đấu thầu, cán bộ QLTS thuộc Phòng Quản trị cơ sở vật chất (\texttt{P-QT-CSVC}) chuẩn bị hồ sơ; người có thẩm quyền thuộc Phòng Tài chính (\texttt{P-TC}) thẩm định; Ban Giám hiệu phê duyệt cuối. Vai trò quản trị kỹ thuật chỉ phục vụ quản trị hệ thống, không tự cấp quyền quyết định đấu thầu.')
c4 = paragraph(c4, 'Đối với nghiệm thu, người thao tác', 'Người lập hoặc xác nhận nghiệm thu phải có phân công còn hiệu lực. Với cổng doanh nghiệp, backend xác định công ty từ tài khoản đăng nhập rồi giới hạn các hồ sơ được xem. Cùng một nguyên tắc được áp dụng khi tải tài liệu: đổi mã hợp đồng hoặc mã tệp trong yêu cầu không cho phép xem dữ liệu của công ty khác.')
c4 = paragraph(c4, r'Hình~\ref{fig:ch4-flow-purchase} trình bày', r'Hình~\ref{fig:ch4-flow-purchase} trình bày các bước chính từ kế hoạch mua sắm đến tài sản được đưa vào quản lý. Mũi tên cho biết thứ tự công việc; quan hệ lưu trữ giữa các đối tượng được giải thích riêng ở phần thiết kế dữ liệu.')
c4 = paragraph(c4, 'QLTS lập phương án từ hồ sơ đạt sơ tuyển,', 'QLTS lập phương án từ hồ sơ đạt sơ tuyển, báo giá hợp lệ và lý do lựa chọn. Khi trình, hệ thống lưu nội dung làm căn cứ để Tài chính và Ban Giám hiệu xét duyệt. Lần phê duyệt cuối cập nhật phương án, gói thầu, hồ sơ các bên tham gia, hợp đồng nháp và lịch sử trong cùng một giao dịch. Yêu cầu gửi email cũng được lưu cùng quyết định để xử lý sau. Nếu một cập nhật bắt buộc thất bại, toàn bộ giao dịch được hủy để tránh có kết quả trúng thầu nhưng thiếu hợp đồng.')
c4 = paragraph(c4, 'Trạng thái nghiệp vụ của PO được phân biệt', 'Trang PO hiển thị riêng trạng thái đơn hàng, tiến độ nhập kho và phản hồi của nhà cung cấp. Ví dụ, đơn đã phát hành có thể mới nhập một phần; nhà cung cấp chưa bấm xác nhận vẫn được hiển thị là chưa phản hồi. Với PO kế hoạch đấu thầu, QLTS có thể lập đợt giao sau khi phát hành. Tiến độ nhập được tính từ chứng từ thực tế, không được suy ra chỉ từ trạng thái đơn.')
c4 = paragraph(c4, 'Một hợp đồng trong luồng đơn kế hoạch', 'Với luồng đấu thầu hiện tại, hệ thống tạo một PO kế hoạch cho hợp đồng; PO có nhiều dòng sản phẩm và nhiều đợt giao. Dữ liệu vẫn lưu các dòng hàng riêng để tính số lượng đã giao, đã nhập và còn thiếu. Những đơn phân bổ hoặc hợp đồng lịch sử được giữ theo quan hệ nguồn tương ứng.')
c4 = paragraph(c4, r'Hình~\ref{fig:ch4-sequence-stock} mô tả', r'Hình~\ref{fig:ch4-sequence-stock} mô tả quá trình xác nhận nhập kho trong kịch bản UC-05. Backend kiểm tra người thao tác, phần nghiệm thu đạt còn lại và kho nhận, sau đó tạo phiếu nhập cùng các tài sản liên quan trong một giao dịch. Tài liệu được lưu qua dịch vụ tệp; nếu nghiệp vụ thất bại, tệp mới được xử lý theo cơ chế dọn dẹp riêng. Email được gửi sau khi dữ liệu đã lưu thành công.')
c4 = exact(c4, r'\subsection{Đóng thiếu và bảo toàn dữ liệu nguồn}', r'\subsection{Đóng PO thiếu hàng theo thỏa thuận}')
c4 = paragraph(c4, 'Phần đóng thiếu được lưu cùng hồ sơ PO,', 'Hồ sơ đóng thiếu lưu số lượng đặt ban đầu, số lượng đã nhập và số lượng hủy theo từng dòng, kèm lý do, chứng từ thỏa thuận, người thực hiện và thời điểm. Hệ thống chỉ cho đóng khi đã xử lý xong hàng lưu kho tạm và các vấn đề giao nhận. Ví dụ, PO đặt 10 máy, nhập 8 máy và thống nhất hủy 2 máy thì vẫn giữ lượng đặt gốc là 10, lượng nhập là 8 và lượng hủy là 2.')
c4 = paragraph(c4, 'Mô hình dữ liệu được trình bày theo hai mức.', 'Mô hình dữ liệu được trình bày theo hai mức. Mức khái niệm xác định các đối tượng của bài toán, như hợp đồng, đơn hàng và tài sản. Mức bảng xác định các cột, khóa và liên kết dùng để lưu những đối tượng đó. Phần này sử dụng các sơ đồ ERD của nhóm, đồng thời đối chiếu tên đối tượng với tên bảng đang dùng trong mã nguồn.')
c4 = exact(c4, 'Cardinality chỉ mô tả cấu trúc dữ liệu, còn điều kiện trạng thái và phạm vi được kiểm tra thêm ở nghiệp vụ.', 'Số lượng quan hệ cho biết một bản ghi có thể gắn với bao nhiêu bản ghi khác; điều kiện trạng thái và quyền xử lý được kiểm tra thêm ở lớp nghiệp vụ.')
c4 = paragraph(c4, 'Trong hình, (*) liên kết qua dòng nghiệm thu đạt;', r'Trong hình, (*) chỉ liên kết qua dòng nghiệm thu đạt; (**) chỉ liên kết qua dòng phiếu nhập và bảng lưu nguồn. Mỗi đợt giao có tối đa một hồ sơ lưu kho tạm, được bảo đảm bằng ràng buộc duy nhất trên \path{warehouse_custody_records.batch_id}. Một hồ sơ nghiệm thu có nhiều dòng hàng. Khi nhập chính thức, hệ thống liên kết dòng đạt với dòng phiếu nhập và các tài sản được tạo. Dòng PO được lưu tại \path{contract_execution_order_items}, giúp giữ số lượng và giá theo bảng hàng hợp đồng.')
c4 = paragraph(c4, 'Danh sách trên phục vụ giải thích thiết kế,', r'Các bảng được lựa chọn để giải thích những quan hệ chính của hệ thống. Từ điển dữ liệu ở phần sau trình bày thuộc tính quan trọng của từng đối tượng; tập lệnh thay đổi cơ sở dữ liệu lưu đầy đủ ràng buộc và chỉ mục. Nguồn mã dùng để đối chiếu được liệt kê tại Phụ lục~\ref{app:data-source}.')
c4 = exact(c4, r'\subsection{Lược đồ PostgreSQL và phương pháp Database-first}', r'\subsection{Cấu trúc PostgreSQL và phương pháp Database-first}')
c4 = paragraph(c4, 'Trong hướng Database-first,', 'Theo phương pháp Database-first, cấu trúc cơ sở dữ liệu PostgreSQL được xác định trước, sau đó dùng để tạo model trong ứng dụng. Model là lớp biểu diễn bảng và thuộc tính để mã TypeScript đọc, ghi dữ liệu. ERD giải thích các đối tượng và quan hệ; tập lệnh thay đổi có phiên bản (migration) ghi cụ thể phần thêm, sửa bảng, cột, chỉ mục, ràng buộc hoặc hàm SQL. Khi cấu trúc thay đổi, các phần này cần được cập nhật đồng bộ.')
c4 = paragraph(c4, 'GenDB hỗ trợ đọc metadata', 'GenDB đọc thông tin cấu trúc PostgreSQL và sinh model TypeScript cho những bảng được chọn. Những vùng dành cho mã tùy chỉnh giữ kiểu dữ liệu hoặc phương thức bổ sung khi sinh lại. Danh sách đăng ký model giúp ứng dụng nhận biết các bảng được sử dụng. Một số model của phần thực hiện hợp đồng được khai báo riêng để đáp ứng cách xử lý của nhóm chức năng này.')
c4 = paragraph(c4, 'Việc sinh model giải quyết ánh xạ cấu trúc,', r'Sinh model giúp đồng bộ tên trường và kiểu dữ liệu, nhưng quy tắc nghiệp vụ vẫn do nhóm xây dựng. Sau khi sinh lại, cần kiểm tra các thuộc tính thay đổi và giữ phần mã tùy chỉnh. Ví dụ, thêm hạn giao trên hợp đồng còn đòi hỏi kiểm tra cách nhập ngày, quyền sửa và cách hiển thị sớm hoặc trễ hạn. Các bước dùng công cụ được trình bày ở Chương~\ref{chap:hien-thuc}.')
c4 = paragraph(c4, 'Đối với nghiệp vụ nhiều bước,', 'Một nghiệp vụ có nhiều lệnh đọc và ghi phải truyền cùng đối tượng giao dịch cho những model được gọi. Nếu một lệnh ghi chạy ngoài giao dịch, dữ liệu của lệnh đó có thể đã được lưu dù các bước còn lại thất bại. Ràng buộc tại cơ sở dữ liệu bảo đảm khóa, liên kết và giá trị duy nhất; lớp nghiệp vụ kiểm tra thêm quyền, thời hạn và số lượng còn được xử lý.')
c4 = c4.replace('cùng transaction.', 'cùng giao dịch.')
c4 = exact(c4, 'Phân biệt commit dữ liệu với tác dụng ngoài database và xử lý thất bại tương ứng.', 'Phân biệt việc lưu dữ liệu với lưu tệp hoặc gửi thư để xử lý lỗi phù hợp.')
c4 = paragraph(c4, 'Trong các nghiệp vụ hợp đồng, danh sách', 'Khi nhiều người cùng xử lý một hồ sơ, backend khóa các bản ghi cần cập nhật để tránh sử dụng cùng số lượng hai lần. Các nhóm dữ liệu được khóa theo thứ tự thống nhất; trong mỗi nhóm, các ID được loại trùng và sắp tăng dần trước khi khóa. Cách này hạn chế tình huống hai giao dịch giữ khóa chéo nhau. Sau khi chờ khóa, hệ thống kiểm tra lại trạng thái và quyền trước khi ghi.')
c4 = paragraph(c4, r'Mã \path{contract-execution-locks.ts}', 'Giao dịch hợp đồng sử dụng mức cô lập Read Committed: mỗi câu lệnh đọc dữ liệu đã được giao dịch khác xác nhận tại thời điểm thực hiện. Với dữ liệu cần giữ ổn định trong lúc cập nhật, hệ thống dùng khóa bản ghi. Khi gặp khóa chéo (deadlock) hoặc xung đột cần thực hiện lại, backend thử lại số lần giới hạn. Vòng thử lại chỉ bao gồm các thao tác cơ sở dữ liệu; gửi email hoặc lưu tệp không được tự động lặp theo để tránh phát sinh tác dụng trùng.')
c4 = exact(c4, r'\subsection{Phiên bản và chống lặp}', r'\subsection{Kiểm tra phiên bản và ngăn ghi trùng}')
c4 = paragraph(c4, 'Revision kiểm soát', 'Số phiên bản hồ sơ (revision) giúp phát hiện trường hợp người dùng đang xem dữ liệu cũ. Mã yêu cầu cùng dấu kiểm tra nội dung giúp nhận biết một thao tác được gửi lại, chẳng hạn khi người dùng bấm hai lần hoặc trình duyệt thử lại sau lỗi mạng. Khi kết hợp với ràng buộc duy nhất, hai cơ chế này ngăn tạo thêm hợp đồng, ghi nhận tiền hoặc nhập hàng trùng. Nếu nội dung đã thay đổi, người dùng phải tải lại và kiểm tra trước khi tiếp tục.')
c4 = paragraph(c4, 'Refresh token được lưu', 'Khi mã truy cập hết hạn, giao diện gửi yêu cầu làm mới phiên để người dùng không phải đăng nhập lại trong thời hạn cho phép. Refresh token được lưu trong cookie; Redis lưu thông tin đã băm để kiểm tra phiên. Backend kiểm tra lại tài khoản và tình trạng phiên trước khi cấp mã mới. Khi nhiều yêu cầu cùng hết hạn, giao diện thực hiện một lần làm mới chung rồi gửi lại các yêu cầu phù hợp. Đăng xuất hoặc đổi tài khoản sẽ dừng việc sử dụng phản hồi của phiên cũ.')
c4 = paragraph(c4, 'Tệp được lưu trên dịch vụ đối tượng;', 'Tài liệu được lưu tại S3/MinIO; cơ sở dữ liệu lưu tên, loại tệp, thông tin liên quan và hồ sơ sở hữu. Khi tải lên, backend kiểm tra định dạng, kích thước và quyền theo từng loại chứng từ. Khi tải xuống, hệ thống kiểm tra lại quyền trước khi cấp đường dẫn. Nếu lưu nghiệp vụ thất bại, tệp vừa tải được dọn dẹp theo cơ chế của chức năng để hạn chế tệp không gắn với hồ sơ.')
c4 = exact(c4, r'\subsection{Outbox và worker}', r'\subsection{Hàng đợi gửi email}')
c4 = paragraph(c4, 'Giao dịch nghiệp vụ ghi sự kiện', 'Yêu cầu gửi email được lưu trong bảng hàng đợi (outbox) cùng giao dịch nghiệp vụ. Một tiến trình nền (worker) nhận từng yêu cầu, gửi thư qua SMTP rồi lưu trạng thái và lỗi nếu có. Việc tách này giúp hồ sơ đã duyệt vẫn giữ nguyên khi dịch vụ email tạm thời không hoạt động. Tiến trình nền phải được chạy trong môi trường triển khai; các lần gửi thất bại hoặc chưa xác định được kết quả cần được theo dõi trước khi gửi lại.')
c4 = paragraph(c4, 'Người dùng mở từng đợt để thấy', 'Trong trang PO, mỗi đợt giao hiển thị số lượng thực nhận, kết quả nghiệm thu và lượng nhập chính thức. Mỗi khối có phần còn lại, điều kiện cần đáp ứng và nút thực hiện bước tiếp theo. Thông tin vận chuyển tùy chọn được thu gọn khi không cần. Giao diện chỉ hiển thị thao tác phù hợp với quyền và trạng thái được trả về; backend vẫn kiểm tra lại khi người dùng thực hiện.')
c4 = paragraph(c4, 'Một backend và một lược đồ dùng chung', 'Việc dùng một backend và một cơ sở dữ liệu giúp xử lý các nghiệp vụ liên quan thuận tiện hơn, nhưng các mô-đun cần phối hợp khi thay đổi cấu trúc dữ liệu. ORM kết hợp hàm SQL tận dụng mã hiện có, đồng thời đòi hỏi thống nhất cách kiểm tra quyền và trả lỗi. Các bảng bổ sung phục vụ lưu đối tượng nghiệp vụ hoặc lịch sử cần thiết; những chỉ số tính được từ dữ liệu đã có được tổng hợp khi truy vấn.')
c4 = paragraph(c4, 'Thiết kế tập trung vào quản lý thiết bị', 'Thiết kế tập trung vào mua sắm, tiếp nhận và quản lý thiết bị. Phần thanh toán theo dõi thời hạn, khoản thực trả và chứng từ giấy, tách khỏi tiến độ giao nhận; hệ thống không thực hiện nghiệp vụ kế toán chuyên sâu hoặc chuyển tiền. Các quyết định thiết kế là cơ sở xây dựng chức năng, còn kết quả kiểm thử ở chương sau dùng để đánh giá mức đáp ứng thực tế.')
assert c4.startswith(c4_prefix), 'User opening changed'

uc_path = 'Components/main/chuong_4_usecases.tex'
uc = read(uc_path)
uc = paragraph(uc, 'Các hình trong phần này sử dụng', 'Bộ sơ đồ use case của nhóm gồm một hình tổng quan và bảy hình chi tiết. Hình tổng quan chia hệ thống thành sáu nhóm chức năng chính cùng các chức năng dùng chung. Phần kho và tài sản được trình bày bằng hai hình: tiếp nhận--nhập kho và cấp phát--điều chuyển--sử dụng, để mỗi hình dễ theo dõi hơn.')
uc = paragraph(uc, 'Mỗi use case chi tiết được đặc tả', r'Mỗi use case được mô tả bằng tác nhân, kích hoạt, tiền điều kiện, luồng chính, luồng thay thế, ngoại lệ và hậu điều kiện. Toàn bộ 75 bảng đặc tả nằm tại Phụ lục~\ref{app:usecase-specifications}, gồm 4 chức năng dùng chung và 71 chức năng trên các hình chi tiết. Mã UC-C dành cho chức năng chung, UC-M1 đến UC-M6 dành cho các nhóm chức năng; phần tiếp nhận và phần sử dụng tài sản cùng thuộc UC-M6. Tám kịch bản UC-01--UC-08 tại Mục~\ref{sec:c3-use-cases} minh họa quy trình đi qua nhiều chức năng, giúp đặt các use case vào công việc thực tế.')
uc = uc.replace('miền chức năng', 'nhóm chức năng').replace('miền nghiệp vụ', 'nhóm nghiệp vụ').replace('các miền', 'các nhóm chức năng').replace('miền kho--tài sản', 'nhóm kho--tài sản')
uc = exact(uc, 'Đặc tả UC-01 tại Chương 3 mô tả đầy đủ luồng này;', 'Kịch bản UC-01 tại Chương 3 minh họa luồng xử lý này;')
uc = exact(uc, r'\subsection{Liên kết sơ đồ với đặc tả trọng tâm ở Chương 3}', r'\subsection{Liên kết sơ đồ với các kịch bản ở Chương 3}')
uc = paragraph(uc, 'Bộ sơ đồ bao quát nhiều mục tiêu', r'Một kịch bản nghiệp vụ có thể liên quan đến nhiều use case. Chẳng hạn, UC-03 ở Chương 3 minh họa quá trình lập phương án, thẩm định, phê duyệt và tạo hợp đồng; phụ lục đặc tả riêng các mục tiêu tương ứng tại UC-M4-07, UC-M4-09, UC-M4-11 và UC-M4-12. Bảng~\ref{tab:ch4-uc-trace} giúp đối chiếu các kịch bản với sơ đồ của từng nhóm chức năng.')
uc = exact(uc, r'\textbf{Đặc tả} & \textbf{Sơ đồ liên quan}', r'\textbf{Kịch bản} & \textbf{Sơ đồ liên quan}')
uc = paragraph(uc, 'Như vậy, mục đặc tả ở Chương 3', 'Chương 3 trình bày công việc và yêu cầu của người dùng; các sơ đồ trong chương này thể hiện người tham gia và chức năng họ sử dụng; phụ lục mô tả chi tiết từng use case. Các sơ đồ quy trình và tuần tự ở phần sau giải thích cách các thành phần phối hợp để thực hiện những chức năng đó.')

dict_path = 'Components/main/chuong_4_data_dictionary.tex'
dd = read(dict_path)
dd = paragraph(dd, 'Phần này chọn các đối tượng', 'Phần này trình bày các đối tượng dữ liệu chính trong quy trình mua sắm và quản lý tài sản. Tên thuộc tính được ghi theo tên cột PostgreSQL; mã TypeScript có thể sử dụng tên tương ứng theo cách viết camelCase. Mỗi bảng nêu thuộc tính, kiểu dữ liệu và ý nghĩa. Các thông tin tạo, cập nhật và người thực hiện giúp tra cứu lịch sử hồ sơ; ràng buộc chi tiết được quản lý trong tập lệnh thay đổi cơ sở dữ liệu.')
dd = dd.replace('cửa sổ tiếp nhận hồ sơ', 'khoảng thời gian nhận hồ sơ').replace('Cửa sổ nhận hồ sơ', 'Thời gian nhận hồ sơ')

app_path = 'appendices/dac_ta_usecase.tex'
app = read(app_path)
app = paragraph(app, 'Các mã UC-C-01', r'Các mã UC-C-01--UC-C-04 dành cho chức năng dùng chung. Các mã UC-M1 đến UC-M6 thuộc sáu nhóm chức năng chính; tiếp nhận và sử dụng tài sản là hai phần của nhóm kho--tài sản. Tám kịch bản UC-01--UC-08 tại Mục~\ref{sec:c3-use-cases} minh họa quy trình đi qua nhiều chức năng. Các bảng trong phụ lục đặc tả riêng từng use case tham gia các quy trình đó.')

pending = {c3_path:c3, c4_path:c4, uc_path:uc, dict_path:dd, app_path:app}
for relative in pending:
    if (ROOT/relative).read_bytes() != (BACKUP/relative).read_bytes():
        raise RuntimeError(f'Concurrent edit: {relative}')
for relative, text in pending.items():
    original = (BACKUP/relative).read_bytes()
    newline = '\r\n' if b'\r\n' in original else '\n'
    bom = b'\xef\xbb\xbf' if original.startswith(b'\xef\xbb\xbf') else b''
    (ROOT/relative).write_bytes(bom + text.replace('\n',newline).encode('utf-8'))

report = {'backup':str(BACKUP),'files':list(pending),'changes':changes,
          'chapter4_user_opening_preserved':True,
          'usecase_detail_files_changed':False}
(ROOT/'tmp/plain-language-ch3-ch4-change-log.json').write_text(json.dumps(report, ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'files_changed':len(pending),'targeted_edits':len(changes),'backup':str(BACKUP)},ensure_ascii=False))
