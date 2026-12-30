import{parse,check,TS}from'./rules.mjs';import fs from'fs';
// EMU=127.0.0.1:8085 يخلي نفس الفحوصات تمشي على محاكي Firestore الرسمي
const E=process.env.EMU?await import('./emu.mjs'):null;
export const T0=1.8e12,at=new TS(T0),ts=m=>new TS(m);export const load=f=>parse(fs.readFileSync(f,'utf8'));
const M=p=>p+'@phone.banat-taxi.app';export const mail=M;
export const base=()=>({'config/main':{rate:{near:3000,com:15,crG:5000},verOn:true},'admins/A':{},
 'users/C':{name:'c',phone:'07700000001',role:'c',g:'m',ver:'07700000001',bal:1000,cb:10000,cd:0},'users/X':{name:'x',phone:'07700000002',role:'c',g:'m',ver:'07700000002',bal:0},
 'users/F':{name:'f',phone:'07700000005',role:'c',g:'f',ver:'07700000005',bal:0},
 'users/D':{name:'d',phone:'07700000003',role:'d',g:'m',bal:0},'drivers/D':{name:'d',phone:'07700000003',car:'k',plate:'1',fem:false,ok:1,sub:ts(0),claim:false,payTo:'',photo:'',cr:8000},
 'users/E':{name:'e',phone:'07700000004',role:'d',g:'m',bal:0},'drivers/E':{name:'e',phone:'07700000004',car:'k',plate:'2',fem:false,ok:1,sub:ts(0),claim:false,payTo:'',photo:'',cr:5000},
 'users/H':{name:'h',phone:'07700000006',role:'c',g:'f'},'helpers/H':{name:'h',p:{sup:true,ver:true,drv:true,car:true}}});
const PH={C:'07700000001',X:'07700000002',D:'07700000003',E:'07700000004',F:'07700000005',H:'07700000006',A:'07700000000'};
/* w: [path, 'set'|'up'|'del', data] */
export function batch(R,db,uid,w,auth=0){const after=structuredClone0(db);const ops=[];for(const[p,k,d]of w){if(k==='del'){delete after[p];ops.push([p,'delete'])}else if(k==='set'){ops.push([p,db[p]===undefined?'create':'update']);after[p]=d}else{if(after[p]===undefined)return{ok:false,why:'missing '+p};ops.push([p,'update']);after[p]={...after[p],...d}}}
 if(E){const r=E.commit(db,after,uid,M(PH[uid]||uid),w,auth);return r.ok?{ok:true,db:after}:{ok:false,why:r.why}}
 for(const[p,op]of ops){const r=check(R,{path:p,op,uid,email:M(PH[uid]||uid),before:db,after,now:T0,auth});if(!r.ok)return{ok:false,why:p+' '+r.why}}return{ok:true,db:after}}
const structuredClone0=d=>Object.fromEntries(Object.entries(d));
export const trip=(o={})=>({cust:'C',custName:'c',custPhone:'07700000001',custG:'m',from:{n:'a',at:[32,44]},to:{n:'b',at:[32,44]},note:'',fare:4000,label:'',pay:'c',paid:'cash',want:'',kind:'s',status:'search',offer:'D',tried:[],code:'1234',msgs:[],drv:null,dloc:null,rate:0,created:at,com:15,comp:false,...o});
