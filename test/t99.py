from h import *
N=lambda k:'u'+ph[k]
src=open('t92.py').read().split("    T=lambda")[1].split("\n")[0]
exec('T=lambda'+src)
with P() as p:
    db=seed(plan=85);db['trips/T1']=T(1,pay='w',wl=4000,paid='ok');db['trips/T2']=T(200,pay='w',wl=4000,paid='ok')
    h=H(p,db);d=h.page('d');v=d.inner_text('#v');ck('وصلت للرصيد تبين',v.count('وصلت لرصيدك')==1,v[:300])
    d.evaluate("()=>{const o=Date.now;Date.now=()=>o()+200000}");h.put(d,'config/main',{'ad':False});d.wait_for_timeout(800);ck('تختفي بعد ٣ دقايق','وصلت لرصيدك' not in d.inner_text('#v'));end()
