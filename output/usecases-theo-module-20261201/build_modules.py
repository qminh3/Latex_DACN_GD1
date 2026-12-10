from pathlib import Path
import importlib.util,json,xml.etree.ElementTree as ET,hashlib

OUT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('uc_layout',OUT.parent/'usecases-20261201/build_usecases.py')
layout=importlib.util.module_from_spec(spec);spec.loader.exec_module(layout)
layout.PAGES.clear();layout.OUT=OUT
page=layout.page

page('00 - Tổng quan theo module','TQ',[
    'Đăng nhập và sử dụng tài khoản', 'Quản trị người dùng và phân quyền',
    'Tra cứu tổng quan và thông báo', 'Quản lý hàng hóa',
    'Quản lý nhà cung cấp', 'Quản lý kế hoạch mua sắm',
    'Quản lý quy trình mua sắm', 'Quản lý kho và tài sản'],[
    ('staff','Nhân sự\nnội bộ','left',[1,3,4,5,6,7,8]),
    ('admin','Quản trị\nhệ thống','right',[2]),
    ('supplier','Đại diện /\nnhân viên NCC','right',[1,3,5,7])],
    'Năm nhóm nghiệp vụ tương ứng Module 1–5. Tài khoản, phân quyền và thông báo là chức năng dùng chung.\nNhân sự nội bộ là tác nhân khái quát; quyền cụ thể được thể hiện ở từng module và kiểm tra theo phạm vi.',
    ['config/lib/staff-policy.ts'])

page('01 - Module 1 - Quản lý hàng hóa','M1',[
    'Quản lý loại và nhóm hàng hóa', 'Quản lý danh mục sản phẩm',
    'Cập nhật thông số của hàng hóa', 'Ngừng dùng / xóa theo điều kiện',
    'Tra cứu và lọc danh mục', 'Xem chi tiết hàng hóa'],[
    ('catalog','Cán bộ được giao\nquản lý danh mục','left',[1,2,3,4,5,6]),
    ('reader','Người dùng nội bộ\nđược cấp quyền xem','right',[5,6])],
    'Phân biệt sản phẩm trong danh mục với tài sản cá biệt được tạo sau nhập kho ở Module 5.\nQuyền ghi danh mục và điều kiện xóa/ngừng dùng được kiểm tra riêng; không suy từ chức danh thành quyền toàn hệ thống.',
    ['modules/md_asset/item/controller/item.ts'])

page('02 - Module 2 - Quản lý nhà cung cấp','M2',[
    'Đăng ký tài khoản doanh nghiệp',
    'Quản lý hồ sơ doanh nghiệp', 'Duyệt / vô hiệu hóa tài khoản NCC',
    'Xét đăng ký nhóm hàng cung cấp', 'Đánh giá và quản lý blacklist',
    'Tra cứu doanh nghiệp và đánh giá', 'Xem hồ sơ doanh nghiệp mình',
    'Cập nhật hồ sơ doanh nghiệp mình', 'Quản lý nhân viên doanh nghiệp',
    'Lập / gửi đăng ký nhóm hàng', 'Theo dõi kết quả đăng ký ngành hàng',
    'Xem điểm và lịch sử đánh giá'],[
    ('guest','Doanh nghiệp\nchưa có tài khoản','right',[1]),
    ('staff','Cán bộ được phân\nquyền quản lý NCC','left',[2,3,4,5,6]),
    ('member','Đại diện /\nnhân viên NCC','right',[7,10,11,12]),
    ('director','Giám đốc\ndoanh nghiệp','left',[8,9])],
    'Đăng ký tài khoản doanh nghiệp khác với đăng ký nhóm hàng cung cấp.\nNộp/rút hồ sơ dự thầu, hợp đồng và phản hồi PO thuộc Module 4; hồ sơ công ty và nhân viên thuộc Module 2.',
    ['modules/md_partner/company/controller/company.ts','modules/md_partner/supplier_portal/controller/profile.ts','modules/md_partner/supplier_registration/controller/supplier_registration.ts'])

page('03 - Module 3 - Quản lý kế hoạch mua sắm','M3',[
    'Quản lý năm và dữ liệu ngân sách', 'Lập / trình ngân sách đơn vị',
    'Duyệt ngân sách theo thẩm quyền', 'Lập / gửi đề xuất mua sắm',
    'Xét duyệt nhu cầu của đơn vị', 'Tổng hợp nhu cầu thành kế hoạch',
    'Xác nhận / trao đổi dòng nhu cầu', 'Hoàn thiện và trình kế hoạch',
    'Thẩm định kế hoạch mua sắm', 'Phê duyệt cuối kế hoạch',
    'Trả lại kế hoạch có lý do', 'Tra cứu phiên bản và lịch sử'],[
    ('budget','Cán bộ phụ trách\nngân sách','left',[1,2]),
    ('unit','Người lập nhu cầu /\nđại diện đơn vị','right',[4,7,12]),
    ('head','Trưởng đơn vị /\nngười duyệt nhu cầu','right',[5]),
    ('operator','Cán bộ QLTS\n(P-QT-CSVC)','left',[6,8,12]),
    ('finance','Người xử lý\nTài chính (P-TC)','left',[3,9,11]),
    ('board','Ban Giám hiệu','right',[10,11])],
    'Kế hoạch: QLTS chuẩn bị → Tài chính thẩm định → BGH phê duyệt. Nhu cầu đã được đơn vị xem xét trước khi tổng hợp.\nDuyệt ngân sách đơn vị là quyền riêng, khác quyền thẩm định kế hoạch; tác nhân Tài chính chỉ tham gia khi đủ thẩm quyền.',
    ['modules/md_procurement/procurement_plan/controller/procurement_plan.ts','modules/md_procurement/purchase_request_form/controller/purchase_request_form.ts','modules/md_budget/department_budget/controller/department_budget.ts'])

