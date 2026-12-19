# Lời thuyết trình UNIASSET — bản điều chỉnh

Đối chiếu với PDF “Đồ án tốt nghiệp hk261.pdf” gồm 46 trang. Số trang dưới đây là thứ tự trang PDF, không phải số ở góc slide. Đây là bản lời nói và đề xuất sửa nội dung; chưa chỉnh sửa PDF hoặc Canva.

## 1. Những điểm cần sửa trên slide trước khi sử dụng script

| Trang PDF | Điều chỉnh |
| --- | --- |
| 6 | Khuyến nghị chuyển thành “Khó khăn cần giải quyết”, trình bày ba vấn đề: hồ sơ phân tán, khó theo dõi tiến độ, khó truy vết thiết bị. Số chi giáo dục toàn ngành không phản ánh giá trị tài sản đại học. Bỏ ước tính “hàng trăm nghìn tỷ” nếu chưa có nguồn. Bản lời nói này không sử dụng các số liệu đó. |
| 8, 9, 34, 39 | Thống nhất phạm vi đã xác định: theo dõi gói thầu và ghi nhận kết quả lựa chọn nhà cung cấp thực hiện bên ngoài. Bỏ lời mô tả tổ chức đấu thầu và nộp hồ sơ trực tuyến trong phạm vi bảo vệ. Sơ đồ cần điều chỉnh tương ứng; không chỉ sửa lời nói. |
| 11–16 | Bỏ các kết luận chưa có đối chứng như “tối ưu”, “chuyên sâu”, “đảm bảo pháp lý”, “thị trường thiếu”. Đổi “Khoảng trống nghiên cứu” thành “Nhu cầu đặt ra cho UNIASSET” nếu chưa có bằng chứng khảo sát đủ rộng. Không mặc định sản phẩm khác thiếu chức năng chỉ vì tài liệu công khai chưa mô tả. |
| 13 | Thay “phụ thuộc ngưỡng giá trị” bằng “phụ thuộc loại hồ sơ và thẩm quyền” nếu chưa chứng minh cơ chế cấu hình ngưỡng trong bản hiện thực. |
| 23 | React Router DOM → TanStack Router. Bổ sung TanStack Query nếu cần mô tả quản lý dữ liệu gọi API. Ẩn nút trên giao diện là hỗ trợ sử dụng; backend vẫn kiểm tra quyền. |
| 26–27 | Thống nhất kiến trúc Modular Monolith, tổ chức phân lớp. MVC, SOA và Event-Driven không phải ba lựa chọn hoàn toàn tương đương; không nên dùng bảng so sánh hiện tại làm căn cứ quyết định. |
| 29 | “client-service” → “client–server”; “nền tản” → “nền tảng”. Có thể ẩn trang này vì trang 28 đã thể hiện quan hệ client–server. |
| 30–39 | Trang 30 là dashboard, trang 31 mới là mua sắm. Trang 35 là hợp đồng; trang 36 là kho và cấp phát, không trùng nhau. Trang 37 và 38 lặp cùng sơ đồ tài sản, luân chuyển và sửa chữa; giữ một trang. |
| 33 | Rà soát sơ đồ ngân sách theo mô hình nguồn vốn đã cập nhật. Không trình bày ngân sách năm, thu chi hoặc kế toán nếu không thuộc phạm vi phiên bản bảo vệ. |
| 35 | Đổi “Quản lý hóa đơn và yêu cầu thanh toán” thành “Theo dõi lịch và ghi nhận thanh toán theo hợp đồng giấy” nếu phù hợp bản hiện thực. Phân biệt nhập kho chính thức với xuất kho cấp phát. |
| 41 | Sơ đồ còn ghi Firebase Cloud Messaging; chỉ giữ nếu chứng minh được chức năng đang sử dụng. Thống nhất mô tả email qua hàng đợi và Mailpit trong môi trường thử nghiệm. Socket.IO phục vụ thông báo trên ứng dụng, khác với email. |
| 43 | Hiện lặp bảng kiến trúc ở trang 26. Thay bằng luồng demo, ảnh giao diện hoặc sơ đồ triển khai thực tế. |
| Sau 43 | Thêm trang “Đánh giá hệ thống”: kết quả kiểm thử và giới hạn kiểm chứng. Hiện PDF chưa có phần này dù mục lục đã liệt kê. |
| Sau 44 | Trang 44 mới là trang chuyển phần “Tổng kết”. Thêm hai trang nội dung: “Kết quả đạt được”; “Hạn chế và hướng phát triển”. |

