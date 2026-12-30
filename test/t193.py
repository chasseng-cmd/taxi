from h import *
import glob,re
# كلمة سائق وسائقة بشاشات الإدارة، والبحث بالإملاء القديم والجديد
OLD='ساي'+'ق'
MEAS="""old=>{const o=[];for(const e of document.querySelectorAll('body *')){if(!e.childNodes.length||!e.offsetParent)continue;const n=[...e.childNodes].filter(x=>x.nodeType===3&&/سائق/.test(x.data));if(!n.length)continue;const t=n.map(x=>x.data),h=e.offsetHeight,cut=e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflow!=='visible';n.forEach(x=>x.data=x.data.replace(/سائق/g,old));const h2=e.offsetHeight;n.forEach((x,i)=>x.data=t[i]);if(cut||h!==h2)o.push((cut?'مقصوص ':'سطر زايد ')+t.join('').trim().slice(0,60))}return o}"""
bad=[];S='/tmp/p192_'
def look(g,n,shot=0):
    t=g.inner_text('body');ck('إملاء '+n,OLD not in t);bad.extend(n+': '+x for x in g.evaluate(MEAS,OLD));ck('عرض '+n,wide(g)<=390,wide(g))
    if shot:g.screenshot(path=S+n+'.png',full_page=shot==2)
    return t
with P() as p:
    I=lambda k:'u'+ph[k];db=seed();db['users/'+I('d2')].update(name='أم علي',g='f');db['drivers/'+I('d2')].update(name='أم علي',fem=True)
    h=H(p,db);h.keep=True;a=h.page('a');a.wait_for_timeout(800);hub=lambda:(a.evaluate("document.querySelector('[data-nav=hub]').click()"),a.wait_for_timeout(300));hub();look(a,'إدارة',1)
    for k in a.evaluate("[...new Set([...document.querySelectorAll('#v [data-sec]')].map(x=>x.dataset.sec))]"):
        q=a.locator(f'#v [data-sec="{k}"]')
        if not q.count():continue
        q.first.evaluate('x=>x.click()');a.wait_for_timeout(300);look(a,'إدارة_'+k,1);hub()
    import subprocess;z=re.search(r'const nz=(.+);\n',open(APP+'app.js',encoding='utf8').read())[1];r=json.loads(subprocess.check_output(['node','-e','const S=String,lat0=x=>x,z='+z+";console.log(JSON.stringify([z('السائقة أم علي'),z('السايقة أم علي')]))"]));ck('البحث يقبل الإملاءين',r[0]==r[1],r)
    l=[f for f in glob.glob(APP+'*.js')+glob.glob(APP+'*.html')+glob.glob(APP+'functions/**/*.js',recursive=True)+glob.glob(APP+'demo/*.js')+glob.glob(APP+'demo/*.html') if OLD in open(f,encoding='utf8').read()];ck('ماكو إملاء قديم بالملفات',not l,l)
    print('\n'.join(sorted(set(bad))));ck('ماكو سطر انكسر أو انقص',not bad,len(bad))
end()
