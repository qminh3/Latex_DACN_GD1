from pathlib import Path
import xml.etree.ElementTree as ET
import textwrap,json,hashlib,html

OUT=Path(__file__).resolve().parent
COLORS={'C':'#F1F5F9','M1':'#E6F0FF','M2':'#E7F6EC','M3':'#FFF3D6','M4':'#FFEBDD','M5':'#E1F5F4','M6':'#EEE8FF'}
TEXT='text;html=1;whiteSpace=wrap;strokeColor=none;fillColor=none;fontFamily=Arial;align=center;verticalAlign=middle;'
PAGES=[]

def add_cell(root,cid,value='',style='',vertex=False,edge=False,source=None,target=None):
    a={'id':cid,'value':value,'style':style,'parent':'1'}
    if vertex:a['vertex']='1'
    if edge:a['edge']='1'
    if source:a['source']=source
    if target:a['target']=target
    return ET.SubElement(root,'mxCell',a)

def box(root,cid,value,x,y,w,h,style):
    c=add_cell(root,cid,value,style,vertex=True)
    ET.SubElement(c,'mxGeometry',{'x':str(x),'y':str(y),'width':str(w),'height':str(h),'as':'geometry'})
    return c

def new_graph(height):
    m=ET.Element('mxGraphModel',{'dx':'1600','dy':str(height),'grid':'0','gridSize':'10','guides':'1','tooltips':'1','connect':'1','arrows':'1','fold':'1','page':'1','pageScale':'1','pageWidth':'1600','pageHeight':str(height),'math':'0','shadow':'0'})
    r=ET.SubElement(m,'root');ET.SubElement(r,'mxCell',id='0');ET.SubElement(r,'mxCell',id='1',parent='0')
    return m,r

def edge(root,cid,source,target,kind='association',points=(),anchors=None,condition='',offset=(0,0)):
    base='edgeStyle=none;html=1;rounded=0;fontFamily=Arial;fontSize=21;strokeWidth=1.5;'
    value=''
    if kind=='association':base+='endArrow=none;startArrow=none;strokeColor=#596579;'
    elif kind=='generalization':base+='endArrow=block;endFill=0;endSize=20;strokeColor=#202C3C;'
    else:
        base+='dashed=1;dashPattern=6 4;endArrow=open;endFill=0;endSize=16;strokeColor=#26364C;labelBackgroundColor=#FFFFFF;'
        value='«'+kind+'»'+('<br/><span style="font-size:18px">['+html.escape(condition)+']</span>' if condition else '')
    if anchors:
        ex,ey,tx,ty=anchors;base+=f'exitX={ex};exitY={ey};entryX={tx};entryY={ty};'
    c=add_cell(root,cid,value,base,edge=True,source=source,target=target)
    g=ET.SubElement(c,'mxGeometry',{'relative':'1','as':'geometry'})
    if points:
        arr=ET.SubElement(g,'Array',{'as':'points'})
        for x,y in points:ET.SubElement(arr,'mxPoint',{'x':str(x),'y':str(y)})
    if offset!=(0,0):ET.SubElement(g,'mxPoint',{'x':str(offset[0]),'y':str(offset[1]),'as':'offset'})

def actor(root,aid,label,side,y,external=False):
    x=80 if side=='left' else 1440
    if external:
        x=3 if side=='left' else 1370
        box(root,'actor-'+aid,'«dịch vụ ngoài»<br/><b>'+html.escape(label).replace('\n','<br/>')+'</b>',x,y,225,95,
            'rounded=1;arcSize=12;html=1;whiteSpace=wrap;fillColor=#FFF2CC;strokeColor=#A98628;fontFamily=Arial;fontSize=23;align=center;verticalAlign=middle;')
        return {'x':x,'y':y,'w':225,'h':95,'side':side,'label':label}
    box(root,'actor-'+aid,html.escape(label).replace('\n','<br/>'),x,y,65,92,
        'shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;whiteSpace=wrap;fontFamily=Arial;fontSize=25;labelWidth=245;align=center;strokeColor=#26354A;strokeWidth=1.6;fillColor=#FFFFFF;')
    return {'x':x,'y':y,'w':65,'h':92,'side':side,'label':label}

