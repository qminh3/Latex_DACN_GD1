# Kiểm tra ERD và thiết kế dữ liệu UNIASSET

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