## 2. Phân bổ thời gian

| Phần | Thời gian dự kiến |
| --- | --- |
| Mở đầu và tổng quan | 3 phút |
| Khảo sát hệ thống liên quan | 1 phút 30 giây |
| Phân tích yêu cầu | 1 phút 30 giây |
| Công nghệ sử dụng | 1 phút |
| Thiết kế hệ thống | 3 phút |
| Hiện thực và demo | 6 phút, gồm khoảng 5 phút demo |
| Đánh giá hệ thống | 1 phút 30 giây |
| Kết quả, hạn chế và kết thúc | 1 phút 30 giây |
| Dự phòng chuyển màn hình | 1 phút |
| Tổng | 20 phút |

Đây là ngân sách thời gian để tập trình bày. Cần bấm giờ khi đọc thử; không suy ra thời lượng chỉ từ số trang. Các trang chuyển phần không đọc lại tiêu đề dài. Đưa phần lớn sơ đồ use case vào trang dự phòng, không lướt liên tục mười sơ đồ trong bài nói chính.

## 3. Lời nói theo thứ tự trang

### Trang 1 — Mở đầu

Kính chào quý Thầy Cô trong Hội đồng. Nhóm em gồm Chắng Quang Minh, Lê Nguyễn Tường Linh và Hoàng Minh Hiếu, dưới sự hướng dẫn của thầy Nguyễn Thanh Tùng. Sau đây, nhóm em xin trình bày đề tài UNIASSET — Hệ thống quản lý tài sản và mua sắm tích hợp cho trường đại học.

### Trang 2 — Nội dung

Bài trình bày gồm tám phần. Nhóm em bắt đầu từ bài toán và yêu cầu, sau đó trình bày thiết kế, hiện thực và demo; cuối cùng là kết quả đánh giá cùng những hạn chế còn lại.

### Trang 3 — Chuyển phần

Trước hết là bối cảnh và mục tiêu của đề tài.

### Trang 4 — Bối cảnh

Trong trường đại học, thiết bị được sử dụng tại nhiều khoa, phòng và phòng thí nghiệm. Việc mua một thiết bị liên quan đến nhiều bộ phận, còn việc quản lý tiếp tục diễn ra sau khi mua, thông qua cấp phát, điều chuyển và sửa chữa. Vì vậy, cần liên kết hồ sơ mua sắm với thông tin của từng thiết bị trong quá trình sử dụng.

### Trang 5 — Vấn đề đặt ra

Bài toán nhóm em hướng đến có ba khó khăn chính: thông tin phân tán, khó theo dõi tiến độ xử lý và khó truy vết lịch sử thiết bị. Chẳng hạn, một đơn hàng đặt mười máy tính nhưng mới tiếp nhận bảy máy. Cán bộ cần biết ba máy còn thiếu ở bước nào, đồng thời tra cứu được bảy máy đã nhận đang ở kho hay đã cấp phát cho đơn vị sử dụng.

Đây là ví dụ minh họa nghiệp vụ, không phải số liệu của một cuộc khảo sát thực tế.

### Trang 6 — Sau khi thay nội dung số liệu

Từ ví dụ này, hệ thống cần trả lời được ba câu hỏi: hồ sơ đang ở bước nào, số lượng đã tiếp nhận và nhập kho là bao nhiêu, và mỗi thiết bị có nguồn gốc cùng lịch sử sử dụng như thế nào. Đây cũng là cơ sở để nhóm em xác định phạm vi của UNIASSET.

Có thể ẩn trang này nếu nội dung đã được trình bày đủ ở trang 5.

### Trang 7 — Mục tiêu tổng quát

Mục tiêu của đề tài là xây dựng ứng dụng web giúp cán bộ quản lý tập trung hồ sơ mua sắm và tài sản. Trọng tâm là liên kết dữ liệu, theo dõi trạng thái xử lý và tra cứu lịch sử theo từng thiết bị.

### Trang 8 — Mục tiêu chức năng

Hệ thống gồm ba nhóm chức năng chính. Nhóm thứ nhất là nguồn vốn, nhu cầu và kế hoạch mua sắm. Nhóm thứ hai là theo dõi gói thầu, ghi nhận kết quả lựa chọn nhà cung cấp thực hiện bên ngoài, sau đó quản lý hợp đồng và đơn đặt hàng. Nhóm thứ ba là tiếp nhận, nghiệm thu, nhập kho và quản lý thiết bị trong quá trình sử dụng.