def usecase(root,uid,label,x,y,w,h,color,ep=None):
    lines=textwrap.wrap(label,width=28,break_long_words=False,break_on_hyphens=False)
    assert len(lines)<=2,(uid,label)
    val='<div style="font-size:18px;color:#526071">'+html.escape(uid)+'</div>'
    val+='<div style="font-size:26px;line-height:1.08">'+'<br/>'.join(map(html.escape,lines))+'</div>'
    if ep:val+='<div style="font-size:16px;font-style:italic;margin-top:5px">Điểm mở rộng: '+html.escape(ep)+'</div>'
    box(root,'uc-'+uid,val,x,y,w,h,
        'ellipse;html=1;whiteSpace=wrap;fillColor='+color+';strokeColor=#596579;strokeWidth=1.6;fontFamily=Arial;fontSize=26;align=center;verticalAlign=middle;spacing=5;shadow=1;')
    return {'x':x,'y':y,'w':w,'h':h,'label':label}

def assoc(root,aid,a,uid,u,lane=0):
    side=a['side'];near=(side=='left' and u['x']<800) or (side=='right' and u['x']>800)
    sy=a['y']+a['h']/2;ty=u['y']+u['h']/2
    anchors=(1,.5,0,.5) if side=='left' else (0,.5,1,.5)
    points=[]
    # Close same-side links stay straight. Long links use the reserved inner margin;
    # links to the far column cross only the empty band above that row.
    if not near:
        sx=286+lane*12 if side=='left' else 1340-lane*12
        gap=u['y']-23
        points=[(sx,sy),(sx,gap),(800,gap),(800,ty)]
    elif abs(sy-ty)>390:
        sx=286+lane*12 if side=='left' else 1340-lane*12
        points=[(sx,sy),(sx,ty)]
    edge(root,'assoc-'+aid+'-'+uid,'actor-'+aid,'uc-'+uid,points=points,anchors=anchors)

def finish(name,module,model,actors,cases,relations,notes):
    ids=[c.get('id') for c in model.find('root').findall('mxCell')];assert len(ids)==len(set(ids))
    for c in model.iter('mxCell'):
        for k in ['source','target','parent']:
            if c.get(k):assert c.get(k) in ids
    PAGES.append({'name':name,'module':module,'model':model,'actors':actors,'cases':cases,'relations':relations,'notes':notes})

def detail(name,module,case_specs,actor_specs,relations=(),inheritances=(),notes=''):
    rows=max(c[3] for c in case_specs)+1
    bottom=280+(rows-1)*210+175;height=bottom+150
    m,r=new_graph(height)
    box(r,'title','<b>'+html.escape(name.split(' - ',1)[1])+'</b>',25,20,1550,60,TEXT+'fontSize=34;fontColor=#153758;')
    box(r,'boundary','',270,125,1070,bottom-125,'rounded=0;html=1;fillColor=#FFFFFF;strokeColor=#596579;strokeWidth=1.7;')
    box(r,'system','<b>UNIASSET — '+html.escape(module)+'</b>',290,145,1030,40,TEXT+'fontSize=25;')
    cases={}
    for uid,label,col,row,*ep in case_specs:
        cases[uid]=usecase(r,uid,label,340 if col==0 else 870,280+row*210,390,120,COLORS[module[:2]],ep[0] if ep else None)
    actors={}
    for i,(aid,label,side,y,links,*extra) in enumerate(actor_specs):
        actors[aid]=actor(r,aid,label,side,y,bool(extra and extra[0]))
        for uid in links:assoc(r,aid,actors[aid],uid,cases[uid],i%4)
    for child,parent in inheritances:
        a,b=actors[child],actors[parent];same=a['side']==b['side'];assert same
        x=230 if a['side']=='left' else 1370
        anc=(1,.5,1,.5) if a['side']=='left' else (0,.5,0,.5)
        edge(r,'generalization-'+child,'actor-'+child,'actor-'+parent,'generalization',[(x,a['y']+46),(x,b['y']+46)],anc)
    for i,(kind,source,target,condition) in enumerate(relations):
        a,b=cases[source],cases[target]
        if a['y']==b['y']:
            if kind=='extend':
                # Routed above the row, keeping guards away from both ellipses.
                y=a['y']-55;points=[(a['x']+195,y),(b['x']+195,y)];anc=(.5,0,.5,0);off=(0,-17)
            else:
                points=[];anc=(1,.5,0,.5) if a['x']<b['x'] else (0,.5,1,.5);off=(0,-22)
        elif a['x']==b['x']:
            assert abs(a['y']-b['y'])<=210
            points=[];anc=(.5,1,.5,0) if a['y']<b['y'] else (.5,0,.5,1);off=(145,0)
        else:
            raise ValueError(('Define explicit cross-row relationship',source,target))
        edge(r,'rel-'+str(i),'uc-'+source,'uc-'+target,kind,points,anc,condition,off)
    box(r,'notes',html.escape(notes).replace('\n','<br/>'),35,bottom+20,1530,100,TEXT+'align=left;fontSize=21;fontColor=#46566B;')
    finish(name,module,m,actors,cases,relations,notes)

