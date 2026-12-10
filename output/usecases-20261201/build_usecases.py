from pathlib import Path
import xml.etree.ElementTree as ET
import json, textwrap, hashlib

OUT = Path(__file__).resolve().parent
PAGES = []

def page(name, code, cases, actors, notes, sources, includes=()):
    PAGES.append(dict(name=name, code=code, cases=cases, actors=actors,
                      notes=notes, sources=sources, includes=includes))

# Actor tuples: ID, visible role name, side, associated use-case numbers.
# Associations express participation, not execution order or unrestricted grants.
page('00 - Tổng quan UNIASSET', 'TQ', [
    'Quản trị tài khoản và tổ chức', 'Quản lý danh mục và vị trí',
    'Lập nhu cầu và kế hoạch mua sắm', 'Tham gia và lựa chọn nhà cung cấp',
    'Quản lý hợp đồng và khoản trả', 'Đặt hàng, giao nhận và nhập kho',
    'Cấp phát, thu hồi và điều chuyển', 'Sửa chữa và đánh giá tài sản',
    'Tra cứu, báo cáo và chứng từ'], [
    ('staff','Nhân sự\nnội bộ','left',[2,3,4,5,6,7,8,9]),
    ('admin','Quản trị\nhệ thống','right',[1]),
    ('supplier','Doanh nghiệp\ncung cấp','right',[4,5,6,9])],
    'Nhân sự nội bộ là tác nhân khái quát. Quyền cụ thể, đơn vị và phân công được tách ở các trang chi tiết.\nCác use case tổng quan là nhóm mục tiêu; sơ đồ không thể hiện thứ tự các bước.',
    ['config/lib/staff-policy.ts','modules/_default/auth/controller/auth.ts'])

page('01 - Xác thực và quản trị', 'HT', [
    'Đăng nhập hệ thống', 'Đăng ký tài khoản doanh nghiệp', 'Đăng xuất',
    'Đổi mật khẩu cá nhân', 'Cập nhật thông tin cá nhân',
    'Quản lý tài khoản nội bộ', 'Quản lý vai trò và quyền',
    'Quản lý cơ cấu đơn vị'], [
    ('guest','Người\ntruy cập','left',[1,2]),
    ('user','Người dùng\nđã đăng nhập','left',[3,4,5]),
    ('admin','Quản trị\nhệ thống','right',[6,7,8])],
    'Đăng ký doanh nghiệp áp dụng cho người chưa có tài khoản NCC.\nLàm mới phiên là cơ chế hỗ trợ kỹ thuật; không buộc mọi use case phải include Đăng nhập.',
    ['modules/_default/auth/controller/auth.ts','modules/_default/user/controller/user.ts','modules/_default/role/controller/role.ts'])

page('02 - Danh mục và vị trí tài sản', 'DM', [
    'Quản lý loại và nhóm hàng hóa', 'Quản lý danh mục sản phẩm',
    'Quản lý cơ sở và tòa nhà', 'Quản lý phòng và kho',
    'Tra cứu danh mục hàng hóa', 'Tra cứu vị trí và kho',
    'Tra cứu hồ sơ tài sản', 'Xem lịch sử và nguồn tài sản'], [
    ('writer','Cán bộ được giao\nquản lý danh mục','left',[1,2,3,4]),
    ('reader','Người dùng\nnội bộ','right',[5,6,7,8])],
    'Quản lý bao gồm các thao tác tạo, sửa và ngừng dùng/xóa khi thỏa điều kiện từng loại dữ liệu.\nSản phẩm là loại hàng; tài sản là từng thiết bị đã có mã định danh. Phạm vi vị trí vẫn được kiểm tra.',
    ['modules/md_asset/facility/controller/facility.ts','modules/md_asset/room/controller/room.ts','modules/md_asset/item/controller/item.ts'])

