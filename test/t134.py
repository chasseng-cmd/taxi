from h import *
import h as Q
LOG=[];SUBS=set()
def api(q):
    if q.method=='GET':return {'on':1,'k':'BPcMbnWQL5GOYX_5LKZXT6sLmHiMsJSiEvIFvfcDvX7IZ9qqtq68onpTPEYmyxSQNiH7UD_98AUcQ12kBoxz_0s'}
    b=json.loads(q.post_data);who=q.headers['authorization'][7:];b['_']=who;LOG.append(b)
    if b['a']=='sub':SUBS.add(who);return {'ok':1}
    if b['a']=='unsub':SUBS.discard(who);return {'ok':1}
    if b['a']=='can':return {'l':[i for i in b['l'] if i in SUBS or i in EXTRA]}
    if b['a']=='inbox':return {'l':[{'t':'خصم الجمعة','b':'خصم على كل المشاوير','k':now()}]}
    if b['a']=='count':return {'c':{'all':37,'c':25,'cf':16,'cm':9,'d':12,'df':3,'ag':2},'l':[{'t':'خصم الجمعة','b':'خصم على كل المشاوير','g':'all','k':now()}]}
    if b['a']=='cast':return {'n':12,'cur':'x'} if not b.get('cur') else {'n':4,'cur':None}
    return {'n':1}