page('04 - Module 4 - Quản lý quy trình mua sắm','M4',[
    'Quản lý gói thầu và thông báo', 'Soạn / nộp / rút hồ sơ dự thầu',
    'Sơ tuyển và so sánh báo giá', 'Lập / trình phương án kết quả',
    'Thẩm định phương án kết quả', 'Phê duyệt kết quả cuối cùng',
    'Khởi tạo hợp đồng nháp', 'Hoàn thiện và ghi nhận ký HĐ',
    'Phát hành / theo dõi PO', 'Phản hồi PO / lập đợt giao hàng',
    'Theo dõi lịch và khoản đã trả', 'Tra cứu hợp đồng, PO và chứng từ',
    'Phản hồi từ chối ký hợp đồng', 'Hoàn tất / đóng thiếu PO'],[
    ('operator','Cán bộ QLTS\nđược phân quyền','left',[1,3,4,8,9,10,11,12,14]),
    ('supplier','Đại diện /\nnhân viên NCC','right',[2,10,12,13]),
    ('finance','Người thẩm định\nTài chính (P-TC)','left',[5]),
    ('board','Ban Giám hiệu','right',[6])],
    'Phê duyệt kết quả bao gồm tạo hợp đồng nháp. Ký HĐ đấu thầu kế hoạch tạo PO nháp; phát hành PO là bước riêng.\nThanh toán chỉ ghi nhận tiền đã chuyển ngoài hệ thống. Đóng thiếu cần căn cứ và hết vướng mắc; tiếp nhận/nhập kho ở Module 5.',
    ['modules/md_bidding/bidding/controller/result.ts','modules/md_contract/contract/controller/contract.ts','config/lib/contract-execution-orders.ts','modules/md_partner/supplier_portal/controller/bidding_submission.ts'],[(6,7)])

page('05 - Module 5 - Quản lý kho và tài sản','M5',[
    'Quản lý cơ sở, vị trí và kho', 'Tiếp nhận và lưu kho tạm',
    'Phân công / thu hồi quyền nghiệm thu', 'Lập / xác nhận kết quả nghiệm thu',
    'Xác nhận nhập kho phần đạt', 'Sinh tài sản và lưu liên kết nguồn',
    'Yêu cầu / xử lý cấp phát tài sản', 'Yêu cầu / xử lý thu hồi về kho',
    'Yêu cầu / xử lý điều chuyển', 'Ghi nhận bàn giao và tiếp nhận',
    'Yêu cầu / xử lý sửa chữa', 'Đánh giá tình trạng tài sản',
    'Tra cứu tài sản, tồn kho và lịch sử'],[
    ('operator','Cán bộ QLTS / kho\nđược phân quyền','left',[1,2,5,7,8,9,10,13]),
    ('assigner','Người có quyền\nphân công nghiệm thu','right',[3]),
    ('acceptor','Người được\nphân công nghiệm thu','right',[4]),
    ('unit','Đơn vị / người\nsử dụng tài sản','right',[7,8,9,10,11,13]),
    ('handler','Người được giao\nduyệt / xử lý nghiệp vụ','left',[7,8,9,11,12])],
    'Module kho trong bản gốc được diễn giải thêm vòng đời tài sản hiện có. Tiếp nhận tạm chưa sinh tài sản; chỉ nhập phần đạt.\nTác nhân xử lý được xét riêng ở từng luồng cấp phát, thu hồi, điều chuyển, sửa chữa; không có một quyền chung duyệt mọi hồ sơ.',
    ['modules/md_contract/contract/controller/execution_acceptance.ts','config/lib/contract-execution-stock-release.ts','modules/md_asset/asset_allocation/controller/asset_allocation.ts','modules/md_asset/asset_recall/controller/asset_recall.ts','modules/md_asset/item_transfer/controller/item_transfer.ts'],[(5,6)])

layout.main()
root=ET.parse(OUT/'UNIASSET_UseCases.drawio').getroot()
root.attrib.pop('version',None)
for d in root.findall('diagram'):
    for c in d.iter('mxCell'):
        if c.get('id')=='subtitle':c.set('value','USE CASE  |  UNIASSET  |  Phân chia theo module nghiệp vụ')
        if c.get('id') in ['title','system']:
            c.set('value',c.get('value').replace(' - ',' — '))
dest=OUT/'UNIASSET_UseCases_TheoModule.drawio'
ET.ElementTree(root).write(dest,encoding='utf-8',xml_declaration=True)
for i,d in enumerate(root.findall('diagram')):
    ET.ElementTree(d.find('mxGraphModel')).write(OUT/f'page-{i:02d}.xml',encoding='utf-8',xml_declaration=True)
index=json.loads((OUT/'usecase-index.json').read_text(encoding='utf-8'))
index['diagram_sha256']=hashlib.sha256(dest.read_bytes()).hexdigest()
index['partition']='One overview plus five business modules based on original Module1–Module5 diagrams; shared authentication/admin in overview.'
(OUT/'usecase-index.json').write_text(json.dumps(index,ensure_ascii=False,indent=2),encoding='utf-8')
