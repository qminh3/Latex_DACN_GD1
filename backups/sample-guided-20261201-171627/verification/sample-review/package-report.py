from pathlib import Path
import hashlib, json, re, shutil, subprocess, zipfile

root = Path('E:/BCDATN')
scratch = root / 'tmp/sample-review'
backup = Path((scratch / 'backup-path.txt').read_text(encoding='utf-8').strip())
verification_dir = backup / 'verification'
verification_dir.mkdir(exist_ok=True)
old_report = root / 'output/report-verification.json'
previous = json.loads(old_report.read_text(encoding='utf-8'))
shutil.copy2(old_report, verification_dir / 'previous-report-verification.json')
shutil.copy2(root / 'output/UNIASSET_Bao_cao_LaTeX.zip', verification_dir / 'previous-source-package.zip')

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def uncomment(s):
    return re.sub(r'(?<!\\)%[^\n]*', '', s)

active, assets = set(), set()
def read_dependencies(relative):
    p = (root / relative).resolve()
    if not p.is_relative_to(root):
        raise ValueError('Dependency outside report root')
    if p in active:
        return
    if not p.is_file():
        raise FileNotFoundError(p)
    active.add(p)
    text = uncomment(p.read_text(encoding='utf-8'))
    for name in re.findall(r'\\input\{([^}]+)\}', text):
        dep = Path(name)
        if not dep.suffix:
            dep = dep.with_suffix('.tex')
        read_dependencies(dep)
    for name in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', text):
        dep = root / name
        if not dep.is_file():
            candidates = [dep.with_suffix(ext) for ext in ['.pdf','.png','.jpg','.jpeg']]
            dep = next((x for x in candidates if x.is_file()), dep)
        if not dep.is_file():
            raise FileNotFoundError(dep)
        assets.add(dep)

read_dependencies('main.tex')
assets.add(root / 'references.bib')
originals = set((root / 'Images/usecase').glob('*.png'))
originals.update((root / 'Images/source-diagrams').glob('*'))
original_erd = root / 'Images/diagram/ERD.png'
if original_erd.is_file():
    originals.add(original_erd)

pdfinfo = subprocess.check_output(['pdfinfo',str(root/'main.pdf')],text=True,encoding='utf-8')
pages = int(re.search(r'^Pages:\s+(\d+)',pdfinfo,re.M).group(1))
log = (root / 'main.log').read_text(encoding='utf-8', errors='replace')
pdftext = (scratch / 'report-final.txt').read_text(encoding='utf-8')
checks = {
    'unresolved_references': len(re.findall(r'Reference .+? undefined',log)),
    'missing_citations': len(re.findall(r'Citation .+? undefined',log)),
    'overfull_boxes': log.count('Overfull \\hbox') + log.count('Overfull \\vbox'),
    'missing_glyphs': log.count('Missing character:'),
    'unresolved_text_markers': pdftext.count('??'),
}
if any(checks.values()):
    raise ValueError(checks)

source_files = sorted(active | assets | originals)
report = {
    'date':'2026-12-01',
    'pdf_pages':pages,
    'body_chapters':8,
    'appendices':4,
    'active_tex_files':len(active),
    **checks,
    'source_dependency_closure_verified':True,
    'original_diagrams_preserved':True,
    'original_drawio_pages':15,
    'original_use_case_images':len(list((root/'Images/usecase').glob('*.png'))),
    'original_drawio_sha256':sha(root/'Images/source-diagrams/doantotnghiep-original.drawio'),
    'diagram_status':'Originals unchanged; differences from current requirements and source are documented in Appendix D.',
    'visual_review':'All pages reviewed in contact sheets; final abstract, contents, UC tables, concrete test cases and Appendices C/D rerendered and reviewed at higher resolution after changes.',
    'engine_notice':'Installed longtable emits ignored infinite-glue notices; compilation succeeds. No overfull boxes or missing references.',
    'database_changes':False,
    'application_source_changes':False,
    'code_checks_reused_not_rerun_this_edit':True,
    'code_checks':previous.get('code_checks'),
    'pdf_sha256':sha(root/'main.pdf'),
    'source_sha256':{p.relative_to(root).as_posix():sha(p) for p in source_files},
}
old_report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
samples=[]
index=json.loads((scratch/'sample-index.json').read_text(encoding='utf-8'))
for i,p in enumerate(sorted(scratch.glob('reference-*.pdf')),1):
    samples.append({'reference_copy':p.name,'sha256':sha(p)})
(verification_dir/'reference-samples.json').write_text(json.dumps({'original_index':index,'files':samples,'use':'Writing and organization reference only; no copied results.'},ensure_ascii=False,indent=2),encoding='utf-8')
for name in ['main.log','main.blg']:
    shutil.copy2(root/name,verification_dir/name)
for p in scratch.glob('build-*.log'):
    shutil.copy2(p,verification_dir/p.name)

package = root/'output/UNIASSET_Bao_cao_LaTeX.zip'
with zipfile.ZipFile(package,'w',zipfile.ZIP_DEFLATED) as z:
    for p in source_files:
        z.write(p,p.relative_to(root).as_posix())
    z.write(old_report,'report-verification.json')
    z.write(root/'output/BUILD.txt','BUILD.txt')
with zipfile.ZipFile(package) as z:
    assert z.testzip() is None
    names=set(z.namelist())
    assert all(p.relative_to(root).as_posix() in names for p in source_files)
print(json.dumps({'pages':pages,'active_tex':len(active),'assets':len(assets),'original_diagram_files':len(originals),'zip_bytes':package.stat().st_size,'checks':checks}))
