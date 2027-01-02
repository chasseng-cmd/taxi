from h import *
import h as HH
# الرئيسية بدون كارت «فعّل الإشعارات» وبدون دعوة. الموبايل يسأل وحده من «ابدأ» ومن أول طلب
I=lambda k:'u'+ph[k];LOG=[];tx=lambda g:g.inner_text('#v')
def api(q):
    if q.method=='GET':return {'on':1,'k':'BPcMbnWQL5GOYX_5LKZXT6sLmHiMsJSiEvIFvfcDvX7IZ9qqtq68onpTPEYmyxSQNiH7UD_98AUcQ12kBoxz_0s'}
    b=json.loads(q.post_data);LOG.append((b['a'],q.headers['authorization'][7:]));return {'ok':1,'l':[]}
HH.PUSH=api
JS="""(()=>{window.B='';let s=null,n=0;window.N=()=>n;const E=(a,m)=>Object.assign(new Error(m||a),{name:a});const mk=()=>({endpoint:'https://fcm.googleapis.com/fcm/send/x',options:{},getKey:k=>new Uint8Array(k==='auth'?16:65).buffer,unsubscribe:async()=>{s=null;return true}});const reg={pushManager:{getSubscription:async()=>s,subscribe:async()=>{n++;if(B==='svc'||B==='once'&&n===1)throw E('AbortError','Registration failed - push service error');if(B==='nallow')throw E('NotAllowedError');return s=mk()}}};
const f0=window.fetch;window.fetch=(u,o)=>{if(String(u).includes('api/push')&&o?.method==='POST'&&/"a":"sub"/.test(o.body)){if(B==='srv')return Promise.resolve(new Response('',{status:500}));if(B==='net')return Promise.reject(new TypeError('Failed to fetch'))}return f0(u,o)};
Object.defineProperty(navigator,'serviceWorker',{value:{register:async()=>{if(B==='reg')throw E('SecurityError','not allowed');return reg},ready:Promise.resolve(reg),addEventListener(){}} });window.PushManager=window.PushManager||function(){};window.Notification=function(){};Notification.permission='default';window.Q=0;Notification.requestPermission=async()=>{window.Q++;if(B==='dis')return 'default';if(B==='den')return Notification.permission='denied';return Notification.permission='granted'}})()"""
CLEAN=lambda g:'لا تفوتك' not in tx(g) and 'اعرف من يوصل' not in tx(g) and g.locator('#v [data-pu=on]').count()==0 and g.locator('#v .strp[data-a=ad]').count()==0 and g.locator('#v [data-pg=invite]').count()==0
with P() as p:
    db=seed(plan=85,crOn=True);db['config/main']['net']={'on':True,'p':[5,4,3]};h=H(p,db);h.x.add_init_script(JS)
    d=h.page('d');d.wait_for_timeout(1200);ck('السائق: الرئيسية نظيفة',CLEAN(d),tx(d)[:400]);ck('ما انسأل قبل «ابدأ»',d.evaluate('Q')==0);m=d.evaluate("document.querySelector('#map').getBoundingClientRect().height");ck('خارطة السائق أكبر',m>=.4*844,m)
    d.click('[data-a=on]');d.wait_for_timeout(1300);ck('«ابدأ»: الموبايل سأل مرة وتفعلت',d.evaluate('Q')==1 and ('sub',I('d')) in LOG,(d.evaluate('Q'),LOG));ck('بقى بالرئيسية ومتاح','متاح' in tx(d) and d.locator('.pul').count()==0,tx(d)[:300])
    d.click('[data-a=off]');d.wait_for_timeout(400);d.click('[data-a=on]');d.wait_for_timeout(600);ck('ما يسأل مرة ثانية',d.evaluate('Q')==1)
    c=h.page('c');c.wait_for_timeout(1000);ck('الزبون: الرئيسية نظيفة',CLEAN(c),tx(c)[:400]);m=c.evaluate("document.querySelector('#map').getBoundingClientRect().height");ck('خارطة الزبون أكبر',m>=.34*844,m);y=c.evaluate("(()=>{const r=document.querySelector('#v [data-qk=to]').getBoundingClientRect(),n=document.querySelector('#nav').getBoundingClientRect();return [r.bottom,n.top]})()");ck('البحث يبين بدون نزول',y[0]<y[1]-20,y)
    c.click('[data-nav=acc]');c.wait_for_timeout(300);ck('الدعوة باقية بحسابي','دعوة' in tx(c) or 'ادعي' in tx(c),tx(c)[:300]);c.click('[data-nav=home]');c.wait_for_timeout(300)
    c.evaluate("B='den'");c.select_option('[data-s=to]','حي السعد');c.wait_for_timeout(900);c.click('[data-a=order]');c.wait_for_timeout(1500);ck('أول طلب: سأل، والرفض ما وگف الطلب',c.evaluate('Q')==1 and any(t['status']=='search' for t in h.trips(c).values()),(c.evaluate('Q'),toast(c)));ck('ماكو كارت وقت البحث',CLEAN(c) and 'ندور' in tx(c),tx(c)[:300])
    d2=h.page('d2');d2.wait_for_timeout(1000);d2.evaluate("B='den'");d2.click('[data-a=on]');d2.wait_for_timeout(1000);ck('السائق إذا رفض: سطر صغير',d2.locator('.pul').count()==1 and CLEAN(d2) and d2.evaluate("document.querySelector('.pul').offsetHeight")<60,tx(d2)[:300]);d2.screenshot(path='/tmp/p242.png');d2.click('.pul');d2.wait_for_timeout(400);ck('يفتح الشرح','من إعدادات' in tx(d2) or 'إعدادات' in tx(d2),tx(d2)[:300])
    end()