Q.PUSH=api;EXTRA=set()
JS="""window.__rg=2500;(()=>{let s=null;window.__s=()=>s;const mk=()=>({endpoint:'https://fcm.googleapis.com/fcm/send/x',options:{},getKey:k=>new Uint8Array(k==='auth'?16:65).buffer,unsubscribe:async()=>{s=null;return true}});const reg={pushManager:{getSubscription:async()=>s,subscribe:async()=>s=mk()}};
Object.defineProperty(navigator,'serviceWorker',{value:{register:async()=>reg,ready:Promise.resolve(reg),addEventListener(){}} });window.PushManager=window.PushManager||function(){};window.Notification=function(){};Notification.permission='default';Notification.requestPermission=async()=>Notification.permission='granted'})()"""
ev=lambda e,a='trip':[b for b in LOG if b['a']==a and b.get('ev')==e]
with P() as p:
    db=seed(plan=85,crOn=True);db['rv/85']={}
    db['live/u'+ph['d']]={'name':'أبو علي','fem':False,'card':True,'lat':32.031,'lng':44.366,'at':TS(now()-6*60000)}
    h=H(p,db);h.x.add_init_script(JS);EXTRA.add('u'+ph['d'])
    c=h.page('c');c.wait_for_timeout(500);c.click('[data-nav=acc]');c.wait_for_timeout(300);ck('بحسابي الجرس بس','إشعارات' not in c.inner_text('#v') and c.locator('[data-pg=notif]').count()==1);c.click('[data-pg=notif]');c.wait_for_timeout(300);c.evaluate("document.querySelector('[data-pg=ntf]')?.click()");c.wait_for_timeout(300);c.screenshot(path='/tmp/n_c.png');c.click('[data-pu=on]');c.wait_for_timeout(700);ck('تفعلت','شغالة، توصلك' in c.inner_text('#v') and LOG[-1]['a']=='sub',toast(c));ck('عرض',wide(c)<=390)
    c.click('[data-nav=home]') if c.locator('[data-nav=home]').count() else None;c.wait_for_timeout(300)
    c.click('[data-qk=to]');c.fill('#pq','السعد');c.wait_for_timeout(900);c.locator('#qr [data-qp]').first.click();c.wait_for_timeout(900);c.click('[data-a=order]');c.wait_for_timeout(1800)
    T=h.trips(c);t=list(T.values())[-1] if T else {};ck('انرسل لسائق طالع من التطبيق',t.get('offer')=='u'+ph['d'] and t['status']=='search',str(t)[:200]+toast(c));ck('إشعار الطلب',len(ev('new'))==1,str(LOG));c.wait_for_timeout(1500);ck('دفعة رنات ثانية',len(ev('new'))==2,str(len(ev('new'))))
    d=h.page('d');d.wait_for_timeout(800);d.screenshot(path='/tmp/n_d.png');ck('السائق يشوف الطلب','طلب جديد' in d.inner_text('#v'));d.click('[data-a=accept]');d.wait_for_timeout(1500);ck('إشعار القبول',len(ev('acc'))==1);d.click('[data-step=here]');d.wait_for_timeout(1200);ck('إشعار الوصول',len(ev('here'))==1)
    d.locator('[data-msg]').first.click();d.wait_for_timeout(500);ck('إشعار الرسالة',len(ev('msg'))==1);d.reload();d.wait_for_timeout(1500);ck('ما يتكرر بعد التحديث',len(ev('here'))==1)
    c.wait_for_timeout(300);c.evaluate("document.querySelector('#arv button')?.click()");c.wait_for_timeout(500);c.click('[data-a=cancel]');c.wait_for_timeout(300);c.locator('[data-can=oth]').click();c.wait_for_timeout(1500);ck('إشعار الإلغاء',len(ev('cancel'))==1,str(LOG[-3:]))
    c.wait_for_timeout(500);c.click('[data-nav=acc]');c.click('[data-pg=notif]');c.wait_for_timeout(300);ck('بالجرس','خصم الجمعة' in c.inner_text('#v'))
    h.fold=True;a=h.page('a');a.wait_for_timeout(500);a.screenshot(path='/tmp/n_h.png');ck('المربع بأول اللوحة',a.locator('.tile[data-sec=cast]').is_visible());a.locator('[data-sec=cast]').first.evaluate("e=>{const d=e.closest('details');if(d)d.open=true;e.click()}");a.wait_for_timeout(900);a.click('[data-pug=cf]');a.fill('#put','خصم الخميس');a.fill('#pub','كل مشاوير الخميس أرخص بـ ٥٠٠ دينار.');a.screenshot(path='/tmp/n_a.png',full_page=True);ck('عرض الإدارة',wide(a)<=390);a.click('#puf .main');a.wait_for_timeout(1200);l=[b for b in LOG if b['a']=='cast'];ck('إعلان على دفعتين',len(l)==2 and l[0]['g']=='cf' and l[1]['cur']=='x' and '١٦' in toast(a),str(l)+toast(a))
    a.click('[data-pug=c]');a.click('#pub');a.keyboard.type('نص أول');h.put(a,'users/u'+ph['c'],{'bal':7});h.put(a,'drivers/u'+ph['d2'],{'ok':0});a.wait_for_timeout(700);a.keyboard.type(' يبقى');ck('ما ينمسح وهو يكتب',a.input_value('#pub')=='نص أول يبقى',a.input_value('#pub'));a.evaluate('document.activeElement.blur()');h.put(a,'drivers/u'+ph['d2'],{'ok':1});a.wait_for_timeout(700);ck('ما ينمسح بعد الكتابة',a.input_value('#pub')=='نص أول يبقى',a.input_value('#pub'));a.click('[data-pug=d]');a.wait_for_timeout(200);ck('يبقى بتغيير الفئة',a.input_value('#pub')=='نص أول يبقى')
    a.click('[data-pug=one]');a.fill('#pup',ph['c']);a.fill('#pub','مرحبا نور');a.click('#puf .main');a.wait_for_timeout(1200);ck('لشخص واحد',any('مرحبا نور' in m['t'] for m in h.db(a,'support/u'+ph['c'])['msgs']) and LOG[-1].get('to')=='u'+ph['c'] or [b for b in LOG if b.get('to')],toast(a))
    c.click('[data-nav=acc]');c.locator('.mrow[data-a=out]').click();c.wait_for_timeout(1200);ck('خروج يمسح الموبايل','u'+ph['c'] not in SUBS and any(b['a']=='unsub' for b in LOG),str(LOG[-2:]))
    end()
