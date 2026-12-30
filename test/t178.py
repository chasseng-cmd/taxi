from h import *
import h as Q
KID=[];TREE={'l':[]}
def api(r):
    if r.method=='GET':return {'on':1,'k':'BAAA'} if '?c=' not in r.url else {'u':WHO[0]}
    b=json.loads(r.post_data or '{}');
    if b.get('a')=='kid':KID.append(1);return {'ok':1}
    if b.get('a')=='tree':return TREE
    return {}
WHO=['']
Q.PUSH=api
N=lambda k:'u'+ph[k]
with P() as p:
    db=seed(plan=85,crOn=True);db['config/main']['net']={'on':True,'p':[5,4,3,2,1]}
    for k in list(db):
        if k.startswith('users/'):db[k].pop('ref',None);db[k].pop('refS',None)
    db['users/'+N('m')]['ref']=N('c');TREE['l']=[{'i':'newgirl','b':N('d'),'n':'زينب','k':'f'}]
    h=H(p,db);m=h.page('m');m.wait_for_timeout(1500);ck('سجل نفسه تحت صاحبه',len(KID)==1,KID);m.reload();m.wait_for_timeout(1200);ck('مرة وحدة',len(KID)==1)
    d=h.page('d');d.wait_for_timeout(1200);d.click('[data-nav=acc]');d.wait_for_timeout(300);d.evaluate("document.querySelector('[data-pg=tree]').click()");d.wait_for_timeout(1200);d.click('.sqt.me');d.wait_for_timeout(300);ck('تطلع بدون الإدارة','زينب' in d.inner_text('.sqb'),d.inner_text('.sqb'))
    a=h.page('a');a.wait_for_timeout(1500);a.evaluate("document.querySelector('[data-sec=tree]').click()");a.wait_for_timeout(500)
    def link(x,y):a.evaluate("([x,y])=>{const q=[x,y];window.prompt=()=>q.shift();window.confirm=()=>true}",[ph[x],ph[y]]);a.click('[data-a=refset]');a.wait_for_timeout(900);return toast(a)
    a.screenshot(path='/tmp/wn/refset.png',full_page=True);ck('ربط',('انربط' in link('d','c')) and h.db(a,'users/'+N('d'))['ref']==N('c'),toast(a));ck('مربوط قبل','مربوط من قبل' in link('d','m'));ck('ما يصير دائرة','ما يصير' in link('c','d'),toast(a));ck('نفسه','ما مسجل' in link('c','c'));a.wait_for_timeout(800);ck('طلع بالشجرة الرسمية',any(y['i']==N('d') for y in h.db(a,'team/'+N('c'))['l']))
    end()