page('03 - Ngân sách và đề xuất mua sắm', 'NS', [
    'Quản lý năm và kỳ ngân sách', 'Lập / sửa ngân sách đơn vị',
    'Trình ngân sách đơn vị', 'Duyệt / từ chối ngân sách',
    'Lập / sửa đề xuất mua sắm', 'Gửi đề xuất mua sắm',
    'Duyệt / từ chối đề xuất', 'Tra cứu ngân sách và đề xuất'], [
    ('budget','Cán bộ phụ trách\nngân sách','left',[1,2,3,8]),
    ('finance','Người duyệt\nngân sách','right',[4]),
    ('requester','Người lập\nđề xuất','left',[5,6]),
    ('head','Trưởng đơn vị /\nngười có thẩm quyền','right',[7,8])],
    'Ngân sách đơn vị và đề xuất mua sắm là hai loại hồ sơ có chính sách duyệt riêng.\nNgười duyệt ngân sách phải đáp ứng chính sách Tài chính; không áp tuyến duyệt kế hoạch cho mọi hồ sơ.',
    ['modules/md_budget/department_budget/controller/department_budget.ts','config/lib/department-budget-access.ts','modules/md_procurement/purchase_request_form/controller/purchase_request_form.ts'])

page('04 - Tổng hợp và duyệt kế hoạch', 'KH', [
    'Tổng hợp nhu cầu thành kế hoạch', 'Trao đổi và điều chỉnh dòng hàng',
    'Xác nhận nhu cầu của đơn vị', 'Hoàn thiện và trình kế hoạch',
    'Thẩm định kế hoạch', 'Trả lại kế hoạch có lý do',
    'Phê duyệt cuối kế hoạch', 'Tra cứu phiên bản và lịch sử'], [
    ('operator','Cán bộ QLTS\n(P-QT-CSVC)','left',[1,2,4,8]),
    ('unit','Đại diện\nđơn vị sử dụng','right',[3]),
    ('finance','Người thẩm định\nTài chính (P-TC)','right',[5,6]),
    ('board','Ban Giám hiệu','right',[6,7,8])],
    'Tuyến kế hoạch: QLTS chuẩn bị → Tài chính thẩm định cấp 1 → BGH phê duyệt cấp 2.\nMũi tên quan hệ trên sơ đồ chỉ thể hiện tham gia; trình tự và nhánh trả lại thuộc đặc tả luồng.',
    ['modules/md_procurement/procurement_plan/controller/procurement_plan.ts','config/lib/staff-policy.ts'])

page('05 - Doanh nghiệp và nhà cung cấp', 'NCC', [
    'Quản lý hồ sơ doanh nghiệp', 'Duyệt / vô hiệu hóa tài khoản NCC',
    'Xét đơn đăng ký nhóm hàng', 'Đánh giá / quản lý blacklist NCC',
    'Xem hồ sơ doanh nghiệp mình', 'Cập nhật hồ sơ doanh nghiệp mình',
    'Quản lý nhân viên doanh nghiệp', 'Lập / gửi đăng ký nhóm hàng',
    'Xem kết quả xét duyệt ngành hàng', 'Xem điểm và lịch sử đánh giá'], [
    ('staff','Cán bộ được phân\nquyền quản lý NCC','left',[1,2,3,4]),
    ('member','Đại diện /\nnhân viên NCC','right',[5,8,9,10]),
    ('director','Giám đốc\ndoanh nghiệp','left',[6,7])],
    'Đăng ký tài khoản doanh nghiệp khác với đăng ký nhóm hàng cung cấp.\nGiám đốc quản lý tài khoản nhân viên và thông tin công ty theo quyền; dữ liệu được giới hạn trong công ty của phiên.',
    ['modules/md_partner/company/controller/company.ts','modules/md_partner/supplier/controller/supplier.ts','modules/md_partner/supplier_registration/controller/supplier_registration.ts','modules/md_partner/supplier_portal/controller/profile.ts'])

