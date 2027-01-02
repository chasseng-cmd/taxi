/* سيرفر الرصيد على Cloudflare. المفتاح سر باسم GSA. بدونه السيرفر مطفي، والتطبيق يمشي على طريقته القديمة */
import{Store}from'../../srv/fs.js';import{run}from'../../srv/ops.js';import{userOf,appOk,srvTok}from'../../srv/jwt.js';
const PRJ='taxi-banat-najaf',R=(o,s=200)=>new Response(JSON.stringify(o),{status:s,headers:{'content-type':'application/json','cache-control':'no-store'}});
let CF=null;
export async function onRequest({request:q,env}){const emu=env.FS_EMU||'',on=!!(emu||env.GSA);if(q.method==='GET')return R({on:on?1:0});if(q.method!=='POST'||!on)return R({e:'off'},404);
 const o=q.headers.get('origin');if(o&&o!==new URL(q.url).origin)return R({e:'bad'},403);
 try{const t=await q.text();if(t.length>12000)return R({e:'bad'},413);let b;try{b=JSON.parse(t)}catch(e){return R({e:'bad'},400)}
  const c=await userOf((q.headers.get('authorization')||'').replace(/^Bearer /,''),PRJ,emu);if(env.AC_ON==='1')await appOk(q.headers.get('x-firebase-appcheck'),env.AC_NUM,env.AC_APP).catch(()=>{throw Object.assign(Error(),{code:'app'})});
  const s=new Store({base:emu?emu+'/v1':'https://firestore.googleapis.com/v1',root:`projects/${env.FS_PRJ||PRJ}/databases/(default)/documents`,token:()=>emu?'owner':srvTok(env.GSA)});
  if(!CF||Date.now()-CF.t>(emu?0:2e4))CF={t:Date.now(),v:await s.get('config/main')||{}};
  return R({ok:1,...await run(s,String(b.op||''),b.a,{...c,now:Date.now(),cfg:{...CF.v,rate:CF.v.rate||{}}})})}
 catch(e){const k=e.code||'srv';if(['srv','key'].includes(k)||!e.code)console.error('bal',k,e.s||'',e.w||'',e.code?'':e.message);return R({e:k,...(e.left!==undefined?{left:e.left}:{})},k==='auth'||k==='app'?401:k==='srv'||k==='key'||k==='net'?503:409)}}
