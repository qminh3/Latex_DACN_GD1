from pathlib import Path
import re,json,hashlib,shutil,datetime,difflib
R=Path('E:/BCDATN');O=R/'output/scenario-terminology-style-20261213';O.mkdir(exist_ok=True,parents=True)
stamp=datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
B=R/'backups'/('scenario-terminology-style-'+stamp);B.mkdir(parents=True)
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
paths=[p for folder in ['Components','appendices','Images'] for p in (R/folder).rglob('*') if p.is_file()]
paths += [p for p in R.iterdir() if p.is_file() and p.suffix.lower() in ['.tex','.bib','.sty','.cls','.bst','.def']]
before={str(p.relative_to(R)):h(p) for p in paths}
(B/'hashes.json').write_text(json.dumps(before,ensure_ascii=False,indent=2),encoding='utf-8')
changes={};old={};scenario_counts={}
rx=re.compile(r'\bUC-0([1-8])\b')
protected=re.compile(r'\bUC-(?:M\d+|C)-\d+\b')
for folder in ['appendices','Components/main/usecase_specs']:
    for p in (R/folder).rglob('*.tex'):
        s=p.read_text(encoding='utf-8-sig')
        count=len(rx.findall(s))
        if count:
            t=rx.sub(r'KB-0\1',s)
            assert protected.findall(s)==protected.findall(t),p
            name=str(p.relative_to(R));changes[name]=t;old[name]=s;scenario_counts[name]=count
assert sum(scenario_counts.values())==27,scenario_counts
p=R/'Components/main/co_so_ly_thuyet.tex'
s=p.read_text(encoding='utf-8-sig')
original=s
replacements=[
('Sự phát triển mạnh mẽ của chuyển đổi số', 'Quản lý tài sản và mua sắm trong trường đại học đòi hỏi thông tin được lưu trữ thống nhất, có thể tra cứu nguồn hình thành thiết bị và theo dõi trách nhiệm của các đơn vị liên quan. Cơ sở lý thuyết của đề tài tập trung vào quản lý tài sản, quy trình mua sắm, theo dõi ngân sách và phê duyệt hồ sơ.'),
('Chương này trình bày những cơ sở nghiệp vụ', 'Chương này trình bày các khái niệm nghiệp vụ, nguyên tắc kiến trúc phần mềm và công nghệ được lựa chọn cho UNIASSET. Những nội dung này làm cơ sở phân tích yêu cầu, thiết kế dữ liệu và tổ chức các chức năng phù hợp với phạm vi quản lý thiết bị của đề tài.'),
('Về mặt mô hình dữ liệu, phương thức thứ hai', 'Theo dõi vật tư theo số lượng cần ghi nhận các lần nhập, xuất, điều chỉnh và số dư theo kho. Theo dõi tài sản định danh tập trung vào nguồn hình thành, vị trí, tình trạng và lịch sử của từng thiết bị. Đề tài sử dụng sự phân biệt này để xác định phạm vi quản lý tài sản và các chứng từ liên quan.'),
('Một hệ thống có thể lưu số dư tại thời điểm hiện tại', 'Thông tin ngân sách có thể được tổ chức thành số dư hiện tại và lịch sử các lần phân bổ, sử dụng. Số dư hỗ trợ kiểm tra hạn mức, còn lịch sử giúp tra cứu căn cứ thay đổi. Khi nhiều hồ sơ được xử lý đồng thời, việc kiểm tra và cập nhật khoản sử dụng cần được phối hợp trong cùng một giao dịch để hạn chế ghi nhận vượt hạn mức.'),
('Đối với hệ thống, đây là', 'Các nguyên tắc trên là cơ sở phân tích dữ liệu và điều kiện xử lý ngân sách. Phạm vi chức năng đã hiện thực và kết quả kiểm chứng được trình bày ở các chương hiện thực và kiểm thử.'),
('Mô hình phân lớp giúp xác định rõ trách nhiệm', r'Mô hình phân lớp giúp phân định trách nhiệm, tái sử dụng và kiểm thử các thành phần. Trong UNIASSET, một số bộ điều khiển gọi trực tiếp phương thức trên mô hình dữ liệu, còn những nghiệp vụ phức tạp được tổ chức trong lớp xử lý riêng. Vì vậy, việc phân lớp được mô tả theo trách nhiệm thực tế của mã nguồn; tầng truy cập dữ liệu có thể sử dụng các phương thức trên model thay vì yêu cầu mọi mô-đun phải có lớp Repository độc lập.'),
('Trong mã nguồn hiện hành được mô tả trong tài liệu kỹ thuật', 'Các model được sinh được tổ chức theo từng mô-đun nghiệp vụ và sử dụng lớp nền chung để cung cấp phương thức truy cập dữ liệu. Mã tùy chỉnh được đặt trong những vùng đánh dấu cần bảo toàn khi sinh lại. Cách tổ chức mã nguồn và quy trình sinh model được trình bày ở Chương~5.'),
('Một hệ thống quản trị nghiệp vụ thường cần lưu', 'Tài liệu nghiệp vụ gồm hồ sơ mời thầu, hồ sơ dự thầu, hợp đồng, biên bản tiếp nhận và hình ảnh minh chứng. Nội dung tệp có thể được lưu trên dịch vụ lưu trữ đối tượng, còn cơ sở dữ liệu lưu tên tệp, loại tài liệu và liên kết với hồ sơ. Thiết kế cần xác định quyền truy cập và cách xử lý khi tải tệp hoặc ghi hồ sơ không thành công.'),
('Redis có thể được sử dụng để lưu session', 'Redis có thể lưu thông tin phiên đăng nhập hoặc dữ liệu tạm để hỗ trợ xử lý nhanh những yêu cầu lặp lại. Dữ liệu nghiệp vụ cần lưu lâu dài và phục vụ đối chiếu được quản lý trong cơ sở dữ liệu chính.'),
('Việc tích hợp những thành phần này làm phát sinh', 'Việc tích hợp các thành phần hỗ trợ cần thống nhất cấu hình kết nối, bảo vệ thông tin xác thực, kiểm soát quyền truy cập và xử lý lỗi. Khả năng hoạt động của từng dịch vụ được đánh giá thông qua kiểm thử trên môi trường triển khai tương ứng.'),
('Các khái niệm nghiệp vụ và khảo sát sản phẩm cho thấy', 'Chương này đã trình bày các khái niệm về tài sản, mua sắm, ngân sách và phê duyệt, cùng những nguyên tắc kiến trúc và công nghệ phục vụ UNIASSET. Các nội dung trọng tâm gồm phân biệt sản phẩm với tài sản, liên kết hồ sơ mua sắm với tiếp nhận và theo dõi bàn giao độc lập với thanh toán. Kiến trúc Modular Monolith và PostgreSQL được lựa chọn để tổ chức các nghiệp vụ liên quan trong cùng một ứng dụng.'),
('Các lựa chọn này được chuyển thành tác nhân', r'Những cơ sở trên định hướng việc xác định tác nhân, chức năng và quy tắc nghiệp vụ ở Chương~\ref{chap:phan-tich-yeu-cau}. Các chương tiếp theo trình bày thiết kế, hiện thực và kết quả kiểm thử để đánh giá mức độ đáp ứng yêu cầu của hệ thống.')
]
for prefix,new in replacements:
    found=list(re.finditer(r'^'+re.escape(prefix)+r'[^\n]*',s,re.M))
    assert len(found)==1,(prefix,len(found))
    m=found[0];s=s[:m.start()]+new+s[m.end():]
