const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');
(async () => {
  const base = __dirname;
  const browser = await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe', headless:true});
  const page = await browser.newPage({viewport:{width:1600,height:1100}});
  await page.setContent('<!doctype html><html><head><meta charset="utf-8"></head><body style="margin:0;background:white"><div id="graph" style="position:relative;width:1600px;height:1100px"></div></body></html>');
  await page.addScriptTag({content:'window.urlParams={};window.mxLoadResources=false;window.mxLoadStylesheets=false;'});
  await page.addScriptTag({path:path.join(base,'viewer-static.min.js')});
  for (const n of [9,12]) {
    const xml=fs.readFileSync(path.join(base,`diagram-${n}.xml`),'utf8');
    const result=await page.evaluate(xml=>{
      const host=document.getElementById('graph');host.innerHTML='';
      const graph=new Graph(host);
      const doc=mxUtils.parseXml(xml);
      new mxCodec(doc).decode(doc.documentElement,graph.getModel());
      graph.view.validate();
      const svg=graph.getSvg('#ffffff',1,12);
      return {svg:mxUtils.getXml(svg),width:parseFloat(svg.getAttribute('width')),height:parseFloat(svg.getAttribute('height'))};
    },xml);
    fs.writeFileSync(path.join(base,`original-erd-${n}.svg`),result.svg);
    await page.setContent(`<html><head><meta charset="utf-8"><style>@page{margin:0}body{margin:0}svg{display:block}</style></head><body>${result.svg}</body></html>`);
    await page.pdf({path:path.join(base,`original-erd-${n}.pdf`),width:result.width+'px',height:result.height+'px',printBackground:true,margin:{top:0,bottom:0,left:0,right:0}});
    await page.setViewportSize({width:Math.ceil(result.width),height:Math.ceil(result.height)});
    await page.screenshot({path:path.join(base,`original-erd-${n}.png`),fullPage:true});
    console.log(JSON.stringify({page:n,width:result.width,height:result.height}));
    await page.setContent('<html><body style="margin:0"><div id="graph" style="position:relative;width:1600px;height:1100px"></div></body></html>');
  }
  await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});

