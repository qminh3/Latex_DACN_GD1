const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');

(async () => {
  const base=__dirname;
  const catalog=JSON.parse(fs.readFileSync(path.join(base,'usecase-index.json'),'utf8'));
  const viewer='E:/BCDATN/backups/sample-guided-20261201-171627/verification/sample-review/viewer-static.min.js';
  const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
  const tab=await browser.newPage({viewport:{width:1200,height:1400},deviceScaleFactor:1.5});
  const errors=[];
  tab.on('pageerror',err=>errors.push(String(err)));
  await tab.setContent('<!doctype html><html><head><meta charset="utf-8"></head><body style="margin:0;background:white"><div id="graph" style="position:relative;width:1200px;height:1600px"></div></body></html>');
  await tab.addScriptTag({content:'window.urlParams={};window.mxLoadResources=false;window.mxLoadStylesheets=false;'});
  await tab.addScriptTag({path:viewer});
  const renders=[];
  for(let i=0;i<catalog.pages.length;i++){
    const key=String(i).padStart(2,'0');
    const xml=fs.readFileSync(path.join(base,`page-${key}.xml`),'utf8');
    const result=await tab.evaluate(xml=>{
      const host=document.getElementById('graph');host.innerHTML='';
      const graph=new Graph(host);const doc=mxUtils.parseXml(xml);
      new mxCodec(doc).decode(doc.documentElement,graph.getModel());
      graph.view.validate();
      const b=graph.getGraphBounds();const svg=graph.getSvg('#ffffff',1,18);
      return {svg:mxUtils.getXml(svg),width:parseFloat(svg.getAttribute('width')),height:parseFloat(svg.getAttribute('height')),vertices:Object.values(graph.model.cells).filter(c=>c.vertex).length,bounds:{x:b.x,y:b.y,width:b.width,height:b.height}};
    },xml);
    fs.writeFileSync(path.join(base,`usecase-${key}.svg`),result.svg);
    await tab.setContent(`<html><head><meta charset="utf-8"><style>@page{margin:0}body{margin:0;background:white}svg{display:block}</style></head><body>${result.svg}</body></html>`);
    await tab.setViewportSize({width:Math.ceil(result.width),height:Math.ceil(result.height)});
    await tab.screenshot({path:path.join(base,`usecase-${key}.png`),fullPage:true});
    await tab.pdf({path:path.join(base,`usecase-${key}.pdf`),width:result.width+'px',height:result.height+'px',printBackground:true,margin:{top:0,bottom:0,left:0,right:0}});
    renders.push({page:i+1,name:catalog.pages[i].name,width:result.width,height:result.height,vertices:result.vertices});
    await tab.setContent('<html><body style="margin:0;background:white"><div id="graph" style="position:relative;width:1200px;height:1600px"></div></body></html>');
  }
  await browser.close();
  fs.writeFileSync(path.join(base,'render-checks.json'),JSON.stringify({errors,renders},null,2));
  if(errors.length)throw Error(errors.join('\n'));
  console.log(JSON.stringify({rendered:renders.length,errors:errors.length}));
})().catch(e=>{console.error(e);process.exit(1)});