page('06 - Gói thầu và hồ sơ dự thầu', 'DT', [
    'Lập / sửa gói thầu và mặt hàng', 'Soạn thông báo mời thầu',
    'Công bố thông báo mời thầu', 'Điều chỉnh / đóng thông báo',
    'Tra cứu thông báo và tài liệu', 'Soạn / sửa hồ sơ và báo giá',
    'Đính kèm tài liệu dự thầu', 'Nộp hồ sơ dự thầu',
    'Rút hồ sơ khi còn đủ điều kiện', 'Theo dõi trạng thái hồ sơ'], [
    ('operator','Cán bộ QLTS\n(P-QT-CSVC)','left',[1,2,3,4]),
    ('supplier','Đại diện /\nnhân viên NCC','right',[5,6,7,8,9,10])],
    'Doanh nghiệp phải đủ điều kiện. Nộp, sửa hoặc rút phải qua kiểm tra cửa sổ nhận hồ sơ và trạng thái tại máy chủ.\nLuồng tạo mới là đấu thầu; không đưa RFQ đã ngừng sử dụng vào sơ đồ này.',
    ['modules/md_bidding/bidding/controller/bidding.ts','modules/md_bidding/bidding_notice/controller/bidding_notice.ts','modules/md_partner/supplier_portal/controller/bidding_submission.ts'])

page('07 - Đánh giá và duyệt kết quả thầu', 'KQ', [
    'Xem hồ sơ và tài liệu tham gia', 'Sơ tuyển đạt / không đạt',
    'So sánh báo giá theo mặt hàng', 'Lập và trình phương án kết quả',
    'Thẩm định phương án kết quả', 'Trả lại phương án có lý do',
    'Phê duyệt kết quả cuối cùng', 'Khởi tạo hợp đồng nháp',
    'Xem kết quả của doanh nghiệp'], [
    ('operator','Cán bộ QLTS\n(P-QT-CSVC)','left',[1,2,3,4]),
    ('finance','Người thẩm định\nTài chính (P-TC)','right',[1,3,5,6]),
    ('board','Ban Giám hiệu','left',[1,6,7]),
    ('supplier','Đại diện /\nnhân viên NCC','right',[9])],
    'Tài chính thẩm định trước BGH. Phê duyệt cuối bao gồm chốt kết quả và khởi tạo hợp đồng nháp cùng giao dịch.\nQuản trị kỹ thuật không mặc nhiên thay người duyệt; doanh nghiệp chỉ xem kết quả thuộc phạm vi được công bố.',
    ['modules/md_bidding/bidding/controller/result.ts','modules/md_bidding/bidding_participant/controller/bidding_participant.ts','config/lib/staff-policy.ts'],[(7,8)])

page('08 - Hợp đồng và theo dõi thanh toán', 'HD', [
    'Tra cứu hợp đồng và bảng hàng', 'Hoàn thiện thông tin hợp đồng',
    'Xác nhận bảng hàng và giá', 'Ghi nhận ký HĐ đấu thầu kế hoạch',
    'Khởi tạo PO kế hoạch nháp', 'Theo dõi thực hiện hợp đồng',
    'Lập / cập nhật lịch đáo hạn', 'Ghi nhận khoản tiền đã thực trả',
    'Hủy ghi nhận khoản trả có lý do', 'Lưu / tra cứu chứng từ hợp đồng',
    'Phản hồi từ chối ký hợp đồng'], [
    ('operator','Cán bộ QLTS\nđược phân quyền','left',[1,2,3,4,6,7,8,9,10]),
    ('supplier','Đại diện /\nnhân viên NCC','right',[1,6,10,11])],
    'Include tạo PO chỉ áp dụng luồng hợp đồng đấu thầu kế hoạch. Phát hành PO là use case riêng ở trang 09.\nThanh toán chỉ ghi nhận chuyển tiền ngoài hệ thống; độc lập với giao nhận. Không có thực chi ngân hàng hay sổ kế toán.',
    ['modules/md_contract/contract/controller/contract.ts','config/lib/contract-direct-deliveries.ts','config/lib/contract-tracking.ts','modules/md_partner/supplier_portal/controller/award_refusal.ts'],[(4,5)])

