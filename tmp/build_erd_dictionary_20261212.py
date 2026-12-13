from pathlib import Path
import json,re
R=Path(r'E:\BCDATN')
O=R/'output/erd-review-20261212'
models=json.loads((O/'model-audit.json').read_text(encoding='utf-8'))
entities=set(json.loads((O/'erd-entities.json').read_text(encoding='utf-8')).values())
selections='''roles: id role_key name is_active
users: id username role_id department_id first_name last_name active
departments: id parent_id code name is_active
facilities: id code name address managed_by
buildings: id facility_id code name status
rooms: id building_id department_id code name status
warehouses: id facility_id department_id parent_warehouse_id name warehouse_type status
categories: id group_category_id code name status
products: id category_id name model is_component status
items: id product_id barcode room_id warehouse_id receipt_id receipt_item_id supplier_serial status
purchase_request_forms: id proposal_code department_id proposer_id plan_id asset_request_id total_estimated_amount status
proposal_items: id proposal_id product_id proposed_quantity approved_quantity allocated_quantity fulfilled_quantity
procurement_plans: id code fiscal_year_id department_id budget_line_id purchase_method estimated_total status
procurement_plan_items: id plan_id product_id quantity estimated_unit_price estimated_total source_prf_ids
companies: id name tax_code contact_person is_active is_blacklisted
suppliers: id company_id role_id email full_name status
biddings: id bidding_code plan_id estimated_amount winning_supplier_id winning_amount status
bidding_participants: id bidding_id company_id bid_amount execution_days submitted_at status
contracts: id code bidding_id supplier_id value signed_date delivery_due_date status
orders: id order_code contract_id proposal_id supplier_id total_actual_amount expected_delivery status
warehouse_receipts: id receipt_code order_id warehouse_id receipt_date receipt_type status
warehouse_receipt_items: id receipt_id product_id quantity_ordered quantity_received quantity_accepted unit_price barcodes
warehouse_receipt_inspection_units: receipt_item_id slot_index barcode supplier_serial status inspected_at
asset_transfer_requests: id code requested_by department_id requested_items desired_location status
transfer_request_groups: id department_id asset_transfer_request_id from_room_id to_room_id transfer_type status
item_requests: id request_group_id item_id target_room_id target_warehouse_id line_status received_at
item_evaluations: id item_id evaluated_by request_id template_id condition_status total_score recommendation
item_repair_requests: id item_id evaluation_id repair_type issue_description estimated_cost status
maintenances: id item_id repair_request_id start_date end_date cost technician'''
fields={a.strip():b.split() for a,b in (line.split(':',1) for line in selections.splitlines())}
assert len(fields)==29 and {n.upper() for n in fields}==entities
groups=[
('Tổ chức và phân quyền',['roles','users','departments'],'Vai trò xác định nhóm quyền chức năng; tài khoản nội bộ gắn với vai trò và đơn vị. Phòng ban có quan hệ cha--con khi tổ chức theo nhiều cấp. Quyền trên hồ sơ vẫn phụ thuộc nhiệm vụ, trạng thái và phạm vi được giao.'),
('Cơ sở, phòng và kho',['facilities','buildings','rooms','warehouses'],'Cơ sở chứa các tòa nhà; phòng thuộc tòa nhà và có thể do một đơn vị quản lý. Kho được phân theo cơ sở, đơn vị và loại kho. Vị trí được lưu riêng để nhiều tài sản dùng chung một địa điểm.'),
('Danh mục sản phẩm và tài sản',['categories','products','items'],r'\texttt{categories} phân loại sản phẩm qua \path{products.category_id}; đây là danh mục khác với \texttt{product\_categories} và \texttt{product\_groups} của ngành hàng NCC. \texttt{products} mô tả loại/model, còn \texttt{items} lưu từng thiết bị vật lý có mã và lịch sử riêng.'),
('Đề xuất và kế hoạch mua sắm',['purchase_request_forms','proposal_items','procurement_plans','procurement_plan_items'],'Đề xuất và kế hoạch được tách thành đầu phiếu và dòng mặt hàng. Đầu phiếu lưu đơn vị, trạng thái và thông tin duyệt; dòng chi tiết lưu sản phẩm, số lượng và dự toán. Nguồn đề xuất cần được giữ khi tổng hợp kế hoạch.'),
('Doanh nghiệp, đấu thầu và hợp đồng',['companies','suppliers','biddings','bidding_participants','contracts','orders'],'Công ty là chủ thể dự thầu và ký hợp đồng; tài khoản NCC là người thao tác thuộc công ty. Hồ sơ tham gia liên kết công ty với gói thầu. Hợp đồng giữ thỏa thuận đã xác nhận, còn PO xác định lượng gọi hàng theo nguồn.'),
('Phiếu nhập và kết quả kiểm tra',['warehouse_receipts','warehouse_receipt_items','warehouse_receipt_inspection_units'],'Phiếu nhập xác định lần nhập và kho nhận; các dòng xác định mặt hàng, số lượng và đơn giá. Luồng hợp đồng còn có lưu kho tạm và nghiệm thu riêng trước khi nhập phần đạt.'),
('Nhu cầu cấp phát và phiếu luân chuyển',['asset_transfer_requests','transfer_request_groups','item_requests'],r'\texttt{asset\_transfer\_requests} lưu nhu cầu cấp phát theo đơn vị; không mặc định là di chuyển một tài sản đã biết. \texttt{transfer\_request\_groups} tập hợp phiếu xử lý, còn \texttt{item\_requests} xác định từng tài sản, vị trí nguồn/đích và kết quả nhận. Phần nhu cầu không đáp ứng có thể được xử lý bằng đề xuất mua sắm riêng.'),
('Đánh giá, sửa chữa và bảo trì',['item_evaluations','item_repair_requests','maintenances'],'Các kết quả đánh giá và hồ sơ sửa chữa gắn với đúng tài sản. Yêu cầu sửa có thể tham chiếu một kết quả đánh giá, nhưng không phải lần đánh giá nào cũng phát sinh sửa chữa. Bảo trì lưu thời gian, công việc, chi phí và người thực hiện.')
]
desc={
'id':'Khóa định danh bản ghi.','name':'Tên hiển thị của đối tượng.','code':'Mã nghiệp vụ.','status':'Trạng thái xử lý hoặc sử dụng.','is_active':'Tình trạng hoạt động.','active':'Trạng thái hoạt động của tài khoản.',
'role_key':'Mã vai trò dùng trong chính sách quyền.','username':'Tên đăng nhập nội bộ.','role_id':'Vai trò được gán.','department_id':'Đơn vị phụ trách hoặc công tác.','first_name':'Thành phần tên người dùng.','last_name':'Thành phần họ tên còn lại theo cách lưu của ứng dụng.','parent_id':'Đơn vị cha khi có phân cấp.',
'address':'Địa chỉ.','managed_by':'Người phụ trách.','facility_id':'Cơ sở liên quan.','building_id':'Tòa nhà chứa phòng.','parent_warehouse_id':'Kho cha nếu có nhiều cấp.','warehouse_type':'Loại kho phục vụ nghiệp vụ.',
'group_category_id':'Nhóm loại sản phẩm.','category_id':'Loại sản phẩm trong danh mục hàng hóa.','model':'Model hoặc ký hiệu thiết bị.','is_component':'Phân biệt mặt hàng linh kiện.','product_id':'Mặt hàng hoặc mẫu thiết bị.','barcode':'Mã vạch nhận diện tài sản.','room_id':'Phòng đang lưu giữ hoặc sử dụng.','warehouse_id':'Kho lưu giữ hoặc nhận hàng.','receipt_id':'Phiếu nhập nguồn.','receipt_item_id':'Dòng hàng trên phiếu nhập nguồn.','supplier_serial':'Số sê-ri thiết bị do NCC cung cấp.',
'proposal_code':'Mã đề xuất mua sắm.','proposer_id':'Người đề xuất.','plan_id':'Kế hoạch liên quan.','asset_request_id':'Nhu cầu cấp phát nguồn khi có.','total_estimated_amount':'Tổng dự toán của phiếu.','proposal_id':'Phiếu đề xuất sở hữu hoặc làm nguồn.','proposed_quantity':'Số lượng đề nghị.','approved_quantity':'Số lượng đã được chấp thuận.','allocated_quantity':'Phần số lượng đã phân bổ.','fulfilled_quantity':'Phần nhu cầu đã được đáp ứng.',
'fiscal_year_id':'Năm tài chính.','budget_line_id':'Dòng ngân sách liên quan.','purchase_method':'Phương thức mua sắm được xác định.','estimated_total':'Giá trị dự toán.','quantity':'Số lượng của dòng.','estimated_unit_price':'Đơn giá dự kiến.','source_prf_ids':'Danh sách đề xuất nguồn dạng JSONB; không tự tạo ràng buộc FK cho từng phần tử.',
'tax_code':'Mã số thuế doanh nghiệp.','contact_person':'Người liên hệ của công ty.','is_blacklisted':'Tình trạng hạn chế giao dịch.','company_id':'Công ty sở hữu tài khoản hoặc tham gia thầu.','email':'Email đăng nhập của tài khoản.','full_name':'Tên người dùng doanh nghiệp.',
'bidding_code':'Mã gói thầu.','estimated_amount':'Giá trị dự kiến của gói thầu.','winning_supplier_id':'Công ty được chọn sau quyết định hợp lệ.','winning_amount':'Giá trị kết quả được duyệt.','bidding_id':'Gói thầu liên quan.','bid_amount':'Giá chào tổng hợp của hồ sơ.','execution_days':'Thời gian thực hiện được đề xuất.','submitted_at':'Thời điểm nộp hồ sơ.',
'supplier_id':'Doanh nghiệp tham gia hợp đồng hoặc đơn hàng; khác tài khoản NCC.','value':'Giá trị theo hợp đồng.','signed_date':'Ngày ký được ghi nhận.','delivery_due_date':'Hạn bàn giao cam kết.','order_code':'Mã PO.','contract_id':'Hợp đồng nguồn.','total_actual_amount':'Giá trị PO.','expected_delivery':'Ngày giao dự kiến.',
'receipt_code':'Mã phiếu nhập.','order_id':'PO nguồn khi nhập từ mua sắm.','receipt_date':'Ngày nhập.','receipt_type':'Loại nguồn nhập.','quantity_ordered':'Số lượng đặt làm căn cứ.','quantity_received':'Số lượng ghi nhận trên dòng nhập.','quantity_accepted':'Phần được chấp nhận theo luồng tương ứng.','unit_price':'Đơn giá của hàng nhập.','barcodes':'Danh sách mã tài sản dạng JSONB.','slot_index':'Vị trí thiết bị trong dòng, đi cùng mã dòng khi ghi nhận.','inspected_at':'Thời điểm kiểm tra.',
'requested_by':'Người gửi nhu cầu hoặc phiếu.','requested_items':'Danh sách mặt hàng và lượng cần cấp dạng JSONB.','desired_location':'Địa điểm sử dụng mong muốn.','asset_transfer_request_id':'Nhu cầu cấp phát nguồn khi có.','from_room_id':'Phòng nguồn khi có.','to_room_id':'Phòng đích khi có.','transfer_type':'Loại nghiệp vụ luân chuyển.','request_group_id':'Phiếu nhóm sở hữu dòng.','item_id':'Tài sản cụ thể chịu tác động.','target_room_id':'Phòng nhận khi có.','target_warehouse_id':'Kho nhận khi có.','line_status':'Trạng thái xử lý riêng của dòng.','received_at':'Thời điểm nhận thực tế.',
'evaluated_by':'Người ghi đánh giá.','request_id':'Đợt/yêu cầu đánh giá nguồn.','template_id':'Mẫu tiêu chí sử dụng.','condition_status':'Kết luận tình trạng.','total_score':'Tổng điểm đánh giá.','recommendation':'Khuyến nghị sử dụng hoặc xử lý.','evaluation_id':'Kết quả đánh giá liên quan khi có.','repair_type':'Loại sửa chữa.','issue_description':'Mô tả hư hỏng.','estimated_cost':'Chi phí dự kiến.','repair_request_id':'Yêu cầu sửa chữa nguồn khi có.','start_date':'Ngày bắt đầu.','end_date':'Ngày kết thúc.','cost':'Chi phí ghi nhận của công việc.','technician':'Người hoặc đơn vị thực hiện.'
}
def path(s):return r'\path{'+s+'}'
def tt(s):return r'\texttt{'+s.replace('_',r'\_')+'}'
def kind(t):
 for key,val in [('UUID','UUID'),('JSONB','JSONB'),('BOOLEAN','Boolean'),('DATEONLY','Ngày'),('DATE','Ngày/giờ'),('DECIMAL','Số thập phân'),('INTEGER','Số nguyên'),('SMALLINT','Số nguyên'),('STRING','Chuỗi'),('TEXT','Văn bản')]:
  if key in t:return val
 return 'Giá trị chọn'