def overview():
    m,r=new_graph(2090)
    box(r,'title','<b>UNIASSET — Hệ thống quản lý tài sản và mua sắm</b>',20,18,1560,65,TEXT+'fontSize=34;fontColor=#153758;')
    box(r,'boundary','',265,110,1080,1850,'rounded=1;arcSize=3;html=1;fillColor=#FFFFFF;strokeColor=#596579;strokeWidth=1.8;')
    groups=[
        ('C','Chức năng dùng chung',145,345,[
            ('UC-C-01','Đăng nhập và quản lý phiên',0,0),('UC-C-02','Quản trị người dùng và quyền',1,0),
            ('UC-C-03','Gửi thông báo nghiệp vụ',0,1),('UC-C-04','Lưu / tra cứu chứng từ',1,1)]),
        ('M1','Module 1 — Quản lý hàng hóa',515,220,[('UC-TQ-M1A','Quản lý danh mục hàng hóa',0,0),('UC-TQ-M1B','Tra cứu hàng hóa',1,0)]),
        ('M2','Module 2 — Quản lý nhà cung cấp',755,220,[('UC-TQ-M2A','Quản lý hồ sơ doanh nghiệp',0,0),('UC-TQ-M2B','Quản lý ngành hàng và đánh giá',1,0)]),
        ('M3','Module 3 — Quản lý kế hoạch mua sắm',995,220,[('UC-TQ-M3A','Lập / tổng hợp kế hoạch',0,0),('UC-TQ-M3B','Thẩm định / duyệt kế hoạch',1,0)]),
        ('M4','Module 4 — Quản lý đấu thầu',1235,220,[('UC-TQ-M4A','Quản lý gói thầu và HSMT',0,0),('UC-TQ-M4B','Dự thầu và chọn nhà thầu',1,0)]),
        ('M5','Module 5 — Quản lý hợp đồng và PO',1475,220,[('UC-TQ-M5A','Hoàn thiện hợp đồng và PO',0,0),('UC-TQ-M5B','Theo dõi giao hàng / khoản trả',1,0)]),
        ('M6','Module 6 — Quản lý kho và tài sản',1715,220,[('UC-TQ-M6A','Tiếp nhận và nhập kho',0,0),('UC-TQ-M6B','Quản lý vòng đời tài sản',1,0)]),
    ]
    cases={}
    for group,title,y,h,nodes in groups:
        box(r,'group-'+group,'',285,y,1040,h,'rounded=0;html=1;fillColor='+COLORS[group]+';fillOpacity=22;strokeColor=#A1ACBA;strokeWidth=1;')
        box(r,'group-title-'+group,'<b>'+html.escape(title)+'</b>',300,y+9,1010,35,TEXT+'fontSize=25;')
        for uid,label,col,row in nodes:
            cases[uid]=usecase(r,uid,label,345 if col==0 else 875,y+62+row*140,385,115,COLORS[group])
    specs=[
        ('user','Người dùng','left',210,['UC-C-01']),
        ('admin','Quản trị\nhệ thống','left',400,['UC-C-02']),
        ('staff','Nhân viên\nđơn vị','left',840,['UC-TQ-M1B','UC-TQ-M3A','UC-TQ-M6B']),
        ('qlts','Cán bộ QLTS\n(P-QT-CSVC)','left',1220,['UC-TQ-M1A','UC-TQ-M2A','UC-TQ-M2B','UC-TQ-M3A','UC-TQ-M4A','UC-TQ-M4B','UC-TQ-M5A','UC-TQ-M5B','UC-TQ-M6A','UC-TQ-M6B']),
        ('smtp','Email SMTP','right',190,['UC-C-03'],True),
        ('storage','Lưu trữ tệp\nS3 / MinIO','right',345,['UC-C-04'],True),
        ('finance','Tài chính\n(P-TC)','right',1000,['UC-TQ-M3B','UC-TQ-M4B']),
        ('board','Ban Giám hiệu','right',1250,['UC-TQ-M3B','UC-TQ-M4B']),
        ('supplier','Doanh nghiệp\ncung cấp','right',1600,['UC-TQ-M2A','UC-TQ-M2B','UC-TQ-M4B','UC-TQ-M5A','UC-TQ-M5B']),
    ]
    actors={}
    for i,(aid,label,side,y,links,*ext) in enumerate(specs):
        actors[aid]=actor(r,aid,label,side,y,bool(ext and ext[0]))
        for uid in links:assoc(r,aid,actors[aid],uid,cases[uid],i%4)
    edge(r,'admin-is-user','actor-admin','actor-user','generalization',[(235,446),(235,256)],(1,.5,1,.5))
    note='Sơ đồ tổng quan gom các mục tiêu theo module. Quyền chi tiết xem từng sơ đồ con; quản trị kỹ thuật không thay thẩm quyền nghiệp vụ.'
    box(r,'notes',html.escape(note),35,1980,1530,70,TEXT+'fontSize=21;fontColor=#46566B;align=left;')
    finish('00 - Tổng quan hệ thống theo module','Tổng quan',m,actors,cases,[],note)