page('09 - PO và đợt giao hàng', 'PO', [
    'Chuẩn bị / kiểm tra PO nháp', 'Phát hành PO cho nhà cung cấp',
    'Hủy PO nháp theo điều kiện', 'Tra cứu đơn hàng được phát hành',
    'Phản hồi xác nhận PO', 'Lập / cập nhật đợt giao hàng',
    'Theo dõi tiến độ giao và nhập', 'Hoàn tất PO đã đủ hàng',
    'Đóng PO thiếu hàng có thỏa thuận'], [
    ('operator','Cán bộ QLTS\nđược phân quyền','left',[1,2,3,4,6,7,8,9]),
    ('supplier','Đại diện /\nnhân viên NCC','right',[4,5,6,7])],
    'PO đấu thầu kế hoạch giữ bảng hàng đã duyệt; phản hồi NCC là tùy chọn theo chính sách của luồng hiện tại.\nĐóng thiếu cần lý do, chứng từ và hết vướng mắc; giữ lượng đặt gốc, không tạo tài sản cho phần hủy.',
    ['config/lib/contract-execution-orders.ts','config/lib/contract-direct-deliveries.ts','modules/md_partner/supplier_portal/controller/order_portal.ts','modules/md_contract/contract/controller/execution_delivery.ts'])

page('10 - Tiếp nhận, nghiệm thu và nhập kho', 'NK', [
    'Phân công / thu hồi quyền nghiệm thu', 'Ghi nhận thực nhận và lưu kho tạm',
    'Tra cứu đợt giao và hàng chờ xử lý', 'Lập biên bản nghiệm thu',
    'Xác nhận phần đạt / không đạt', 'Xử lý phần hàng không đạt',
    'Xác nhận nhập chính thức phần đạt', 'Sinh tài sản và lưu liên kết nguồn',
    'Xem phiếu nhập và tài sản đã tạo'], [
    ('assigner','Người có quyền\nphân công nghiệm thu','left',[1]),
    ('receiver','Cán bộ tiếp nhận /\nnhập kho QLTS','left',[2,3,6,7,9]),
    ('acceptor','Người được\nphân công nghiệm thu','right',[3,4,5]),
    ('supplier','Đại diện /\nnhân viên NCC','right',[3])],
    'Lưu kho tạm chưa sinh tài sản. Chỉ phần nghiệm thu đạt còn lại mới đủ điều kiện nhập chính thức.\nNgười nghiệm thu phải có phân công còn hiệu lực; quyền admin hoặc quyền xem kho không tự thay thế phân công.',
    ['modules/md_contract/contract/controller/execution_acceptance.ts','config/lib/contract-execution-stock-release.ts','modules/md_warehouse/warehouse_receipt/controller/warehouse_receipt.ts'],[(7,8)])

page('11 - Cấp phát và bàn giao tài sản', 'CP', [
    'Lập / gửi phiếu cấp phát', 'Duyệt nhu cầu của bên nhận',
    'Đánh giá từng tài sản trước cấp', 'Duyệt cấp phát theo thẩm quyền',
    'Xuất và bàn giao tài sản', 'Xác nhận nhận / từ chối từng tài sản',
    'Xác nhận hoàn trả phần từ chối', 'Tra cứu phiếu và lịch sử bàn giao'], [
    ('requester','Người lập phiếu\nđơn vị nhận','left',[1,8]),
    ('receiverhead','Trưởng đơn vị\nbên nhận','right',[2]),
    ('operator','Cán bộ QLTS /\nngười được phân công','left',[3,5,7,8]),
    ('assethead','Trưởng bộ phận\nQLTS / người duyệt','right',[4]),
    ('receiver','Người nhận\nđược phân công','right',[6])],
    'Mỗi tài sản giữ nguyên mã định danh. Người xử lý phải đáp ứng phạm vi và phân công ở bước đang thực hiện.\nQuyết định nhận, từ chối và hoàn trả được ghi theo từng tài sản; không mặc nhiên coi mọi dòng đều đã bàn giao.',
    ['modules/md_asset/asset_allocation/controller/asset_allocation.ts','modules/md_asset/asset_pipeline/service.ts'])