s=r'''\subsection{Thuộc tính chính của các thực thể trong ERD}
\label{subsec:ch4-data-dictionary}
Các bảng sau mô tả những thuộc tính chính của 29 thực thể trên Hình~\ref{fig:ch4-erd-chen}, theo nhóm nghiệp vụ. Tên cột và khóa tham chiếu được đối chiếu với model trong mã nguồn; đây không phải danh sách toàn bộ cột của database. Các trường chung như thời điểm tạo, cập nhật và người xử lý được lược bớt khi không ảnh hưởng nội dung giải thích. PK là khóa chính, FK là khóa ngoại; dữ liệu JSONB không tự có ràng buộc tham chiếu cho từng phần tử.

'''
count=0
for title,names,prose in groups:
 s+=r'\subsubsection{'+title+'}\n'+prose+'\n\n'
 for name in names:
  inspection=name=='warehouse_receipt_inspection_units'
  if inspection:
   s+=r'''Bảng kiểm tra từng thiết bị có trên ERD nhưng cần xác minh ở môi trường triển khai: controller còn kiểm tra sự tồn tại của bảng, trong khi migration dọn bảng rỗng có thể xóa bảng này. Thuộc tính dưới đây mô tả góc nhìn kiểm tra và cách controller tham chiếu, không khẳng định bảng đang hoạt động trên mọi database. Xem Phụ lục~\ref{app:diagram-review}.

'''
  s+=r'\begin{table}[H]\centering\small'+'\n'+r'\caption{Thuộc tính chính của '+tt(name)+'}\n'+r'\label{tab:db-'+name.replace('_','-')+'}\n'+r'\renewcommand{\arraystretch}{1.10}'+'\n'+r'\begin{tabularx}{\textwidth}{|p{3.3cm}|p{1.65cm}|X|}\hline'+'\n'+r'\textbf{Thuộc tính} & \textbf{Nhóm kiểu} & \textbf{Ý nghĩa và liên kết} \\ \hline'+'\n'
  for field in fields[name]:
   count+=1
   if inspection:
    types={'receipt_item_id':'UUID','slot_index':'Số nguyên','barcode':'Chuỗi','supplier_serial':'Chuỗi','status':'Chuỗi','inspected_at':'Ngày/giờ'}
    typ=types[field];prefix=''
   else:
    candidates=[f for f in models[name]['fields'] if f['name']==field]
    assert len(candidates)==1,(name,field)
    meta=candidates[0];typ=kind(meta['type'] or '');prefix='PK. ' if meta['primaryKey'] else ''
    if meta['references']:prefix+='FK đến '+path(meta['references']['table']+'.'+meta['references']['key'])+'. '
   text=desc[field]
   if name=='maintenances' and field=='request_id':text='Yêu cầu luân chuyển liên quan.'
   s+=path(field)+' & '+typ+' & '+prefix+text+r' \\ \hline'+'\n'
  s+=r'\end{tabularx}'+'\n'+r'\end{table}'+'\n\n'
assert s.count(r'\caption{Thuộc tính chính của ')==29
(O/'dictionary-prepared.tex').write_text(s,encoding='utf-8')
(O/'dictionary-audit.json').write_text(json.dumps({'entities':list(fields),'entityCount':29,'selectedAttributes':count,'verifiedModels':28,'inspectionTableStatus':'not verified at runtime; controller and conditional cleanup both reference it'},ensure_ascii=False,indent=2),encoding='utf-8')
print('Prepared 29 entity dictionaries with',count,'selected attributes.')
