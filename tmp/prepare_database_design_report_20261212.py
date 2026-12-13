from pathlib import Path
import re,json,hashlib,difflib,shutil,datetime
R=Path('E:/BCDATN')
O=R/'output/database-design-report-20261212'
O.mkdir(parents=True,exist_ok=True)
repo=Path('D:/DATN/qttb-be')
model_audit=json.loads((R/'output/erd-review-20261212/model-audit.json').read_text(encoding='utf-8'))
old=(R/'Components/main/chuong_4_data_dictionary.tex').read_text(encoding='utf-8-sig')
source_paths={}
def current_meta(table,field):
    info=model_audit[table]
    path=repo/info['path']
    text=path.read_text(encoding='utf-8-sig')
    source_paths[str(path)]=hashlib.sha256(path.read_bytes()).hexdigest()
    original=next(x for x in info['fields'] if x['name']==field)
    attr=original['attribute']
    m=re.search(r'^        '+re.escape(attr)+r': \{\s*\n(.*?)^        \}',text,re.M|re.S)
    assert m,(table,field)
    block=m[1]
    typ=re.search(r'type:\s*DataTypes\.([^\n]+)',block)[1].rstrip().rstrip(',')
    nullable=re.search(r'allowNull:\s*(true|false)',block)
    assert nullable,(table,field)
    primary=bool(re.search(r'primaryKey:\s*true',block))
    refs=re.search(r'''references:\s*\{\s*model:\s*['"]([^'"]+)['"],\s*key:\s*['"]([^'"]+)['"]''',block)
    meta={'type':typ,'nullable':nullable[1]=='true','primaryKey':primary,'references':{'table':refs[1],'key':refs[2]} if refs else None}
    for key in ['type','nullable','primaryKey','references']:
        assert meta[key]==original[key],(table,field,key,meta[key],original[key])
    return meta
def sqltype(s):
    if s.startswith('STRING'):return s.replace('STRING','VARCHAR',1)
    if s=='DECIMAL':return 'NUMERIC'
    if s.startswith('DECIMAL('):return s.replace('DECIMAL','NUMERIC',1)
    if s=='DATEONLY':return 'DATE'
    if s=='DATE':return 'Ngày giờ'
    assert s in ['UUID','BOOLEAN','INTEGER','SMALLINT','TEXT','JSONB'],s
    return s