page('12 - Thu hồi tài sản về kho', 'TH', [
    'Lập / gửi phiếu thu hồi', 'Duyệt / trả lại phiếu thu hồi',
    'Đánh giá tài sản đang giữ', 'Chấp thuận bàn giao từ đơn vị',
    'Kiểm tra lại tài sản tại kho', 'Xác nhận tiếp nhận vào kho',
    'Tra cứu lịch sử thu hồi'], [
    ('operator','Cán bộ QLTS /\nngười được phân công','left',[1,5,6,7]),
    ('assethead','Trưởng bộ phận\nQLTS / người duyệt','right',[2]),
    ('holder','Người đang giữ /\nđơn vị sử dụng','left',[3,7]),
    ('holderhead','Trưởng đơn vị\nđang giữ tài sản','right',[4])],
    'Phiếu thu hồi liên kết tài sản đang có; không tạo mã tài sản mới khi nhận lại kho.\nKiểm tra, phê duyệt và tiếp nhận là các mục tiêu riêng; sơ đồ không thay cho máy trạng thái của hồ sơ.',
    ['modules/md_asset/asset_recall/controller/asset_recall.ts','modules/md_asset/asset_pipeline/service.ts'])

page('13 - Điều chuyển tài sản', 'DC', [
    'Gửi yêu cầu tài sản / điều chuyển', 'Xem xét và đề xuất nguồn đáp ứng',
    'Phản hồi phương án điều chuyển', 'Lập / trình phiếu điều chuyển',
    'Duyệt / từ chối phiếu điều chuyển', 'Phân công và bắt đầu thực hiện',
    'Xác nhận giao tài sản', 'Xác nhận nhận tài sản',
    'Tra cứu vị trí và lịch sử điều chuyển'], [
    ('requester','Đơn vị yêu cầu /\nngười lập phiếu','left',[1,3,4,9]),
    ('reviewer','QLTS / người\nxử lý yêu cầu','right',[2,6]),
    ('approver','Người được giao\nphê duyệt','right',[5]),
    ('sender','Người bàn giao\nđược phân công','left',[7]),
    ('receiver','Người tiếp nhận\nđược phân công','right',[8,9])],
    'Yêu cầu điều chuyển và phiếu thực hiện là hai hồ sơ liên kết. Một yêu cầu có thể có nhiều phiếu đáp ứng.\nGiữ nguyên ID tài sản; chỉ cập nhật vị trí, bên giữ và lịch sử sau hành động hợp lệ của người được phân công.',
    ['modules/md_asset/asset_transfer_request/controller/asset_transfer_request.ts','modules/md_asset/item_transfer/controller/item_transfer.ts','modules/md_asset/asset_pipeline/service.ts'])

page('14 - Sửa chữa và đánh giá tài sản', 'SC', [
    'Lập đề xuất sửa chữa / báo hỏng', 'Bổ sung ảnh và mô tả hư hỏng',
    'Duyệt / từ chối yêu cầu sửa chữa', 'Ghi nhận bắt đầu sửa chữa',
    'Ghi kết quả / hoàn thành sửa chữa', 'Hủy yêu cầu theo điều kiện',
    'Lập và cập nhật phiếu đánh giá', 'Ghi kết luận và chứng từ đánh giá',
    'Tra cứu lịch sử kỹ thuật tài sản'], [
    ('requester','Nhân viên\nđược phép lập phiếu','left',[1,2,9]),
    ('repair','Người được quyền\nxử lý sửa chữa','right',[3,4,5,6]),
    ('evaluator','Người được quyền\nđánh giá tài sản','left',[7,8,9])],
    'Người duyệt/xử lý sửa chữa và người đánh giá phải có quyền của nghiệp vụ tương ứng.\nLưu tình trạng thực tế và lịch sử; một tài sản đang có phiếu sửa chữa mở không được tạo phiếu trùng trái điều kiện.',
    ['modules/md_asset/item_repair_request/controller/item_repair_request.ts','modules/md_asset/item_evaluation/controller/item_evaluation.ts'])

page('15 - Tra cứu, chứng từ và thông báo', 'BC', [
    'Xem tổng quan và thống kê nội bộ', 'Tìm kiếm / lọc hồ sơ được phép xem',
    'Tra cứu lịch sử xử lý nghiệp vụ', 'Tải lên chứng từ của hồ sơ',
    'Xem / tải chứng từ được cấp quyền', 'Nhận thông báo kết quả nghiệp vụ',
    'Xem tiến độ hồ sơ của công ty', 'Xem lịch sử gửi email'], [
    ('staff','Người dùng nội bộ\ntheo phạm vi','left',[1,2,3,4,5,6]),
    ('supplier','Đại diện /\nnhân viên NCC','right',[2,4,5,6,7]),
    ('emailadmin','Cán bộ quản trị\nkênh email','right',[8])],
    'Chứng từ được phép tải lên phụ thuộc loại hồ sơ và quyền tại từng bước; không phải mọi tài khoản đều được ghi.\nThông báo được gửi theo sự kiện và cấu hình. Theo dõi thanh toán không bao gồm chuyển tiền hoặc phát hành hóa đơn điện tử.',
    ['modules/_default/dashboard/controller/dashboard.ts','modules/md_asset/document/controller/document.ts','modules/md_contract/contract/controller/evidence.ts','modules/md_notification/email_notification/controller/email.ts'])


