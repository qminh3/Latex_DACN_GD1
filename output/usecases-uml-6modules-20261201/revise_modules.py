from pathlib import Path

p=Path(__file__).with_name('build_uml.py')
s=p.read_text(encoding='utf-8')
# Existing inventory module becomes M6. All its case IDs move together.
s=s.replace('M5','M6').replace('Module 5','Module 6').replace("'05A -", "'06A -").replace("'05B -", "'06B -")
s=s.replace("'M4':'#FFEBDD','M6':'#EEE8FF'", "'M4':'#FFEBDD','M5':'#E1F5F4','M6':'#EEE8FF'")
a=s.index("detail('04B -")
b=s.index("detail('06A -")
part=s[a:b].replace("'04B - Module 4 — Hợp đồng, PO và khoản trả'", "'05 - Module 5 — Hợp đồng và phiếu gọi hàng'")
part=part.replace('M4 — Quản lý quy trình mua sắm','M5 — Quản lý hợp đồng và PO')
for n in range(13,25):
    part=part.replace(f'UC-M4-{n:02d}',f'UC-M5-{n-12:02d}')
s=s[:a]+part+s[b:]
s=s.replace("'04A - Module 4 — Đấu thầu và lựa chọn NCC'", "'04 - Module 4 — Quản lý đấu thầu'")
s=s.replace('M4 — Quản lý quy trình mua sắm','M4 — Quản lý đấu thầu')
s=s.replace('Đây là góc nhìn A của Module 4; hợp đồng, PO và theo dõi khoản trả ở góc nhìn B, không phải module mới.',
            'Đấu thầu là Module 4 riêng. Hợp đồng nháp tạo sau duyệt kết quả được tiếp tục xử lý tại Module 5.')
s=s.replace('new_graph(1850)','new_graph(2090)').replace('1080,1610','1080,1850')
s=s.replace("('M4','Module 4 — Quản lý quy trình mua sắm',1235,220,[('UC-TQ-M4A','Quản lý đấu thầu và kết quả',0,0),('UC-TQ-M4B','Theo dõi hợp đồng và PO',1,0)]),",
    "('M4','Module 4 — Quản lý đấu thầu',1235,220,[('UC-TQ-M4A','Quản lý gói thầu và HSMT',0,0),('UC-TQ-M4B','Dự thầu và chọn nhà thầu',1,0)]),\n        ('M5','Module 5 — Quản lý hợp đồng và PO',1475,220,[('UC-TQ-M5A','Hoàn thiện hợp đồng và PO',0,0),('UC-TQ-M5B','Theo dõi giao hàng / khoản trả',1,0)]),")
s=s.replace("'Module 6 — Quản lý kho và tài sản',1475", "'Module 6 — Quản lý kho và tài sản',1715")
s=s.replace("'UC-TQ-M4A','UC-TQ-M4B','UC-TQ-M6A'", "'UC-TQ-M4A','UC-TQ-M4B','UC-TQ-M5A','UC-TQ-M5B','UC-TQ-M6A'")
s=s.replace("'right',970,['UC-TQ-M3B','UC-TQ-M4A']", "'right',1000,['UC-TQ-M3B','UC-TQ-M4B']")
s=s.replace("'right',1190,['UC-TQ-M3B','UC-TQ-M4A']", "'right',1250,['UC-TQ-M3B','UC-TQ-M4B']")
s=s.replace("'right',1450,['UC-TQ-M2A','UC-TQ-M2B','UC-TQ-M4A','UC-TQ-M4B']", "'right',1600,['UC-TQ-M2A','UC-TQ-M2B','UC-TQ-M4B','UC-TQ-M5A','UC-TQ-M5B']")
s=s.replace("35,1740,1530,70", "35,1980,1530,70")
s=s.replace("'business_modules':5", "'business_modules':6").replace("'modules':5", "'modules':6")
assert 'Quản lý quy trình mua sắm' not in s
assert s.count("('M5','Module 5") == 1
p.write_text(s,encoding='utf-8')
