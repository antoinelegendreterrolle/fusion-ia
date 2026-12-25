const {chromium}=require('playwright');const fs=require('fs');const S=process.argv[2];
(async()=>{
 const br=await chromium.launch();
 for(const vp of [{name:'bureau',width:1366,height:900},{name:'telephone',width:390,height:844,isMobile:true,hasTouch:true}]){
 const ctx=await br.newContext({viewport:{width:vp.width,height:vp.height},isMobile:!!vp.isMobile,hasTouch:!!vp.hasTouch});
 const p=await ctx.newPage();const errs=[];p.on('requestfailed',r=>errs.push('requete refusee (hors ligne volontaire) : '+r.url().slice(0,60)));p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route(/^https?:/,r=>r.abort());
 await p.route(/three\.min\.js/,r=>r.fulfill({path:S+'/three/package/build/three.min.js',contentType:'application/javascript'}));
 await p.route(/OrbitControls\.js/,r=>r.fulfill({path:S+'/three/package/examples/js/controls/OrbitControls.js',contentType:'application/javascript'}));
 
 await p.goto('file://'+S+'/site/tokamak.html');await p.waitForTimeout(2500);
 const cv=await p.$('canvas');if(cv){await cv.scrollIntoViewIfNeeded();await p.waitForTimeout(300);}const box=cv?await cv.boundingBox():null;
 console.log(vp.name,'canvas',!!cv,box&&[Math.round(box.width),Math.round(box.height)]);
 // stop rotation for deterministic picking
 // clic sur canvas : balayage jusqu'à ouvrir une fiche
 const found={};
 for(let y=0.15;y<0.9;y+=0.07)for(let x=0.1;x<0.9;x+=0.07){
   const X=box.x+box.width*x,Y=box.y+box.height*y;
   await p.mouse.move(X,Y);await p.mouse.down();await p.mouse.up();
   const h=await p.evaluate(()=>location.hash+'|'+(document.querySelector('#panel h2,#panel h3')||{}).textContent);
   const id=h.split('|')[0];if(id&&!found[id])found[id]=[Math.round(x*100),Math.round(y*100),h.split('|')[1]];
 }
 console.log(vp.name,'composants ouverts par clic sur la maquette :',JSON.stringify(found));
 const chips=await p.$$('#chips button');console.log(vp.name,'puces',chips.length);
 if(chips.length){await chips[1].click();console.log(vp.name,'puce 2 ->',await p.evaluate(()=>location.hash));}
 const cards=await p.$$('#cards .card');console.log(vp.name,'fiches',cards.length);
 await p.screenshot({path:S+'/test/s02_'+vp.name+'.png'});
 console.log(vp.name,'erreurs',JSON.stringify(errs));await ctx.close();}
 await br.close();})();
