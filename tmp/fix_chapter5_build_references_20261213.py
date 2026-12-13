from pathlib import Path
import json,shutil,hashlib,difflib
R=Path('E:/BCDATN');O=R/'output/chapter5-be-fe-20261213'
state=json.loads((O/'state.json').read_text(encoding='utf-8'));B=Path(state['backup']);build=Path(state['build'])
changes={}
name='Components/main/chuong_5.tex'
p=R/name;s=p.read_text(encoding='utf-8')
a='API được khai báo thông qua các phương thức như '+r'\texttt{app.get}, \texttt{app.post}, \texttt{app.put} hoặc hàm hỗ trợ \texttt{app.api}.'
b=r'Các phương thức \texttt{app.get}, \texttt{app.post} và \texttt{app.put} được dùng để đăng ký API. Ứng dụng còn cung cấp hàm hỗ trợ \texttt{app.api}.'
assert s.count(a)==1;s=s.replace(a,b,1)
changes[name]=s
name='Components/main/chuong_4.tex';p=R/name;s=p.read_text(encoding='utf-8')
a=r'Hình~\ref{fig:ch4-contract-screen} minh họa cách bố trí thông tin trên trang hợp đồng ở mức thiết kế giao diện.'
assert s.count(a)==1 and r'%    \label{fig:ch4-contract-screen}' in s
s=s.replace(a,'% '+a,1);changes[name]=s
name='Components/main/chuong_4_database_design.tex';p=R/name;s=p.read_text(encoding='utf-8')
assert s.count(r'\label{tab:ch4-module-database}')==2
s=s.replace(r'\ref{tab:ch4-module-database}',r'\ref{tab:ch4-module-database-initial}',1)
s=s.replace(r'\label{tab:ch4-module-database}',r'\label{tab:ch4-module-database-initial}',1)
changes[name]=s
for name,s in changes.items():
    p=R/name
    if not (B/name).exists():
        (B/name).parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,B/name)
    p.write_text(s,encoding='utf-8');(build/name).write_text(s,encoding='utf-8')
    old=(B/name).read_text(encoding='utf-8-sig')
    (O/(Path(name).name+'.diff')).write_text(''.join(difflib.unified_diff(old.splitlines(True),s.splitlines(True),fromfile='before',tofile='after')),encoding='utf-8')
prefix=changes['Components/main/chuong_5.tex'].split(state['business_tail_marker'],1)[0]
(O/'be-fe-content.tex').write_text(prefix,encoding='utf-8')
manifest=json.loads((build/'source-hashes.json').read_text(encoding='utf-8'))
for name in changes:
    manifest[str(Path(name))]=hashlib.sha256((R/name).read_bytes()).hexdigest()
(build/'source-hashes.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
state['reference_repairs']=['Components/main/chuong_4.tex','Components/main/chuong_4_database_design.tex']
state['reference_repair_detail']={'chapter4':'Commented only the sentence pointing to the already commented-out figure.','database':'Renamed the first duplicated table label and its local reference; both existing tables remain.'}
(O/'state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding='utf-8')
print('Adjusted one paragraph width and repaired two pre-existing LaTeX reference issues.')

