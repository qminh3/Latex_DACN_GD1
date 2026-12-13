from pathlib import Path
import hashlib,json,shutil,datetime
R=Path('E:/BCDATN');O=R/'output/chapter5-be-fe-20261213'
state=json.loads((O/'state.json').read_text(encoding='utf-8'));build=Path(state['build'])
report=json.loads((O/'verification-final.json').read_text(encoding='utf-8'))
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=json.loads((build/'source-hashes.json').read_text(encoding='utf-8'))
assert all(h(R/k)==v and h(build/k)==v for k,v in manifest.items())
assert not report['warnings'] and not report['missing_labels'] and not report['duplicate_labels']
generated=O/('generated-before-publish-'+datetime.datetime.now().strftime('%H%M%S'));generated.mkdir()
for name in ['main.pdf','main.aux','main.bbl','main.bcf','main.run.xml','main.toc','main.out','main.log','main.lof','main.lot']:
    if (build/name).exists():
        if (R/name).exists():shutil.copy2(R/name,generated/name)
        shutil.copy2(build/name,R/name)
assert h(R/'main.pdf')==h(build/'main.pdf')
report.update({'published_pdf':str(R/'main.pdf'),'published_pdf_sha256':h(R/'main.pdf'),'source':str(R/state['modified_source']),'reference_repairs':state.get('reference_repair_detail',{})})
(O/'verification-final.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'pdf':report['published_pdf'],'pages':report['pages'],'source':report['source'],'new_section_pages':report['new_content_pdf_pages'],'code_snippets':3},ensure_ascii=False))

