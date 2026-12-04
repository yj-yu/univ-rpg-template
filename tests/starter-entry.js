// Real input regression: keyboard E and mobile action button on the actual map.
const assert=require("node:assert/strict");
module.exports=async({browser,base,out})=>{
 for(const mobile of [false,true]){
  const page=await browser.newPage(mobile?{viewport:{width:390,height:844},hasTouch:true,isMobile:true}:{viewport:{width:1100,height:720}});
  const errors=[];page.on("pageerror",e=>errors.push(e.message));
  try{
   await page.goto(base+"index.html?gfx=low&server=off&weather=off");
   await page.waitForFunction(()=>window.__g?.vehicles?.starter&&window.__g?.player,null,{timeout:120000});
   await page.waitForTimeout(850); // let first-visit help open before dismissing it
   const info=await page.evaluate(()=>{
    const K=window.__g,V=K.vehicles,P=K.player,v=V.starter,st=window.SCHOOL.start;
    K.closeCard?.();for(const d of document.querySelectorAll("dialog[open]"))d.close();document.activeElement?.blur();
    window.starterActs=0;K.on("act",()=>window.starterActs++);
    const hooks=K.frameHooks.splice(0);let now=performance.now();
    window.stepStarter=n=>{for(let i=0;i<n;i++){now+=1000/30;for(const h of hooks)h(1/30,now,1/30);}K.renderer.render(K.scene,K.camera);};
    const side=v.mesh.userData.doorSide,along=v.mesh.userData.handleZ-.12,off=side*(v.spec.width/2+.72);
    const x=v.x+Math.cos(v.yaw)*off+Math.sin(v.yaw)*along,z=v.z-Math.sin(v.yaw)*off+Math.cos(v.yaw)*along;
    P.pos.set(x,K.walkHeightAt(x,z),z);
    return {starter:v.starter===true,empty:!v.driver,parked:v.mode==="parked",distance:Math.hypot(v.x-st[0],v.z-st[1]),blocked:P.blocked(x,z),prompt:V.prompt()};
   });
   console.log("starter",mobile?"mobile":"desktop",JSON.stringify(info));
   assert(info.starter&&info.empty&&info.parked&&!info.blocked&&info.distance<=150,JSON.stringify(info));
   assert(info.prompt,"Starter door is not interactable");
   if(mobile)await page.locator("#b-act").tap();else await page.keyboard.press("e");
   const input=await page.evaluate(()=>{const K=window.__g;return{acts:window.starterActs,phase:K.vehicles.transition?.phase,starterNear:K.vehicles.starterNearby(),shuttlePrompt:K.shuttleJob.prompt(),card:document.getElementById("card").hidden,dialogs:[...document.querySelectorAll("dialog[open]")].map(d=>d.id),hint:document.getElementById("hint")?.textContent,toast:document.getElementById("toast")?.textContent};});
   console.log("starter input",JSON.stringify(input));
   await page.evaluate(()=>stepStarter(180));
   const entered=await page.evaluate(()=>{const V=window.__g.vehicles;return {active:V.active===V.starter,phase:V.transition?.phase,prompt:V.prompt()};});
   assert(entered.active,"E/action did not enter starter: "+JSON.stringify({input,entered,errors}));
   await page.evaluate(()=>{window.__g.vehicles.active.speed=0;});
   if(mobile)await page.locator("#b-act").tap();else await page.keyboard.press("e");
   await page.evaluate(()=>stepStarter(100));
   assert(await page.evaluate(()=>!window.__g.vehicles.active&&!window.__g.vehicles.transition),"E/action did not exit starter");
   assert.deepEqual(errors,[]);
   await page.screenshot({path:out+"/starter-"+(mobile?"mobile":"desktop")+".png"});
  }catch(e){await page.screenshot({path:out+"/starter-failure-"+(mobile?"mobile":"desktop")+".png"}).catch(()=>{});throw e;}finally{await page.close();}
 }
};