overview()

detail('01 - Module 1 — Quản lý hàng hóa','M1 — Quản lý hàng hóa',[
    ('UC-M1-01','Tra cứu danh mục hàng hóa',0,0,'lọc danh mục'),
    ('UC-M1-02','Lọc / tìm kiếm hàng hóa',1,0),
    ('UC-M1-03','Xem thông tin hàng hóa',0,1),
    ('UC-M1-04','Quản lý mặt hàng',0,2),
    ('UC-M1-05','Kiểm tra dữ liệu hàng hóa',1,2),
    ('UC-M1-06','Quản lý loại và nhóm hàng',0,3,'ngừng dùng danh mục'),
    ('UC-M1-07','Ngừng dùng nhóm / loại hàng',1,3),
],[
    ('staff','Người dùng\nnội bộ','left',280,['UC-M1-01','UC-M1-03']),
    ('catalog','Cán bộ quản lý\ndanh mục','left',760,['UC-M1-04','UC-M1-06']),
],[
    ('extend','UC-M1-02','UC-M1-01','có tiêu chí lọc'),
    ('include','UC-M1-04','UC-M1-05',''),
    ('extend','UC-M1-07','UC-M1-06','có yêu cầu ngừng dùng hợp lệ'),
],[('catalog','staff')],
    'Cán bộ quản lý danh mục kế thừa hành vi tra cứu của người dùng nội bộ; quyền ghi vẫn cần được cấp theo phạm vi.\nSản phẩm trong danh mục khác với tài sản cá biệt được hình thành sau nhập kho.')

