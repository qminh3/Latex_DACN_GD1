const fs=require('node:fs');
const path=require('node:path');
const assert=require('node:assert/strict');
const {chromium}=require('playwright');
(async()=>{
  const base=__dirname,xml=fs.readFileSync(path.join(base,'UNIASSET_UseCases_UML.drawio'),'utf8');
  const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
  const tab=await browser.newPage();
  await tab.setContent('<html><body><div id="graph" style="position:relative;width:1200px;height:1800px"></div></body></html>');
  await tab.addScriptTag({content:'window.urlParams={};window.mxLoadResources=false;window.mxLoadStylesheets=false;'});
  await tab.addScriptTag({path:'E:/BCDATN/backups/sample-guided-20261201-171627/verification/sample-review/viewer-static.min.js'});
  const report=await tab.evaluate(xml=>{
    const doc=mxUtils.parseXml(xml);
    if(doc.getElementsByTagName('parsererror').length)throw Error('Invalid XML');
    const pages=[...doc.documentElement.children];
    return pages.map(d=>{
      const m=d.querySelector('mxGraphModel');if(!m)throw Error('Missing graph');
      const host=document.getElementById('graph');host.innerHTML='';
      const pageDoc=mxUtils.parseXml(mxUtils.getXml(m));
      const graph=new Graph(host);new mxCodec(pageDoc).decode(pageDoc.documentElement,graph.getModel());graph.view.validate();
      const cells=Object.values(graph.getModel().cells);
      const imported=cells.filter(c=>/^uc-/.test(c.id));
      const roundtrip=new mxCodec().encode(graph.getModel());
      const retained=[...roundtrip.getElementsByTagName('mxCell')].filter(c=>/^uc-/.test(c.getAttribute('id')));
      const referenceErrors=cells.filter(c=>c.edge&&(!c.source||!c.target)).map(c=>c.id);
      const overflow=[];
      for(const c of imported){
        const s=graph.view.getState(c),bb=s&&s.text&&s.text.boundingBox;
        if(bb&&(bb.x<s.x-2||bb.y<s.y-2||bb.x+bb.width>s.x+s.width+2||bb.y+bb.height>s.y+s.height+2))overflow.push(c.id);
      }
      const expected=[...m.getElementsByTagName('mxCell')].filter(c=>/^uc-/.test(c.getAttribute('id'))).length;
      return {name:d.getAttribute('name'),expectedUseCases:expected,useCases:imported.length,retainedUseCases:retained.length,referenceErrors,textOverflow:overflow};
    });
  },xml);
  await browser.close();
  assert.equal(report.length,8);
  for(const p of report){assert.ok(p.expectedUseCases>0);assert.equal(p.useCases,p.expectedUseCases);assert.equal(p.useCases,p.retainedUseCases);assert.deepEqual(p.referenceErrors,[]);assert.deepEqual(p.textOverflow,[]);}
  fs.writeFileSync(path.join(base,'import-validation.json'),JSON.stringify({passed:true,pages:report},null,2));
  console.log(JSON.stringify({pages:report.length,roundTripPassed:true,textOverflows:0,brokenEdges:0}));
})().catch(e=>{console.error(e);process.exit(1)});
