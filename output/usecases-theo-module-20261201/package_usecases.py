from pathlib import Path
import xml.etree.ElementTree as ET
import json,zipfile,hashlib
from pypdf import PdfReader,PdfWriter

r=Path(__file__).resolve().parent
root=ET.parse(r/'UNIASSET_UseCases_TheoModule.drawio').getroot()
single=r/'pages';single.mkdir(exist_ok=True)
for i,d in enumerate(root.findall('diagram')):
    out=ET.Element('mxfile',root.attrib)
    out.append(ET.fromstring(ET.tostring(d,encoding='utf-8')))
    ET.ElementTree(out).write(single/f'UNIASSET_UC_{i:02d}.drawio',encoding='utf-8',xml_declaration=True)
writer=PdfWriter()
for p in sorted(r.glob('usecase-*.pdf')):
    reader=PdfReader(p)
    assert len(reader.pages)==1,(p,len(reader.pages))
    writer.add_page(reader.pages[0])
writer.add_metadata({'/Title':'UNIASSET - Use case diagrams','/Author':'UNIASSET','/Subject':'Editable Draw.io diagrams - preview'})
dest=r/'UNIASSET_UseCases_TheoModule_Preview.pdf'
with dest.open('wb') as f:writer.write(f)
assert len(PdfReader(dest).pages)==6
validation=json.loads((r/'import-validation.json').read_text(encoding='utf-8'))
assert validation['passed']
archive=r/'UNIASSET_UseCases_TheoModule_Package.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for name in ['UNIASSET_UseCases_TheoModule.drawio','UNIASSET_UseCases_TheoModule_Preview.pdf','HUONG_DAN.txt','usecase-index.json','import-validation.json']:
        z.write(r/name,name)
    for p in sorted(single.glob('*.drawio')):z.write(p,'pages/'+p.name)
    for suffix in ['pdf','svg','png']:
        for p in sorted(r.glob(f'usecase-*.{suffix}')):z.write(p,'figures/'+p.name)
with zipfile.ZipFile(archive) as z:assert z.testzip() is None
print(json.dumps({'pages':6,'zipBytes':archive.stat().st_size,'drawioBytes':(r/'UNIASSET_UseCases_TheoModule.drawio').stat().st_size,'pdfBytes':dest.stat().st_size}))