### Trang 9 — Phạm vi

UNIASSET có cổng nội bộ cho cán bộ nhà trường và cổng nhà cung cấp cho doanh nghiệp. Trong phạm vi trình bày, hệ thống theo dõi thông tin gói thầu và ghi nhận kết quả lựa chọn bên ngoài. Thanh toán được theo dõi theo hợp đồng giấy và các khoản đã thực hiện ngoài hệ thống.

### Trang 10 — Chuyển phần khảo sát

Tiếp theo là những định hướng nhóm em rút ra từ các hệ thống liên quan.

### Trang 11–12 — Hệ thống liên quan

Nhóm em tham khảo tài liệu công khai của gAMSPro, MISA QLTS và một số giải pháp quản trị doanh nghiệp. Nội dung quan tâm là cách tổ chức hồ sơ mua sắm, quản lý tài sản và liên kết dữ liệu giữa các bộ phận.

Qua đó, nhóm em lựa chọn cách tiếp cận quản lý tập trung, đồng thời giới hạn chức năng theo bài toán của đồ án. Các nhận xét trong phần khảo sát dựa trên tài liệu công khai; nhóm em không xem việc chưa tìm thấy mô tả là bằng chứng một sản phẩm không có chức năng đó.

### Trang 13 — Đặc thù đại học

Đối với môi trường đại học, thiết bị phân tán ở nhiều đơn vị và nhiều bên cùng tham gia xử lý hồ sơ. Trách nhiệm của người lập nhu cầu, bộ phận quản lý tài sản, Tài chính và Ban Giám hiệu cần được phân biệt. Sau mua sắm, hệ thống tiếp tục theo dõi cấp phát, thu hồi, điều chuyển và sửa chữa theo từng thiết bị.

### Trang 14 — Bảng khảo sát

Bảng này tổng hợp các nội dung nhóm em quan tâm trong tài liệu khảo sát. Với thông tin chưa đủ căn cứ, nhóm em ghi nhận là chưa xác minh thay vì kết luận hệ thống không hỗ trợ.

Chỉ dùng lời nói này sau khi thay bảng đánh dấu và các nhận xét chưa có căn cứ trong slide hiện tại.

### Trang 15–16 — Định hướng giải pháp

Từ bài toán và phần khảo sát, nhóm em xác định ba yêu cầu cho UNIASSET: liên kết hồ sơ xuyên suốt quá trình mua sắm, phân định trách nhiệm xử lý theo từng loại hồ sơ, và cung cấp cổng riêng cho doanh nghiệp. Đây là các định hướng thiết kế của đồ án, không phải kết luận rằng thị trường chưa có giải pháp tương tự.

### Trang 17–18 — Giới thiệu giải pháp

UNIASSET được xây dựng theo kiến trúc Modular Monolith: các phân hệ được tổ chức trong cùng một ứng dụng backend. Hai cổng giao diện sử dụng chung dữ liệu nghiệp vụ. Các dịch vụ Redis, MinIO và Mailpit hỗ trợ quản lý phiên, lưu tài liệu và kiểm tra email.

### Trang 19 — Yêu cầu chức năng

Về phía nhà trường, hệ thống hỗ trợ lập nhu cầu và kế hoạch, theo dõi hợp đồng và đơn đặt hàng, xử lý tiếp nhận và quản lý tài sản. Về phía doanh nghiệp, hệ thống hỗ trợ quản lý hồ sơ công ty, theo dõi hợp đồng, phản hồi đơn hàng và cập nhật thông tin giao nhận. Người dùng chỉ được thao tác trên dữ liệu thuộc phạm vi được phân công hoặc thuộc doanh nghiệp của mình.

### Trang 20 — Yêu cầu phi chức năng

Nhóm em đặt ra ba nhóm yêu cầu. Thứ nhất là tính nhất quán: các bước nhập kho và tạo tài sản phải được xử lý cùng nhau, có cơ chế hạn chế tạo trùng khi gửi lại yêu cầu. Thứ hai là xác thực và phân quyền theo vai trò, đơn vị và hồ sơ. Thứ ba là khả năng sử dụng và vận hành: giao diện tiếng Việt, trạng thái rõ ràng và có phương án sao lưu, khôi phục. Mức độ kiểm chứng các yêu cầu này được trình bày ở phần đánh giá.

### Trang 21–22 — Công nghệ