detail('02 - Module 2 — Quản lý nhà cung cấp','M2 — Quản lý nhà cung cấp',[
    ('UC-M2-01','Đăng ký doanh nghiệp',0,0),('UC-M2-02','Duyệt / vô hiệu hóa tài khoản',1,0),
    ('UC-M2-03','Xem hồ sơ doanh nghiệp mình',0,1),('UC-M2-04','Quản lý hồ sơ và blacklist',1,1),
    ('UC-M2-05','Đăng ký nhóm hàng cung cấp',0,2),('UC-M2-06','Đánh giá nhà cung cấp',1,2),
    ('UC-M2-07','Xem kết quả và điểm đánh giá',0,3),('UC-M2-08','Duyệt đăng ký nhóm hàng',1,3),
    ('UC-M2-09','Cập nhật hồ sơ doanh nghiệp',0,4),('UC-M2-10','Cấp nhóm hàng cho công ty',1,4),
    ('UC-M2-11','Quản lý nhân viên công ty',0,5),
],[
    ('guest','Doanh nghiệp\nchưa có tài khoản','left',220,['UC-M2-01']),
    ('supplier','Người dùng\ndoanh nghiệp','left',570,['UC-M2-03','UC-M2-05','UC-M2-07']),
    ('director','Giám đốc\ndoanh nghiệp','left',1070,['UC-M2-09','UC-M2-11']),
    ('employee','Nhân viên\ndoanh nghiệp','left',1370,[]),
    ('staff','Cán bộ quản lý\nnhà cung cấp','right',650,['UC-M2-02','UC-M2-04','UC-M2-06','UC-M2-08']),
],[('include','UC-M2-08','UC-M2-10','')],[('director','supplier'),('employee','supplier')],
    'Giám đốc và nhân viên kế thừa các hành vi chung của tài khoản doanh nghiệp đã được duyệt.\nĐăng ký tài khoản khác đăng ký nhóm hàng. Giám đốc có thêm quyền quản lý hồ sơ công ty và nhân viên.')

detail('03 - Module 3 — Quản lý kế hoạch mua sắm','M3 — Quản lý kế hoạch mua sắm',[
    ('UC-M3-01','Lập / trình ngân sách đơn vị',0,0),('UC-M3-02','Duyệt ngân sách đơn vị',1,0),
    ('UC-M3-03','Lập / gửi đề xuất mua sắm',0,1),('UC-M3-04','Xét duyệt nhu cầu đơn vị',1,1),
    ('UC-M3-05','Tổng hợp kế hoạch mua sắm',0,2),('UC-M3-06','Chọn nhu cầu đã được duyệt',1,2),
    ('UC-M3-07','Trình kế hoạch mua sắm',0,3),('UC-M3-08','Thẩm định kế hoạch',1,3,'yêu cầu bổ sung'),
    ('UC-M3-09','Phê duyệt kế hoạch',0,4),('UC-M3-10','Trả lại yêu cầu bổ sung',1,4),
    ('UC-M3-11','Tra cứu hồ sơ và lịch sử',0,5),
],[
    ('budget','Cán bộ phụ trách\nngân sách','left',210,['UC-M3-01']),
    ('unit','Người lập nhu cầu /\nđại diện đơn vị','left',490,['UC-M3-03','UC-M3-11']),
    ('qlts','Cán bộ QLTS\n(P-QT-CSVC)','left',890,['UC-M3-05','UC-M3-07','UC-M3-11']),
    ('board','Ban Giám hiệu','left',1270,['UC-M3-09']),
    ('budgethead','Người có quyền\nduyệt ngân sách','right',210,['UC-M3-02']),
    ('head','Trưởng đơn vị /\nngười duyệt nhu cầu','right',500,['UC-M3-04']),
    ('finance','Người thẩm định\nTài chính (P-TC)','right',950,['UC-M3-08','UC-M3-10']),
],[('include','UC-M3-05','UC-M3-06',''),('extend','UC-M3-10','UC-M3-08','cần bổ sung hồ sơ')],[],
    'Kế hoạch: QLTS chuẩn bị → Tài chính thẩm định → BGH phê duyệt. Trình tự này được diễn giải trong đặc tả, không dùng include thay bước.\nNgân sách đơn vị và nhu cầu mua sắm có thẩm quyền riêng, khác tuyến phê duyệt kế hoạch.')

