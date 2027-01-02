/*v167*//* فهرس أماكن النجف: ملف جاهز وية التطبيق، حتى يطلع المكان بنص الاسم وبسرعة. الأسماء من OpenStreetMap */
export const norm=s=>String(s||'').replace(/[\u064b-\u0652\u0640]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ة/g,'ه').replace(/[ىی]/g,'ي').replace(/ک|گ/g,'ك').replace(/چ/g,'ج').replace(/پ/g,'ب').replace(/ؤ/g,'و').replace(/ئ/g,'ي').replace(/[^\u0621-\u064aa-zA-Z0-9٠-٩ ]/g,' ').toLowerCase().replace(/\s+/g,' ').trim();
/* k فارغ للنجف، وغيره مفتاح المحافظة: geo/<k>.json، ينزل بس من تنختار */
const DB={},WT={};
export const ready=(k='')=>!!DB[k],/* g: t المدن والأقضية والنواحي، h الأحياء، v القرى */
list=(k,g)=>(DB[k]||[]).filter(d=>(d[3]==='حي'?'h':d[3]==='قرية'?'v':'t')===g),lab=d=>d[4]&&d[4]!==d[0]?d[3]+'، '+d[4]:d[3];
const RK={'حي':.9,'قرية':0};
export function build(k=''){return DB[k]?Promise.resolve(true):WT[k]||(WT[k]=(async()=>{const r=await fetch(new URL(k?`./geo/${k}.json?v=2`:'./places.json?v=1',import.meta.url));if(!r.ok)throw 0;const j=await r.json();if(!j.length)throw 0;DB[k]=j;return true})().catch(()=>{WT[k]=null;return false}))}
const near=(a,b)=>{if(Math.abs(a.length-b.length)>1)return false;let i=0,j=0,e=0;while(i<a.length&&j<b.length){if(a[i]===b[j]){i++;j++;continue}if(++e>1)return false;if(a.length>b.length)i++;else if(b.length>a.length)j++;else{i++;j++}}return e+(a.length-i)+(b.length-j)<=1};
const al=w=>w.replace(/^ال(?=..)/,'');
export function find(t,c,n=6,k=''){const D=DB[k];if(!D)return[];const q=norm(t).split(' ').filter(w=>w.length>1&&!/^(يم|قرب|مقابل|باب|في|من|الى)$/.test(w)).map(al);if(!q.length)return[];const R=[];
 for(const d of D){const ws=d.w||(d.w=norm(d[0]+(k&&d[5]?' '+d[5]:'')).split(' ').map(al)),nw=d.c||(d.c=norm(d[0]).split(' ').length);let s=0;for(const w of q){let h=0;for(const x of ws){if(x===w){h=3;break}if(x.startsWith(w))h=Math.max(h,2);else if(w.length>3&&(x.includes(w)))h=Math.max(h,1.2);else if(w.length>3&&near(x,w))h=Math.max(h,1)}if(!h){s=0;break}s+=h}if(!s)continue;const e=c?Math.hypot((d[1]-c[0])*111,(d[2]-c[1])*94):0;R.push([s/q.length*10-Math.abs(nw-q.length)*.4-Math.min(e,20)*.12+(k?RK[d[3]]??1.8:0),d])}
 return R.sort((a,b)=>b[0]-a[0]).slice(0,n).map(([,d])=>({n:d[0],a:k?lab(d):d[3],p:[d[1],d[2]]}))}