Giao diện sử dụng React và TypeScript. Backend sử dụng Node.js, Express và kết nối PostgreSQL thông qua Sequelize. Redis hỗ trợ quản lý phiên đăng nhập; MinIO lưu tệp đính kèm, còn Mailpit tiếp nhận email trong môi trường thử nghiệm.

### Trang 23 — Frontend

Frontend sử dụng Ant Design để thống nhất thành phần giao diện, TanStack Router để điều hướng, TanStack Query để quản lý dữ liệu gọi API và Axios để gửi yêu cầu đến backend. Giao diện hiển thị chức năng theo quyền; backend tiếp tục kiểm tra quyền đối với từng yêu cầu.

### Trang 24 — Backend

Backend được chia theo các mô-đun nghiệp vụ. Thành phần tiếp nhận yêu cầu kiểm tra dữ liệu đầu vào, lớp nghiệp vụ xử lý các quy tắc như phê duyệt và nhập kho, còn các model truy cập cơ sở dữ liệu. Những chức năng dùng chung như xác thực, kiểm tra quyền và xử lý lỗi được sử dụng thống nhất giữa các mô-đun.

### Trang 25–27 — Lựa chọn kiến trúc

Nhóm em lựa chọn Modular Monolith vì các nghiệp vụ liên quan chặt chẽ và cần cập nhật nhiều dữ liệu trong cùng một giao dịch. Cách tổ chức này cho phép tách mã nguồn theo phân hệ nhưng vẫn giữ việc triển khai phù hợp với phạm vi đồ án. Bên trong mỗi phân hệ, trách nhiệm tiếp nhận yêu cầu, xử lý nghiệp vụ và truy cập dữ liệu được phân tách rõ ràng.

Chỉ giữ một trang giải thích lựa chọn; không đọc lại bảng so sánh MVC, SOA và Event-Driven hiện tại.

### Trang 28 — Kiến trúc tổng thể

Người dùng truy cập cổng nội bộ hoặc cổng nhà cung cấp và gửi yêu cầu đến backend qua HTTPS. Backend kiểm tra phiên đăng nhập, quyền và trạng thái hồ sơ trước khi xử lý. Dữ liệu nghiệp vụ lưu tại PostgreSQL; tệp chứng từ lưu tại MinIO. Các chức năng hỗ trợ thông báo và email được tách khỏi nội dung hồ sơ chính.

### Trang 29 — Client–server

Đề nghị ẩn trong bài trình bày chính vì đã thể hiện ở trang 28. Nếu cần giải thích: trình duyệt đảm nhiệm giao diện, backend xử lý nghiệp vụ và cơ sở dữ liệu lưu thông tin tập trung.

### Trang 30 — Use case dashboard

Đưa vào dự phòng; không dùng làm ví dụ mua sắm. Nếu được hỏi: dashboard tổng hợp số liệu và dẫn người dùng đến hồ sơ liên quan theo phạm vi truy cập.

### Trang 31 — Use case mua sắm

Em xin minh họa cách phân chia trách nhiệm bằng luồng mua sắm. Nhân viên lập nhu cầu, trưởng đơn vị rà soát, bộ phận quản lý tài sản tổng hợp kế hoạch. Kế hoạch được Tài chính thẩm định và Ban Giám hiệu phê duyệt theo tuyến đã thiết kế. Các bước lưu người thực hiện và kết quả xử lý để tra cứu sau này.

### Trang 32–34 — Nhà cung cấp, nguồn vốn và gói thầu

Đưa vào dự phòng nếu đã trình bày đủ kiến trúc và luồng mua sắm. Khi sử dụng, giải thích theo phạm vi cập nhật: hồ sơ doanh nghiệp, nguồn vốn của kế hoạch, thông tin gói thầu và kết quả lựa chọn thực hiện bên ngoài. Các hình hiện tại về ngân sách và nộp hồ sơ cần chỉnh trước khi sử dụng.

### Trang 35 — Hợp đồng và thực hiện hợp đồng

Từ kết quả đã được ghi nhận và phê duyệt, hệ thống hình thành hợp đồng nháp. Cán bộ hoàn thiện thông tin theo hợp đồng giấy, xác nhận bảng hàng và tạo đơn đặt hàng. Tiếp đó, cán bộ theo dõi số lượng thực nhận, kết quả nghiệm thu và nhập kho chính thức. Tiến độ thanh toán được hiển thị riêng theo các mốc trong hợp đồng giấy; bản hiện thực vẫn kiểm tra hoàn tất bàn giao khi ghi nhận mốc thanh toán cuối.

