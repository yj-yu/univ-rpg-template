const assert=require('node:assert/strict');
const fs=require('node:fs');
const source=fs.readFileSync(process.argv[2]||require('node:path').join(__dirname,'../campus-avatar.js'),'utf8');
const root=source.match(/^ const (?:SCRIPT_URL=.*?, )?ROOT=.*;$/m);
const version=source.match(/^ const ASSET_VERSION=.*;$/m);
const start=source.indexOf(' const url=f=>');
const end=source.indexOf('\n function register(',start);
assert(root&&start>=0&&end>start,'asset URL resolver not found');
const resolver=new Function('document',root[0]+'\n'+(version?.[0]||'')+'\n'+source.slice(start,end)+'\nreturn url;');
let checks=0;
for(const base of ['https://yj-yu.github.io/mmu-rpg/','https://yj-yu.github.io/kaist-rpg/','https://example.test/world/nested/','http://127.0.0.1:8000/']){
 for(const stamp of ['','?v=abc123&other=ignored','?v=next456']){
  const make=resolver({currentScript:{src:base+'campus-avatar.js'+stamp}});
  const v=new URL(base+'campus-avatar.js'+stamp).searchParams.get('v');
  for(const [path,bundled] of [['manifest.json',true],['m/anims.glb',true],['./parts/head.glb?quality=low#part',true],[base+'avatar-assets/parts/top.glb',true],['parts/top.glb?v=pinned',true],['../outside.glb',false],['../avatar-assets-other/a.glb',false],['https://cdn.example.test/part.glb?x=1',false],['https://cdn.example.test/avatar-assets/part.glb',false],['data:application/octet-stream;base64,AA==',false]]){
   const expected=new URL(path,base+'avatar-assets/');
   if(v&&bundled&&!expected.searchParams.has('v'))expected.searchParams.set('v',v);
   assert.equal(make(path),expected.href,base+stamp+' '+path);checks++;
  }
 }
 const old=resolver({currentScript:{src:base+'campus-avatar.js?v=old'}}),fresh=resolver({currentScript:{src:base+'campus-avatar.js?v=new'}});
 assert.notEqual(old('manifest.json'),fresh('manifest.json'));checks++;
 assert.notEqual(old('m/anims.glb'),fresh('m/anims.glb'));checks++;
}
console.log('Avatar asset cache URL checks:',checks);

// Exercise the actual initial-load and manual wardrobe gate with controlled HTTP/GLB failures.
async function checkInitialRecovery(source){
 const take=(a,b)=>{const i=source.indexOf(a),j=source.indexOf(b,i);assert(i>=0&&j>i,a);return source.slice(i,j);};
 const init=take("  let initialProfile=null,initialModelRetry=false;","  loadInitialAvatar();\n });");
 const wear=take("  let loads=0;","  function apply(raw)");
 const fixture=new Function("assert",`return (async()=>{
  let profile=null,status="loading",error="",pending=null,player=null,playerHost=null;
  const parts=new Map(),bodies=new Map(),presets=new Map(),SWATCH={},BLACK_HAIR="#111111",KEY="profile";
  let clipNames={},everyday=null,unlocks={},fetches=0,makes=0,toasts=0,failManifest=true,failModel=false;
  const saved={head:"saved",colors:{hair:"#123456"}},window={SCHOOL:{}};
  const localStorage={getItem:k=>JSON.stringify(saved),setItem(){throw Error("must not persist during recovery");}};
  const console={warn(){}},L=(ko,en)=>en,K={toast(){toasts++;}};
  const url=x=>x,fetch=async()=>{fetches++;return {ok:!failManifest,status:503,json:async()=>({})};};
  const register=()=>{parts.set("head",{});bodies.set("m",{});};
  const normalize=p=>JSON.parse(JSON.stringify(p)),sameParts=()=>false,make=async()=>{makes++;if(failModel)throw Error("GLB unavailable");return {mixer:{update(){}}};};
  const paint=()=>{},play=()=>{},attachPlayer=()=>{},release=()=>{},sendLook=()=>{};
  `+wear+init+`
  const first=loadInitialAvatar();assert.equal(status,"loading");assert.equal(initialWardrobeReady(false),false);
  assert.equal(fetches,1);assert.equal(await first,false);assert.equal(status,"failed");assert.equal(player,null);
  assert.equal(initialWardrobeReady(true),false);assert.equal(fetches,1,"automatic prompt must not retry");
  failManifest=false;failModel=true;assert.equal(initialWardrobeReady(false),false);
  const second=pending;assert.equal(status,"loading");assert.equal(initialWardrobeReady(false),false);
  assert.equal(pending,second);assert.equal(fetches,2);assert.equal(await second,false);
  assert.equal(status,"failed");assert.equal(makes,1);assert.equal(parts.size,1);assert.equal(player,null);
  failModel=false;assert.equal(initialWardrobeReady(false),false);const third=pending;
  assert.equal(initialWardrobeReady(false),false);assert.equal(pending,third);
  assert.equal(await third,true);assert.equal(status,"ready");assert.equal(error,"");
  assert.equal(fetches,3);assert.equal(makes,2);assert.deepEqual(profile,saved);assert(player);
  assert.equal(initialWardrobeReady(false),true);assert.equal(initialWardrobeReady(true),true);assert.equal(fetches,3);
  assert.equal(toasts,5);
  // A permanently missing saved model may be worked around with another outfit after one retry.
  player=null;profile=null;initialProfile=null;initialModelRetry=false;failModel=true;
  assert.equal(await loadInitialAvatar(),false);assert.equal(initialWardrobeReady(false),false);
  assert.equal(await pending,false);assert.equal(status,"failed");
  const count=fetches;assert.equal(initialWardrobeReady(true),false);
  assert.equal(initialWardrobeReady(false),true);assert.equal(fetches,count);
  assert.deepEqual(initialProfile,saved);
  failModel=false;assert.equal(await wear({...saved,head:"alternate"}),true);
  assert.equal(profile.head,"alternate");
 })();`);
 await fixture(assert);
}
checkInitialRecovery(source).then(()=>console.log("Avatar initial manifest/GLB recovery checks passed")).catch(e=>{console.error(e);process.exitCode=1;});
