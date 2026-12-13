from pathlib import Path
import re,json,hashlib,shutil,difflib,datetime
R=Path('E:/BCDATN');O=R/'output/chapter5-be-fe-20261213';O.mkdir(exist_ok=True,parents=True)
BE=Path('D:/DATN/qttb-be');FE=Path('D:/DATN/hcmussh-qttb-fe')
files={
'BE':['package.json','main.ts','config/app/application.ts','config/app/core.ts','config/lib/session.ts','config/lib/auth-refresh.ts','config/lib/errors.ts','config/lib/contract-execution.ts','config/lib/contract-execution-models.ts','config/lib/contract-execution-locks.ts','config/lib/contract-execution-stock-release.ts','scripts/regen.js','modules/_default/auth/controller/auth.ts','modules/md_contract/contract/controller/contract.ts','modules/md_contract/contract/controller/execution_stock_release.ts','modules/md_contract/contract/controller/execution_delivery.ts','modules/md_contract/contract/model/contracts.model.ts'],
'FE':['package.json','vite.config.ts','src/main.tsx','src/routes/__root.tsx','src/routes/user/route.tsx','src/routes/user/supplier-portal/contracts.tsx','src/integrations/tanstack-query/root-provider.tsx','src/context/auth.tsx','src/lib/axios-instance.tsx','src/helper/account-access.ts','src/modules/md-contract/hooks/use-contract.ts','src/modules/md-contract/execution/use-deliveries.ts','src/modules/md-contract/execution/use-stock-release.ts','src/modules/md-contract/execution/receiving-pipeline.tsx','src/modules/md-contract/execution/stock-release-panel.tsx','src/modules/md-contract/execution/operation-evidence.tsx','src/modules/supplier-portal/portal-client.ts','src/modules/supplier-portal/hooks/use-supplier-tenders.ts']}
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
source_hashes={portal:{name:h(root/name) for name in names} for portal,root,names in [(k,BE if k=='BE' else FE,v) for k,v in files.items()]}
source_texts={portal:{name:(root/name).read_text(encoding='utf-8-sig') for name in names} for portal,root,names in [(k,BE if k=='BE' else FE,v) for k,v in files.items()]}
p=R/'Components/main/chuong_5.tex';old=p.read_text(encoding='utf-8-sig')
marker=r'\section{Tài khoản, phiên và cổng doanh nghiệp}'
assert old.count(marker)==1
tail=old[old.index(marker):]
prefix=(R/'tmp/chapter5-be-fe-prefix-prepared-20261213.tex').read_text(encoding='utf-8')
new=prefix+tail
assert set(re.findall(r'\\label\{([^}]+)\}',old)).issubset(set(re.findall(r'\\label\{([^}]+)\}',new)))
snippets=re.findall(r'\\begin\{listing\}\[H\]\s*\\begin\{Verbatim\}\[[^\n]+\]\n(.*?)\\end\{Verbatim\}',prefix,re.S)
assert len(snippets)==3
norm=lambda s:re.sub(r'\s+','',s).rstrip(';')
# The route excerpt includes the suffix declaration; validate both portions.
api=source_texts['BE']['modules/md_contract/contract/controller/execution_stock_release.ts']
part=snippets[0]
decl,call=part.split('app.get',1)
assert norm(decl) in norm(api)
assert norm('app.get'+call) in norm(api)
assert norm(snippets[1]) in norm(source_texts['BE']['config/lib/contract-execution-locks.ts'])
assert norm(snippets[2]) in norm(source_texts['FE']['src/modules/md-contract/execution/use-stock-release.ts'])
assert 'internalList' in source_texts['BE']['modules/md_contract/contract/controller/contract.ts']
assert 'internalDetail' in source_texts['BE']['modules/md_contract/contract/controller/contract.ts']
assert 'internalPage' not in prefix
assert 'TanStack Router' in prefix and 'React Router' not in prefix
checks=[
('API registration','BE','config/app/application.ts',['serializerMiddleware','permissionMiddleware','handlerMiddleware']),
('API response','BE','config/app/core.ts',['status: 200','message:','data: body']),
('Application errors','BE','config/lib/errors.ts',['httpStatus = 200','ValidationError','ForbiddenError']),
('Stock transaction','BE','config/lib/contract-execution-stock-release.ts',['executionTransaction','requestHash','changed: false','contract_stock_release_assets']),
('Lock ordering','BE','config/lib/contract-execution-locks.ts',['READ_COMMITTED','40P01','40001','ORDER BY']),
('Route initialization','FE','src/main.tsx',['createRouter','RouterProvider','AuthProvider']),
('Query provider','FE','src/integrations/tanstack-query/root-provider.tsx',['401, 403','failureCount < 3']),
('Axios response','FE','src/lib/axios-instance.tsx',['body.status >= 400','return response.data','refreshPromise']),
('UI scope','FE','src/modules/md-contract/execution/use-stock-release.ts',['user?.companyId','invalidateQueries','enabled:']),
('Receiving stages','FE','src/modules/md-contract/execution/receiving-pipeline.tsx',['Tiếp nhận','Nghiệm thu','Nhập kho']),
('Evidence upload','FE','src/modules/md-contract/execution/operation-evidence.tsx',['FormData','files.length','10485760'])
]
for claim,portal,name,tokens in checks:
    assert all(t in source_texts[portal][name] for t in tokens),(claim,name)