def cell(parent, cid, value='', style='', vertex=None, edge=None, source=None, target=None):
    args=dict(id=cid, value=value, style=style, parent='1')
    if vertex: args['vertex']='1'
    if edge: args['edge']='1'
    if source: args['source']=source
    if target: args['target']=target
    return ET.SubElement(parent,'mxCell',args)

def rect(root, cid, text, x,y,w,h,style):
    c=cell(root,cid,text,style,vertex=True)
    ET.SubElement(c,'mxGeometry',dict(x=str(x),y=str(y),width=str(w),height=str(h), **{'as':'geometry'}))
    return c

def model_for(p, index):
    n=len(p['cases']); bottom=230+n*96; height=bottom+150
    model=ET.Element('mxGraphModel',dict(dx='1200',dy=str(height),grid='0',gridSize='10',guides='1',tooltips='1',connect='1',arrows='1',fold='1',page='1',pageScale='1',pageWidth='1200',pageHeight=str(height),math='0',shadow='0'))
    root=ET.SubElement(model,'root');ET.SubElement(root,'mxCell',id='0');ET.SubElement(root,'mxCell',id='1',parent='0')
    text_style='text;html=0;whiteSpace=wrap;strokeColor=none;fillColor=none;fontFamily=Arial;align=center;verticalAlign=middle;'
    rect(root,'title',p['name'].split(' - ',1)[1].upper(),30,20,1140,45,text_style+'fontSize=28;fontStyle=1;fontColor=#13375B;')
    rect(root,'subtitle','USE CASE  |  UNIASSET  |  Mô hình theo nhóm chức năng',60,74,1080,28,text_style+'fontSize=17;fontColor=#42566C;')
    rect(root,'boundary','',230,130,740,bottom-130,'rounded=0;html=0;fillColor=#FFFFFF;strokeColor=#526375;strokeWidth=1.5;')
    rect(root,'system','UNIASSET — '+p['name'].split(' - ',1)[1],245,141,710,29,text_style+'fontSize=18;fontStyle=1;')
    rect(root,'notes',p['notes'],32,bottom+10,1136,86,text_style+'fontSize=16;align=left;fontColor=#334155;')
    rect(root,'legend','Đường liền: tác nhân tham gia   |   «include»: hành vi bắt buộc\nTrang '+str(index+1)+' / '+str(len(PAGES))+'  •  Các đường nối không biểu diễn trình tự xử lý',35,bottom+101,1130,42,text_style+'fontSize=15;fontColor=#526375;')
    case_ids=[]
    for i,label in enumerate(p['cases'],1):
        lines=textwrap.wrap(label,width=31,break_long_words=False,break_on_hyphens=False)
        if len(lines)>2: raise ValueError(('Shorten label',p['name'],label))
        cid=f'uc-{i}';case_ids.append(cid)
        style='ellipse;whiteSpace=wrap;html=0;fillColor=#FFFFFF;strokeColor=#334155;strokeWidth=1.35;fontFamily=Arial;fontSize=17;align=center;verticalAlign=middle;spacing=4;'
        rect(root,cid,'UC-'+p['code']+'-'+f'{i:02d}'+'\n'+'\n'.join(lines),395,190+(i-1)*96,410,76,style)
    actor_coords={}
    for side in ['left','right']:
        actors=[]
        for aid,name,s,assoc in p['actors']:
            if s==side:
                assert assoc and all(1<=c<=n for c in assoc)
                desired=sum(190+(c-1)*96+38 for c in assoc)/len(assoc)-40
                actors.append((desired,aid,name,assoc))
        actors.sort()
        ys=[a[0] for a in actors]
        for j in range(1,len(ys)):ys[j]=max(ys[j],ys[j-1]+175)
        if ys and ys[-1]>bottom-170:
            shift=ys[-1]-(bottom-170);ys=[y-shift for y in ys]
        if ys and ys[0]<170:
            shift=170-ys[0];ys=[y+shift for y in ys]
        for (desired,aid,name,assoc),y in zip(actors,ys):
            x=78 if side=='left' else 1067
            actor_coords[aid]=(x,y,side,assoc)
            rect(root,'actor-'+aid,name,x,round(y),55,82,
                 'shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=0;fontFamily=Arial;fontSize=17;labelWidth=190;align=center;whiteSpace=wrap;strokeColor=#111827;fillColor=#FFFFFF;strokeWidth=1.4;')
    # Edges are between actor and goal, with no direction arrows.
    for aid,(x,y,side,assoc) in actor_coords.items():
        for c in assoc:
            style='edgeStyle=none;html=0;rounded=0;endArrow=none;startArrow=none;strokeColor=#64748B;strokeWidth=1.2;'
            style+=('exitX=1;exitY=0.5;entryX=0;entryY=0.5;' if side=='left' else 'exitX=0;exitY=0.5;entryX=1;entryY=0.5;')
            e=cell(root,f'assoc-{aid}-{c}','',style,edge=True,source='actor-'+aid,target=f'uc-{c}')
            ET.SubElement(e,'mxGeometry',dict(relative='1', **{'as':'geometry'}))
    for i,(source,target) in enumerate(p['includes']):
        assert target==source+1, 'Include goals must be adjacent to preserve readable routing'
        e=cell(root,f'include-{i}','«include»','edgeStyle=none;html=0;dashed=1;dashPattern=5 4;endArrow=open;endFill=0;strokeColor=#334155;strokeWidth=1.4;fontFamily=Arial;fontSize=16;exitX=0.5;exitY=1;entryX=0.5;entryY=0;',edge=True,source=f'uc-{source}',target=f'uc-{target}')
        g=ET.SubElement(e,'mxGeometry',dict(relative='1', **{'as':'geometry'}));ET.SubElement(g,'mxPoint',dict(x='88',y='0', **{'as':'offset'}))
    # Referential integrity and shape spacing are checked before writing.
    ids=[c.get('id') for c in root.findall('mxCell')]
    assert len(ids)==len(set(ids))
    for c in root.findall('mxCell'):
        for attr in ['source','target','parent']:
            if c.get(attr):assert c.get(attr) in ids
    p['width']=1200;p['height']=height
    return model

