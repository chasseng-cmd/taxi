from h import *
import h as HH
# الدفعة ٥: فشل تفعيل الإشعارات يگول السبب وشلون يتصلح. والاسم الطويل بالشجرة، ورمز العملية برسالة الدعم
S='/tmp/p222_';I=lambda k:'u'+ph[k];LOG=[]
M={'save':''}
def api(q):
    if q.method=='GET':return {'on':1,'k':'BPcMbnWQL5GOYX_5LKZXT6sLmHiMsJSiEvIFvfcDvX7IZ9qqtq68onpTPEYmyxSQNiH7UD_98AUcQ12kBoxz_0s'}
    b=json.loads(q.post_data);LOG.append(b['a'])
    if b['a']=='tree':return {'l':TREE}
    return {'ok':1,'l':[]}
HH.PUSH=api;TREE=[]
JS="""(()=>{window.B='';let s=null,n=0;window.N=()=>n;const E=(a,m)=>Object.assign(new Error(m||a),{name:a});const mk=()=>({endpoint:'https://fcm.googleapis.com/fcm/send/x',options:{},getKey:k=>new Uint8Array(k==='auth'?16:65).buffer,unsubscribe:async()=>{s=null;return true}});const reg={pushManager:{getSubscription:async()=>s,subscribe:async()=>{n++;if(B==='svc'||B==='once'&&n===1)throw E('AbortError','Registration failed - push service error');if(B==='nallow')throw E('NotAllowedError');return s=mk()}}};
const f0=window.fetch;window.fetch=(u,o)=>{if(String(u).includes('api/push')&&o?.method==='POST'&&/"a":"sub"/.test(o.body)){if(B==='srv')return Promise.resolve(new Response('',{status:500}));if(B==='net')return Promise.reject(new TypeError('Failed to fetch'))}return f0(u,o)};
Object.defineProperty(navigator,'serviceWorker',{value:{register:async()=>{if(B==='reg')throw E('SecurityError','not allowed');return reg},ready:Promise.resolve(reg),addEventListener(){}} });window.PushManager=window.PushManager||function(){};window.Notification=function(){};Notification.permission='default';Notification.requestPermission=async()=>{if(B==='dis')return 'default';if(B==='den')return Notification.permission='denied';return Notification.permission='granted'}})()"""
with P() as p:
    db=seed(plan=85,crOn=True);db['rv/85']={};db['config/main']['net']={'on':True,'p':[5,4,3]}
    db['support/'+I('c')]={'name':'نور حسين','phone':ph['c'],'role':'c','open':True,'seen':True,'at':TS(now()),'msgs':[{'w':'u','t':'🧾 مشكلة بعملية: شحن، المبلغ 5000، 2027-01-01 12:30، رقمها aB3dE9xK2mQ7rT5v وموبايلي 07701234567','k':now()}]}
    h=H(p,db);h.x.add_init_script(JS);c=h.page('c');c.wait_for_timeout(700);c.click('[data-nav=acc]');c.click('[data-pg=notif]');c.wait_for_timeout(300);c.evaluate("document.querySelector('[data-pg=ntf]')?.click()");c.wait_for_timeout(300)
    for b,w,x in(('dis','سماح','اضغط «سماح»'),('svc','خدمة إشعارات الموبايل','VPN'),('nallow','هذا المتصفح','كروم'),('srv','خدمتنا ما حفظته','للدعم'),('net','النت انقطع','تأكد من النت')):
        c.evaluate("b=>{B=b;Notification.permission='default'}",b);c.locator('[data-pu=on]').last.click();c.wait_for_timeout(3600 if b in('svc','srv','net') else 900);t=c.inner_text('#pue') if c.locator('#pue').count() else '';ck(b+': السبب والحل',w in t and x in t,(t,toast(c)));c.screenshot(path=S+b+'.png')
    c.evaluate("B='once';Notification.permission='default'");n=c.evaluate('N()');c.evaluate("0");c.locator('[data-pu=on]').last.click();c.wait_for_timeout(800);ck('بعد كل الأخطاء تتفعل','شغالة بهذا الموبايل' in c.inner_text('#v') and c.locator('#pue').count()==0,c.inner_text('#v')[:200]);ck('عرض',wide(c)<=390)
    c.evaluate("window.confirm=()=>true");c.locator('[data-pu=off]').click();c.wait_for_timeout(600);c.evaluate("B='den';Notification.permission='default'");c.locator('[data-pu=on]').last.click();c.wait_for_timeout(600);ck('ممنوعة: طريقها',"الإشعارات ممنوعة" in c.inner_text('#v'),c.inner_text('#v')[:300])
    # رمز العملية
    a=h.page('a');a.wait_for_timeout(700);a.evaluate("i=>{const b=document.createElement('button');b.dataset.sup=i;document.querySelector('#v').append(b);b.click()}",I('c'));a.wait_for_timeout(600);z=a.locator('.msg bdi.lt');ck('رمز العملية إنگليزي والباقي عربي',z.count()==1 and z.inner_text()=='aB3dE9xK2mQ7rT5v',a.inner_text('#v')[:300]);a.screenshot(path=S+'op.png');h.b.close()
    # الشجرة
    db=seed(plan=85,crOn=True);db['config/main']['net']={'on':True,'p':[5,4,3]}
    for i,n in enumerate(('عبدالرسول حسن','نور','عبدالحسين عبدالأمير','محمد علي','مرتضى')):db['users/t%d'%i]={'name':n,'phone':'0770000000%d'%i,'role':'c','g':'m','ref':I('c'),'refS':'ok','bal':0}
    h=H(p,db);a=h.page('a');a.wait_for_timeout(700);a.evaluate("()=>{const b=document.createElement('button');b.dataset.sec='tree';document.querySelector('#v').append(b);b.click()}");a.wait_for_timeout(900);a.click('[data-tk=c]');a.wait_for_timeout(500);a.locator('.sqt',has_text='نور حسين').first.click();a.wait_for_timeout(700)
    r=a.evaluate("[...document.querySelectorAll('.sqn b')].map(b=>{const g=document.createRange();g.selectNodeContents(b);const w=b.textContent.trim().split(/\\s+/).length;return[b.textContent,new Set([...g.getClientRects()].map(x=>Math.round(x.top))).size,w,b.scrollWidth<=b.clientWidth+1]})");ck('الاسم ما ينگطع',len(r)>=5 and all(l<=w and f for _,l,w,f in r),r);a.screenshot(path=S+'tree.png');h.b.close()
    end()