stamp=datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
B=R/'backups'/('chapter5-be-fe-'+stamp);B.mkdir(parents=True)
target=B/'Components/main/chuong_5.tex';target.parent.mkdir(parents=True);shutil.copy2(p,target);shutil.copy2(R/'main.pdf',B/'main.pdf')
paths=[q for folder in ['Components','appendices','Images'] for q in (R/folder).rglob('*') if q.is_file()]
paths += [q for q in R.iterdir() if q.is_file() and q.suffix.lower() in ['.tex','.bib','.sty','.cls','.bst','.def']]
before={str(q.relative_to(R)):h(q) for q in paths}
(B/'hashes.json').write_text(json.dumps(before,ensure_ascii=False,indent=2),encoding='utf-8')
p.write_text(new,encoding='utf-8')
(O/'chuong_5.tex.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='before',tofile='after')),encoding='utf-8')
(O/'be-fe-content.tex').write_text(prefix,encoding='utf-8')
audit={'roots':{'BE':str(BE),'FE':str(FE)},'source_hashes':source_hashes,'claims':[{'claim':c,'repo':r,'file':f,'tokens':t} for c,r,f,t in checks],'snippets_verified':3,'reference_reports':{'EvoTicket':{'file':'E:/Báo cáo mẫu đồ án/HK252_391_DATN_Finish_2212561_2212571_2212629.pdf','pdf_pages':[111,112,113,118,125,126,127]},'BK Beauty':{'file':'E:/Báo cáo mẫu đồ án/HK252_TT.MDT_LVTN_DATN_Finish_2212564_2212741.pdf','pdf_pages':[97,98,99,104]}}}
(O/'code-source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
build=R/'tmp'/('chapter5-be-fe-build-'+stamp);build.mkdir()
for folder in ['Components','appendices','Images']:shutil.copytree(R/folder,build/folder)
for q in R.iterdir():
    if q.is_file() and q.suffix.lower() in ['.tex','.bib','.sty','.cls','.bst','.def']:shutil.copy2(q,build/q.name)
for name in ['main.aux','main.bbl','main.bcf','main.run.xml','main.toc','main.out','main.lof','main.lot']:
    if (R/name).exists():shutil.copy2(R/name,build/name)
snapshot={str(q.relative_to(R)):h(q) for q in paths}
(build/'source-hashes.json').write_text(json.dumps(snapshot,ensure_ascii=False,indent=2),encoding='utf-8')
state={'backup':str(B),'build':str(build),'modified_source':'Components/main/chuong_5.tex','business_tail_marker':marker,'source_files_reviewed':sum(len(v) for v in files.values()),'code_snippets':3}
(O/'state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(state,ensure_ascii=False))