### Trang 36 — Kho và cấp phát

Sau khi nhập kho chính thức, thiết bị được quản lý bằng mã tài sản riêng. Khi có nhu cầu sử dụng, hồ sơ cấp phát liên kết đến các thiết bị cụ thể và lưu thông tin bàn giao. Nhờ vậy có thể phân biệt hàng đã tiếp nhận, hàng đã nhập kho và tài sản đã cấp phát.

Có thể chuyển phần giải thích này sang demo để tránh lặp.

### Trang 37–38 — Tài sản, luân chuyển và sửa chữa

Hai trang lặp cùng sơ đồ; giữ một trang làm dự phòng. Nếu được hỏi: cấp phát, thu hồi, điều chuyển và sửa chữa đều tham chiếu đến từng tài sản, giúp tra cứu lịch sử theo mã thiết bị.

### Trang 39 — Cổng nhà cung cấp

Doanh nghiệp truy cập cổng riêng để quản lý thông tin công ty, theo dõi hợp đồng và phản hồi đơn đặt hàng. Thông tin giao nhận và lịch thanh toán được giới hạn trong phạm vi doanh nghiệp. Người được cấp quyền còn có thể quản lý thành viên của công ty.

Cần bỏ hoặc điều chỉnh use case “Nộp hồ sơ dự thầu/báo giá” trên hình cho khớp phạm vi bảo vệ đã thống nhất.

### Trang 40 — Mô hình dữ liệu

Mô hình dữ liệu liên kết nhu cầu, kế hoạch, gói thầu, hợp đồng, đơn đặt hàng và phiếu nhập với từng thiết bị. Điểm quan trọng là phân biệt danh mục hàng hóa với tài sản cá biệt: một dòng đơn hàng có thể đặt nhiều máy cùng loại, nhưng sau nhập kho mỗi máy có mã tài sản riêng. Từ mã này có thể truy ngược hồ sơ nguồn.

### Trang 41 — Thiết kế bên trong backend

Các mô-đun nghiệp vụ sử dụng chung chức năng xác thực, phê duyệt, kết nối dữ liệu và lưu trữ tệp. Khi nhập kho, những cập nhật liên quan được đặt trong cùng giao dịch; nếu xảy ra lỗi thì dữ liệu được hoàn tác. Cơ chế kiểm soát số lượng và nhận diện yêu cầu gửi lại hỗ trợ hạn chế nhập vượt hoặc tạo trùng tài sản.

Có thể đưa sơ đồ chi tiết vào dự phòng vì chữ nhỏ; không cần đọc tên từng khối. Sửa các dịch vụ thông báo trên hình trước khi sử dụng.

### Trang 42 — Chuyển sang hiện thực

Sau đây, nhóm em xin minh họa phần hiện thực bằng một chuỗi hồ sơ mẫu, tập trung vào hợp đồng, tiếp nhận và hình thành tài sản.

### Trang 43 — Thay bảng kiến trúc bằng hiện thực và demo

Hệ thống đã có hai cổng giao diện và được triển khai qua HTTPS. Frontend, backend và PostgreSQL chạy trên máy chủ ứng dụng; MinIO và Mailpit chạy bằng Docker trên máy chủ dịch vụ hỗ trợ. Phần demo sau đây sử dụng dữ liệu được chuẩn bị trước để tập trung vào các bước xử lý chính.

#### Demo — khoảng 5 phút, thực hiện theo dữ liệu đã chuẩn bị

