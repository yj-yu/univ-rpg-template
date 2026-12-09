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