def tt(s):return r'\texttt{'+s.replace('_',r'\_')+'}'
def path(s):return r'\path{'+s+'}'
titles={
'roles':'Vai trò','users':'Tài khoản nội bộ','departments':'Đơn vị',
'facilities':'Cơ sở','buildings':'Tòa nhà','rooms':'Phòng','warehouses':'Kho',
'categories':'Loại sản phẩm','products':'Sản phẩm','items':'Tài sản',
'purchase_request_forms':'Đề xuất mua sắm','proposal_items':'Dòng đề xuất mua sắm',
'procurement_plans':'Kế hoạch mua sắm','procurement_plan_items':'Dòng kế hoạch mua sắm',
'companies':'Doanh nghiệp','suppliers':'Tài khoản nhà cung cấp','biddings':'Gói thầu',
'bidding_participants':'Hồ sơ tham gia dự thầu','contracts':'Hợp đồng','orders':'Đơn đặt hàng',
'warehouse_receipts':'Phiếu nhập kho','warehouse_receipt_items':'Dòng phiếu nhập kho',
'asset_transfer_requests':'Nhu cầu cấp phát tài sản','transfer_request_groups':'Hồ sơ cấp phát và điều chuyển',
'item_requests':'Dòng tài sản bàn giao','item_evaluations':'Kết quả đánh giá tài sản',
'item_repair_requests':'Yêu cầu sửa chữa','maintenances':'Công việc bảo trì'}
intro={
'Tổ chức và phân quyền':'Nhóm dữ liệu này quản lý tài khoản nội bộ, vai trò và cơ cấu đơn vị. Mỗi tài khoản có thể được gắn với vai trò và đơn vị công tác; đơn vị được tổ chức theo quan hệ cha--con khi cần phân cấp. Các thông tin này là căn cứ xác định quyền chức năng và phạm vi dữ liệu của người sử dụng.',
'Cơ sở, phòng và kho':'Cơ sở, tòa nhà và phòng được tổ chức thành các bảng riêng để mô tả địa điểm sử dụng tài sản. Phòng có thể gắn với đơn vị quản lý; kho lưu thông tin cơ sở, đơn vị phụ trách và loại kho. Nhiều tài sản có thể cùng tham chiếu một vị trí.',
'Danh mục sản phẩm và tài sản':r'Bảng \texttt{categories} phân loại sản phẩm, còn \texttt{products} mô tả thông tin dùng chung của từng mẫu thiết bị. Bảng \texttt{items} quản lý từng tài sản vật lý, liên kết với sản phẩm, vị trí hiện tại và phiếu nhập nguồn. Việc phân tách này cho phép nhiều thiết bị cùng mẫu có tình trạng và lịch sử sử dụng khác nhau.',
'Đề xuất và kế hoạch mua sắm':'Đề xuất và kế hoạch mua sắm được tổ chức thành thông tin chung của hồ sơ và các dòng hàng. Thông tin chung xác định đơn vị, người lập và trạng thái xử lý; các dòng hàng lưu sản phẩm, số lượng và giá trị dự toán. Liên kết nguồn được giữ lại khi tổng hợp nhu cầu vào kế hoạch.',
'Doanh nghiệp, đấu thầu và hợp đồng':r'Bảng \texttt{companies} lưu thông tin doanh nghiệp, còn \texttt{suppliers} lưu các tài khoản sử dụng cổng nhà cung cấp. Hồ sơ tham gia dự thầu kết nối doanh nghiệp với gói thầu. Hợp đồng lưu thỏa thuận được xác nhận; đơn đặt hàng xác định nội dung gọi hàng trong quá trình thực hiện.',
'Phiếu nhập và kết quả kiểm tra':'Phiếu nhập kho lưu thông tin chung của một lần nhập; dòng phiếu nhập xác định sản phẩm, số lượng và đơn giá liên quan. Với giao nhận theo hợp đồng, hồ sơ lưu kho tạm và nghiệm thu được quản lý riêng trước khi xác nhận nhập kho chính thức.',
'Nhu cầu cấp phát và phiếu luân chuyển':'Nhu cầu cấp phát ghi nhận thiết bị mà đơn vị đề nghị được sử dụng. Khi xử lý nhu cầu, hồ sơ cấp phát hoặc điều chuyển xác định bên giao, bên nhận và từng tài sản được bàn giao. Trường hợp cần mua bổ sung, nhu cầu có thể được liên kết với đề xuất mua sắm.',
'Đánh giá, sửa chữa và bảo trì':'Kết quả đánh giá, yêu cầu sửa chữa và công việc bảo trì được liên kết với từng tài sản. Một tài sản có thể có nhiều hồ sơ trong quá trình sử dụng. Yêu cầu sửa chữa có thể tham chiếu kết quả đánh giá làm căn cứ và được tiếp tục theo dõi bằng hồ sơ thực hiện bảo trì.'}
general={
'first_name':'Tên của người dùng.','last_name':'Họ của người dùng.',
'product_id':'Sản phẩm hoặc mẫu thiết bị được tham chiếu.',
'supplier_serial':'Số sê-ri do nhà cung cấp cung cấp.',
'company_id':'Doanh nghiệp liên quan đến bản ghi.',
'supplier_id':'Doanh nghiệp cung cấp hàng hóa.',
'order_code':'Mã đơn đặt hàng.','total_actual_amount':'Tổng giá trị đơn đặt hàng.',
'order_id':'Đơn đặt hàng làm căn cứ nhập kho khi có.',
'source_prf_ids':'Danh sách mã đề xuất nguồn phục vụ tổng hợp kế hoạch.',
'barcodes':'Danh sách mã vạch của thiết bị thuộc dòng nhập.',
'item_id':'Tài sản được theo dõi hoặc xử lý.',
'department_id':'Đơn vị liên quan đến hồ sơ.',
'proposal_id':'Đề xuất mua sắm được tham chiếu.',
'plan_id':'Kế hoạch mua sắm được tham chiếu.',
'receipt_id':'Phiếu nhập kho nguồn.',
'receipt_item_id':'Dòng phiếu nhập kho nguồn.',
'quantity_received':'Số lượng tiếp nhận ghi nhận trên dòng phiếu.',
'quantity_accepted':'Số lượng được chấp nhận theo kết quả kiểm tra.',
'request_group_id':'Hồ sơ cấp phát hoặc điều chuyển chứa dòng tài sản.',
'requested_items':'Danh sách sản phẩm và số lượng đơn vị đề nghị cấp.',
'from_room_id':'Phòng giao tài sản khi có.',
'to_room_id':'Phòng nhận tài sản khi có.',
'transfer_type':'Loại nghiệp vụ bàn giao tài sản.',
'template_id':'Mẫu tiêu chí đánh giá được sử dụng.',
'request_id':'Đợt hoặc yêu cầu đánh giá được tham chiếu.'}
status={
'buildings':'Trạng thái sử dụng tòa nhà.','rooms':'Trạng thái sử dụng phòng.',
'warehouses':'Trạng thái hoạt động của kho.','categories':'Trạng thái sử dụng loại sản phẩm.',
'products':'Trạng thái sử dụng sản phẩm.','items':'Trạng thái quản lý hiện tại của tài sản.',
'purchase_request_forms':'Trạng thái xử lý đề xuất mua sắm.','procurement_plans':'Trạng thái xử lý kế hoạch mua sắm.',
'suppliers':'Trạng thái xét duyệt tài khoản nhà cung cấp.','biddings':'Trạng thái xử lý gói thầu.',
'bidding_participants':'Trạng thái hồ sơ tham gia dự thầu.','contracts':'Trạng thái thực hiện hợp đồng.',
'orders':'Trạng thái xử lý đơn đặt hàng.','warehouse_receipts':'Trạng thái xử lý phiếu nhập kho.',
'asset_transfer_requests':'Trạng thái xử lý nhu cầu cấp phát.',
'transfer_request_groups':'Trạng thái xử lý hồ sơ bàn giao.',
'item_repair_requests':'Trạng thái xử lý yêu cầu sửa chữa.'}
specific={
('roles','role_key'):'Mã vai trò dùng để xác định nhóm quyền.',
('users','role_id'):'Vai trò được gán cho tài khoản.',
('users','department_id'):'Đơn vị công tác của người dùng.',
('warehouses','department_id'):'Đơn vị phụ trách kho.',
('companies','contact_person'):'Người liên hệ đại diện doanh nghiệp.',
('suppliers','company_id'):'Doanh nghiệp sở hữu tài khoản.',
('bidding_participants','company_id'):'Doanh nghiệp nộp hồ sơ dự thầu.',
('contracts','code'):'Mã hợp đồng.',
('procurement_plans','code'):'Mã kế hoạch mua sắm.',
('asset_transfer_requests','code'):'Mã nhu cầu cấp phát.',
('departments','code'):'Mã đơn vị.',
('facilities','code'):'Mã cơ sở.',
('buildings','code'):'Mã tòa nhà.',
('rooms','code'):'Mã phòng.',
('proposal_items','allocated_quantity'):'Số lượng đã được phân bổ để đáp ứng nhu cầu.',
('proposal_items','fulfilled_quantity'):'Số lượng nhu cầu đã được đáp ứng.',
('warehouse_receipt_items','quantity_ordered'):'Số lượng đặt làm căn cứ đối chiếu.',
('warehouse_receipt_items','unit_price'):'Đơn giá của mặt hàng nhập kho.'}
new=r'''\subsection{Đặc tả các bảng dữ liệu}
\label{subsec:ch4-data-dictionary}

Các bảng dưới đây trình bày những thuộc tính chính theo từng nhóm chức năng. Mỗi bảng gồm tên thuộc tính, kiểu dữ liệu, yêu cầu bắt buộc và ý nghĩa sử dụng. Ký hiệu PK chỉ khóa chính; FK chỉ khóa ngoại cùng bảng được tham chiếu. Cột \textit{Bắt buộc} thể hiện thuộc tính có được phép để trống trong cấu trúc dữ liệu hay không; thuộc tính bắt buộc vẫn có thể được hệ thống tự sinh hoặc gán giá trị mặc định.

UUID được sử dụng cho mã định danh; VARCHAR và TEXT lưu chuỗi; NUMERIC lưu số chính xác; INTEGER lưu số nguyên; BOOLEAN lưu giá trị đúng hoặc sai; DATE lưu ngày; nhóm ngày giờ lưu thời điểm; JSONB lưu dữ liệu có cấu trúc. Các thuộc tính dùng chung như thời điểm tạo và cập nhật được lược bớt khi không ảnh hưởng đến nội dung thiết kế.

'''
tables=0;attributes=0
pattern=r'(\\subsubsection\{([^}]+)\}\n)(.*?)(?=\\subsubsection\{|\Z)'
for group in re.finditer(pattern,old,re.S):
    title=group[2]
    title_new={'Cơ sở, phòng và kho':'Cơ sở và vị trí lưu giữ',
    'Phiếu nhập và kết quả kiểm tra':'Phiếu nhập kho và thông tin kiểm tra',
    'Nhu cầu cấp phát và phiếu luân chuyển':'Cấp phát và điều chuyển tài sản'}.get(title,title)
    new+=r'\subsubsection{'+title_new+'}\n'+intro[title]+'\n\n'
    blocks=re.findall(r'\\begin\{table\}.*?\\end\{table\}',group[3],re.S)
    for block in blocks:
        name=re.search(r'\\caption\{Thuộc tính chính của \\texttt\{([^}]+)\}',block)[1].replace(r'\_','_')
        label=re.search(r'\\label\{([^}]+)\}',block)[1]
        rows=re.findall(r'^\\path\{([^}]+)\} & ([^&\n]+) & (.*?) \\\\ \\hline',block,re.M)
        tables+=1
        if name=='warehouse_receipt_inspection_units':
            new+=r'''Trên mô hình ERD, thực thể \path{warehouse_receipt_inspection_units} biểu diễn việc ghi nhận kết quả kiểm tra cho từng thiết bị trong một dòng nhập. Bảng~\ref{tab:db-warehouse-receipt-inspection-units} trình bày các thuộc tính ở mức mô hình này. Cấu trúc kiểm tra chi tiết trong phiên bản triển khai được đối chiếu tại Phụ lục~\ref{app:diagram-review}; quy trình tiếp nhận hợp đồng sử dụng các hồ sơ nghiệm thu và nhập kho đã mô tả ở trên.

\begin{table}[H]\centering\small
\caption{Thuộc tính kiểm tra từng thiết bị trong mô hình ERD}
\label{tab:db-warehouse-receipt-inspection-units}
\begin{tabularx}{\textwidth}{|p{3.8cm}|X|}\hline
\textbf{Thuộc tính} & \textbf{Ý nghĩa} \\ \hline
\path{receipt_item_id} & Dòng hàng trên phiếu nhập được kiểm tra. \\ \hline
\path{slot_index} & Số thứ tự thiết bị trong dòng hàng. \\ \hline
\path{barcode} & Mã vạch nhận diện thiết bị. \\ \hline
\path{supplier_serial} & Số sê-ri do nhà cung cấp cung cấp. \\ \hline
\path{status} & Trạng thái kiểm tra thiết bị. \\ \hline
\path{inspected_at} & Thời điểm kiểm tra. \\ \hline
\end{tabularx}
\end{table}

'''
            attributes+=6
            continue
        new+=r'\begin{table}[H]\centering\small'+'\n'
        new+=r'\caption{'+titles[name]+' ('+tt(name)+')}\n'+r'\label{'+label+'}\n'
        new+=r'''\renewcommand{\arraystretch}{1.10}
\begin{tabularx}{\textwidth}{|p{3.2cm}|p{2.35cm}|p{1.2cm}|X|}\hline
\textbf{Thuộc tính} & \textbf{Kiểu dữ liệu} & \textbf{Bắt buộc} & \textbf{Mô tả} \\ \hline
'''
        for field,oldtype,text in rows:
            attributes+=1
            meta=current_meta(name,field)
            # Retain the existing explanation except for generic or ambiguous terms.
            text=re.sub(r'^PK\. ','',text)
            text=re.sub(r'^FK đến \\path\{[^}]+\}\. ','',text)
            text=general.get(field,text)
            if field=='id':text='Khóa chính định danh bản ghi.'
            elif field=='name':text='Tên '+titles[name].lower()+'.'
            elif field=='status':text=status[name]
            text=specific.get((name,field),text)
            if meta['references']:
                ref=meta['references']
                text='FK đến '+path(ref['table']+'.'+ref['key'])+'. '+text
            elif meta['primaryKey']:text='PK. '+text
            typ=sqltype(meta['type'])
            new+=path(field)+' & '+typ+' & '+('Không' if meta['nullable'] else 'Có')+' & '+text+r' \\ \hline'+'\n'
        new+=r'\end{tabularx}'+'\n'+r'\end{table}'+'\n\n'