assert re.findall(r'\\cite\{[^}]+\}',original)==re.findall(r'\\cite\{[^}]+\}',s)
changes[str(p.relative_to(R))]=s;old[str(p.relative_to(R))]=original
p=R/'Components/main/chuong_4.tex';s=p.read_text(encoding='utf-8-sig')
a=s.index(r'\section{Thiết kế giao dịch và xử lý lỗi}')
newtail=(R/'tmp/chapter4-ending-style-prepared-20261213.tex').read_text(encoding='utf-8')
new=s[:a]+newtail
assert re.findall(r'\\label\{[^}]+\}',s)==re.findall(r'\\label\{[^}]+\}',new)
assert re.findall(r'\\input\{[^}]+\}',s)==re.findall(r'\\input\{[^}]+\}',new)
changes[str(p.relative_to(R))]=new;old[str(p.relative_to(R))]=s
for name,t in changes.items():
    target=B/name;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(R/name,target)
    (R/name).write_text(t,encoding='utf-8')
    (O/(Path(name).name+'.diff')).write_text(''.join(difflib.unified_diff(old[name].splitlines(True),t.splitlines(True),fromfile='before',tofile='after')),encoding='utf-8')
shutil.copy2(R/'main.pdf',B/'main.pdf')
build=R/'tmp'/('scenario-terminology-style-build-'+stamp);build.mkdir()
for folder in ['Components','appendices','Images']:shutil.copytree(R/folder,build/folder)
source_ext=['.tex','.bib','.sty','.cls','.bst','.def']
for p in R.iterdir():
    if p.is_file() and p.suffix.lower() in source_ext:shutil.copy2(p,build/p.name)
for name in ['main.aux','main.bbl','main.bcf','main.run.xml','main.toc','main.out','main.lof','main.lot']:
    if (R/name).exists():shutil.copy2(R/name,build/name)
snapshot={str(p.relative_to(R)):h(p) for p in paths}
(build/'source-hashes.json').write_text(json.dumps(snapshot,ensure_ascii=False,indent=2),encoding='utf-8')
state={'backup':str(B),'build':str(build),'changed_sources':list(changes),'scenario_replacements':scenario_counts,'total_replacements':sum(scenario_counts.values()),'chapter2_paragraphs_rewritten':len(replacements),'protected_code_pattern':protected.pattern}
(O/'state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(state,ensure_ascii=False))

