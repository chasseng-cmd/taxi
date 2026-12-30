exec(open('run.py').read().split("er=[]")[0])
st={'v':'4','n':0}
with P() as p:
    g=p.chromium.launch().new_page();g.route('**/*',serve)
    def ver(r):st['n']+=1;r.fulfill(body=st['v'])
    g.route('**/version.txt*',ver);urls=[];g.on('framenavigated',lambda f:urls.append(f.url))
    g.goto('https://app.test/');g.wait_for_timeout(9000);print('newer:',urls)
    st['v']='3';urls.clear();g.goto('https://app.test/');g.wait_for_timeout(3000);print('same:',urls)