assert tables==29 and attributes==195,(tables,attributes)
(O/'dictionary-prepared.tex').write_text(new,encoding='utf-8')
section=(R/'tmp/database-design-report-prepared-20261212.tex').read_text(encoding='utf-8')
caption=r'\label{fig:ch4-erd-chen}'
section=section.replace(caption,caption+r'''
    \par\smallskip
    {\footnotesize
    Sơ đồ độ phân giải cao:
    \href{https://drive.google.com/file/d/1EYMwHiJX64vIpvHhDxKvVNqpYD4T_Qev/view}{Xem trên Google Drive}.
    \par}''',1)
(O/'database-design-prepared.tex').write_text(section,encoding='utf-8')
stamp=datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
B=R/'backups'/('database-design-report-'+stamp)
B.mkdir(parents=True)
allowed=['Components/main/chuong_4_database_design.tex','Components/main/chuong_4_data_dictionary.tex']
for name in allowed+['main.pdf']:
    p=B/name;p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(R/name,p)
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
allpaths=[p for folder in ['Components','appendices','Images'] for p in (R/folder).rglob('*') if p.is_file()]
allpaths += [p for p in R.iterdir() if p.is_file() and p.suffix.lower() in ['.tex','.bib','.sty','.cls','.bst','.def']]
before={str(p.relative_to(R)):h(p) for p in allpaths}
(B/'hashes.json').write_text(json.dumps(before,ensure_ascii=False,indent=2),encoding='utf-8')
for name,data in zip(allowed,[section,new]):
    original=(R/name).read_text(encoding='utf-8-sig')
    (R/name).write_text(data,encoding='utf-8')
    (O/(Path(name).name+'.diff')).write_text(''.join(difflib.unified_diff(original.splitlines(True),data.splitlines(True),fromfile='before',tofile='after')),encoding='utf-8')
build=R/'tmp'/('database-design-report-build-'+stamp)
build.mkdir()
for folder in ['Components','appendices','Images']:
    shutil.copytree(R/folder,build/folder)
for p in R.iterdir():
    if p.is_file() and p.suffix.lower() in ['.tex','.bib','.sty','.cls','.bst','.def']:
        shutil.copy2(p,build/p.name)
snapshot={str(p.relative_to(build)):h(p) for folder in ['Components','appendices','Images'] for p in (build/folder).rglob('*') if p.is_file()}
snapshot.update({p.name:h(p) for p in build.iterdir() if p.is_file()})
(build/'source-hashes.json').write_text(json.dumps(snapshot,ensure_ascii=False,indent=2),encoding='utf-8')
state={'backup':str(B),'build':str(build),'output':str(O),'allowed':allowed,
       'tables':tables,'attributes':attributes,'verifiedModels':len(source_paths),
       'model_source_hashes':source_paths,'driveLinkConfirmed':True}
(O/'state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:state[k] for k in ['backup','build','tables','attributes','verifiedModels']},ensure_ascii=False))