detail('04 - Module 4 — Quản lý đấu thầu','M4 — Quản lý đấu thầu',[
    ('UC-M4-01','Quản lý gói thầu / HSMT',0,0),('UC-M4-02','Tra cứu thông báo mời thầu',1,0),
    ('UC-M4-03','Công bố / quản lý thông báo',0,1),('UC-M4-04','Soạn / sửa hồ sơ dự thầu',1,1),
    ('UC-M4-05','Sơ tuyển và so sánh báo giá',0,2),('UC-M4-06','Nộp hồ sơ dự thầu',1,2),
    ('UC-M4-07','Lập / trình phương án kết quả',0,3),('UC-M4-08','Kiểm tra hồ sơ và hạn nộp',1,3),
    ('UC-M4-09','Thẩm định phương án kết quả',0,4),('UC-M4-10','Rút hồ sơ dự thầu',1,4),
    ('UC-M4-11','Phê duyệt kết quả cuối',0,5),('UC-M4-12','Tạo hợp đồng nháp',1,5),
],[
    ('qlts','Cán bộ QLTS\n(P-QT-CSVC)','left',590,['UC-M4-01','UC-M4-03','UC-M4-05','UC-M4-07']),
    ('supplier','Đại diện /\nnhân viên NCC','right',680,['UC-M4-02','UC-M4-04','UC-M4-06','UC-M4-10']),
    ('finance','Người thẩm định\nTài chính (P-TC)','left',1110,['UC-M4-09']),
    ('board','Ban Giám hiệu','left',1370,['UC-M4-11']),
],[('include','UC-M4-06','UC-M4-08',''),('include','UC-M4-11','UC-M4-12','')],[],
    'Nộp / sửa / rút hồ sơ phụ thuộc thời hạn và trạng thái. Kết quả qua Tài chính rồi BGH; duyệt cuối bao gồm tạo hợp đồng nháp.\nĐấu thầu là Module 4 riêng. Hợp đồng nháp tạo sau duyệt kết quả được tiếp tục xử lý tại Module 5.')

detail('05 - Module 5 — Hợp đồng và phiếu gọi hàng','M5 — Quản lý hợp đồng và PO',[
    ('UC-M5-01','Hoàn thiện thông tin hợp đồng',0,0),('UC-M5-02','Tra cứu hợp đồng / bảng hàng',1,0),
    ('UC-M5-03','Ghi nhận ký HĐ thầu kế hoạch',0,1),('UC-M5-04','Chuẩn bị PO kế hoạch nháp',1,1),
    ('UC-M5-05','Phát hành / quản lý PO',0,2),('UC-M5-06','Phản hồi PO / báo đợt giao',1,2),
    ('UC-M5-07','Ghi nhận khoản tiền đã trả',0,3),('UC-M5-08','Theo dõi giao hàng / khoản trả',1,3),
    ('UC-M5-09','Đối chiếu tiến độ PO',0,4,'quyết định xử lý thiếu'),('UC-M5-10','Đóng thiếu theo thỏa thuận',1,4),
    ('UC-M5-11','Hoàn tất PO đủ hàng',0,5),('UC-M5-12','Từ chối ký hợp đồng',1,5),
],[
    ('qlts','Cán bộ QLTS\nđược phân quyền','left',820,['UC-M5-01','UC-M5-03','UC-M5-05','UC-M5-07','UC-M5-09','UC-M5-10','UC-M5-11']),
    ('supplier','Đại diện /\nnhân viên NCC','right',810,['UC-M5-02','UC-M5-06','UC-M5-08','UC-M5-12']),
],[('include','UC-M5-03','UC-M5-04',''),('extend','UC-M5-10','UC-M5-09','thiếu; có thỏa thuận; hết vướng mắc')],[],
    'Điểm mở rộng của đối chiếu tiến độ là quyết định xử lý phần thiếu; người dùng có thể chỉ xem tiến độ mà không đóng thiếu.\nGhi nhận tiền độc lập với giao nhận, theo chứng từ ngoài hệ thống. Include tạo PO chỉ áp dụng HĐ đấu thầu kế hoạch.')