1. Khoảng 30 giây: mở chuỗi hồ sơ nguồn. “Đây là kế hoạch, thông tin gói thầu và kết quả lựa chọn đã được ghi nhận từ bên ngoài. Từ kết quả này, hệ thống liên kết sang hợp đồng.”
2. Khoảng 60 giây: mở hợp đồng và PO. “Bảng hàng của hợp đồng là căn cứ tạo đơn đặt hàng. Một dòng hàng có thể chứa nhiều thiết bị cùng loại. Tiến độ bàn giao và các mốc thanh toán được hiển thị riêng.”
3. Khoảng 30 giây: chuyển cổng nhà cung cấp. “Doanh nghiệp chỉ thấy đơn hàng của công ty mình và thực hiện phản hồi theo quyền.” Chuẩn bị sẵn phiên đăng nhập riêng.
4. Khoảng 90 giây: chuyển về tài khoản có phân công tiếp nhận. “Phần này phân biệt số lượng thực nhận, nghiệm thu đạt và đã nhập chính thức. Chỉ phần đạt, còn đủ điều kiện mới được nhập kho để tạo tài sản.” Chỉ bấm xác nhận trên hồ sơ demo có đủ tiền điều kiện; nếu dùng hồ sơ đã hoàn tất, nói rõ đang minh họa kết quả đã lưu.
5. Khoảng 45 giây: mở phiếu nhập và một tài sản. “Mỗi thiết bị có mã riêng; từ đây có thể xem vị trí, tình trạng và hồ sơ mua sắm nguồn.”
6. Khoảng 30 giây: mở lịch thanh toán. “Hệ thống ghi nhận hạn, số tiền và ngày đã trả theo chứng từ ngoài hệ thống. Bản hiện thực yêu cầu hoàn tất bàn giao khi ghi nhận mốc cuối.”
7. Khoảng 15 giây: kết lại. “Như vậy, cùng một chuỗi dữ liệu đã kết nối từ hợp đồng đến thiết bị sau nhập kho.”

Các mốc trên tổng cộng 5 phút. Không bắt đầu tạo mới toàn bộ nhu cầu, kế hoạch và các vòng duyệt trong khoảng này. Nếu demo gặp lỗi, chuyển sang ảnh đã chuẩn bị và nói rõ đó là minh họa kết quả lưu sẵn.

### Bổ sung sau demo — Đánh giá hệ thống

Nhóm em kiểm thử ở các mức đơn vị, tích hợp và E2E. Các báo cáo ghi nhận 273 trên 273 trường hợp kiểm thử backend và 103 trên 103 trường hợp frontend với Vitest đạt. Kiểm thử tích hợp gồm 12 nhóm trên PostgreSQL. Ngoài ra có 10 kịch bản E2E về tài sản và một kịch bản liên kết hồ sơ mua sắm đến cấp phát.

Các số liệu này cần được hiểu theo đúng phạm vi. Kiểm thử frontend có sử dụng API giả lập; kịch bản E2E mua sắm sử dụng chuỗi hồ sơ đã có và chưa tạo mới toàn bộ quy trình. Nhóm em cũng chưa đánh giá đầy đủ hiệu năng tải và diễn tập khôi phục dữ liệu.

Dùng bảng ngắn trên slide: Backend 273/273; Frontend 103/103; Tích hợp 12 nhóm; E2E tài sản 10/10; E2E liên kết hồ sơ 1/1. Không cộng các loại kết quả này thành một tổng. Số liệu lấy từ báo cáo kiểm thử đã cung cấp, không phải một lần chạy mới trong lần chỉnh script này.

### Trang 44 — Chuyển phần tổng kết

Từ phần hiện thực và kiểm thử, nhóm em xin tổng kết những kết quả chính cùng các nội dung cần tiếp tục hoàn thiện.

### Bổ sung sau trang 44 — Kết quả đạt được

Kết quả chính của đề tài là liên kết hồ sơ mua sắm với từng tài sản sau nhập kho. Hai cổng giao diện giúp nhà trường và doanh nghiệp theo dõi các thông tin thuộc trách nhiệm của mình. Hệ thống phân biệt các bước thực nhận, nghiệm thu và nhập kho, đồng thời lưu lịch sử xử lý để tra cứu. Các chức năng đã được triển khai thành bản trình diễn và kiểm thử trong phạm vi đã nêu.

### Bổ sung — Hạn chế và hướng phát triển

Đề tài còn ba hạn chế chính: kiểm thử E2E chưa bao phủ việc tạo mới toàn bộ quy trình qua nhiều vai trò; chưa có đánh giá tải và xử lý đồng thời đầy đủ; việc vận hành thực tế và phục hồi dữ liệu cần được kiểm chứng thêm. Hướng tiếp theo là mở rộng kiểm thử tự động, hoàn thiện giám sát và sao lưu, đồng thời cải thiện thao tác kiểm kê và tra cứu thiết bị bằng mã QR.

### Trang 45–46 — Kết thúc

Nhóm em xin cảm ơn quý Thầy Cô đã lắng nghe. Nhóm em rất mong nhận được câu hỏi và góp ý của Hội đồng.

Trang tài liệu tham khảo không cần đọc thành tiếng. Sau khi thêm hoặc ẩn trang, đánh lại số và cập nhật kịch bản theo thứ tự mới.