def main():
    source=Path('D:/DATN/qttb-be')
    for p in PAGES:
        for name in p['sources']:
            assert (source/name).is_file(), name
    mxfile=ET.Element('mxfile',dict(host='app.diagrams.net',modified='2026-12-01T00:00:00.000Z',agent='UNIASSET',version='24.7.17',type='device',compressed='false'))
    for i,p in enumerate(PAGES):
        d=ET.SubElement(mxfile,'diagram',dict(id=f'uniasset-uc-{i:02d}',name=p['name']))
        m=model_for(p,i);d.append(m)
        ET.ElementTree(m).write(OUT/f'page-{i:02d}.xml',encoding='utf-8',xml_declaration=True)
    dest=OUT/'UNIASSET_UseCases.drawio'
    ET.ElementTree(mxfile).write(dest,encoding='utf-8',xml_declaration=True)
    index={
        'date':'2026-12-01','diagram_pages':len(PAGES),
        'use_case_nodes':sum(len(p['cases']) for p in PAGES),
        'associations':sum(len(a[3]) for p in PAGES for a in p['actors']),
        'include_relations':sum(len(p['includes']) for p in PAGES),
        'diagram_sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),
        'notes':'Editable native mxGraph shapes. Independent deliverable; original thesis and diagrams are not modified.',
        'pages':PAGES,
    }
    (OUT/'usecase-index.json').write_text(json.dumps(index,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:index[k] for k in ['diagram_pages','use_case_nodes','associations','include_relations']}))

if __name__=='__main__':main()