detail('06A - Module 6 — Tiếp nhận và nhập kho','M6 — Quản lý kho và tài sản',[
    ('UC-M6-01','Quản lý vị trí và kho',0,0),('UC-M6-02','Phân công nghiệm thu',1,0),
    ('UC-M6-03','Tiếp nhận / lưu kho tạm',0,1),('UC-M6-04','Lập / xác nhận nghiệm thu',1,1,'xử lý hàng không đạt'),
    ('UC-M6-05','Tra cứu phiếu nhập / tài sản',0,2),('UC-M6-06','Xử lý phần hàng không đạt',1,2),
    ('UC-M6-07','Xác nhận nhập kho phần đạt',0,3),('UC-M6-08','Tạo tài sản và lưu nguồn',1,3),
],[
    ('qlts','Cán bộ tiếp nhận /\nnhập kho QLTS','left',610,['UC-M6-01','UC-M6-03','UC-M6-05','UC-M6-06','UC-M6-07']),
    ('assigner','Người có quyền\nphân công nghiệm thu','right',220,['UC-M6-02']),
    ('acceptor','Người được\nphân công nghiệm thu','right',560,['UC-M6-04']),
],[('extend','UC-M6-06','UC-M6-04','có hàng không đạt'),('include','UC-M6-07','UC-M6-08','')],[],
    'Lưu kho tạm chưa sinh tài sản. Chỉ nhập phần nghiệm thu đạt còn lại; nhập chính thức bao gồm tạo tài sản và giữ nguồn.\nNgười nghiệm thu cần phân công còn hiệu lực. Đây là góc nhìn A của Module 6, không phải một module độc lập.')

detail('06B - Module 6 — Vòng đời tài sản','M6 — Quản lý kho và tài sản',[
    ('UC-M6-09','Yêu cầu cấp phát tài sản',0,0),('UC-M6-10','Thẩm định / duyệt cấp phát',1,0),
    ('UC-M6-11','Giao / nhận tài sản cấp phát',0,1,'xử lý phần từ chối'),('UC-M6-12','Xử lý tài sản bị từ chối',1,1),
    ('UC-M6-13','Thu hồi tài sản về kho',0,2),('UC-M6-14','Điều chuyển tài sản',1,2),
    ('UC-M6-15','Báo hỏng / đề nghị sửa chữa',0,3),('UC-M6-16','Duyệt / xử lý sửa chữa',1,3),
    ('UC-M6-17','Tra cứu lịch sử tài sản',0,4),('UC-M6-18','Đánh giá tình trạng tài sản',1,4),
],[
    ('unit','Người sử dụng /\nđơn vị được phân công','left',700,['UC-M6-09','UC-M6-11','UC-M6-13','UC-M6-14','UC-M6-15','UC-M6-17']),
    ('approver','Người có thẩm quyền\nduyệt cấp phát','right',235,['UC-M6-10']),
    ('qlts','Cán bộ QLTS /\nngười được phân công','right',700,['UC-M6-11','UC-M6-12','UC-M6-13','UC-M6-14']),
    ('technical','Người được quyền\nsửa chữa / đánh giá','right',1140,['UC-M6-16','UC-M6-18']),
],[('extend','UC-M6-12','UC-M6-11','có tài sản bị từ chối')],[],
    'Người sử dụng tham gia yêu cầu, kiểm nhận hoặc bàn giao; không có nghĩa được thực hiện tất cả các bước xử lý.\nMỗi luồng cấp phát, thu hồi, điều chuyển và sửa chữa có thẩm quyền riêng. Giữ nguyên ID và lịch sử của tài sản.')

mxfile=ET.Element('mxfile',{'host':'app.diagrams.net','type':'device','compressed':'false'})
index=[]
for i,p in enumerate(PAGES):
    diagram=ET.SubElement(mxfile,'diagram',{'id':f'uniasset-uml-{i:02d}','name':p['name']})
    diagram.append(p['model'])
    ET.ElementTree(p['model']).write(OUT/f'page-{i:02d}.xml',encoding='utf-8',xml_declaration=True)
    index.append({k:v for k,v in p.items() if k!='model'})
dest=OUT/'UNIASSET_UseCases_UML.drawio'
ET.ElementTree(mxfile).write(dest,encoding='utf-8',xml_declaration=True)
summary={'date':'2026-12-01','diagram_pages':len(PAGES),'business_modules':6,'style':'UML use-case; module containers, two columns, meaningful include/extend and actor generalization','diagram_sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'pages':index}
(OUT/'usecase-index.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'pages':len(PAGES),'modules':6,'useCaseNodes':sum(len(p['cases']) for p in PAGES),'relations':sum(len(p['relations']) for p in PAGES)}))
