"""a real WebKit (the engine of the iPhone's browser, here its Linux build, with its separate graphics process) driven over WebDriver: from wk import WK"""
import json,urllib.request,subprocess,time,base64,os,sys
class WK:
    def __init__(s,w=932,h=430,ua=None):
        s.x=subprocess.Popen(['Xvfb',':97','-screen','0','1600x1200x24'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1.5)
        env=dict(os.environ,DISPLAY=':97',LIBGL_ALWAYS_SOFTWARE='1',WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS='1',WEBKIT_DISABLE_DMABUF_RENDERER='0',no_proxy='localhost,127.0.0.1',NO_PROXY='localhost,127.0.0.1'); env.pop('HTTP_PROXY',None)
        s.d=subprocess.Popen(['WebKitWebDriver','--port=4455'],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1); s.sid=None
        r=s.c('POST','/session',{'capabilities':{'alwaysMatch':{'webkitgtk:browserOptions':{'binary':'/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser','args':['--automation','--geometry=%dx%d'%(w,h)]},'pageLoadStrategy':'none'}}}); s.sid=r['sessionId']
        s.c('POST','/window/rect',{'width':w,'height':h}); s.c('POST','/timeouts',{'script':600000,'pageLoad':300000})
    def c(s,m,p,b=None):
        q=urllib.request.Request('http://127.0.0.1:4455'+(('/session/'+s.sid) if s.sid else '')+p,method=m,data=json.dumps(b).encode() if b is not None else None,headers={'Content-Type':'application/json'}); o=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        try: return json.load(o.open(q,timeout=700))['value']
        except urllib.error.HTTPError as e: raise RuntimeError(e.read().decode()[:600])
    def go(s,u): s.c('POST','/url',{'url':u})
    def js(s,code,*a): return s.c('POST','/execute/sync',{'script':code,'args':list(a)})
    def ajs(s,code,*a): return s.c('POST','/execute/async',{'script':code,'args':list(a)})
    def shot(s,f): open(f,'wb').write(base64.b64decode(s.c('GET','/screenshot')))
    def until(s,code,t=60):
        for i in range(int(t*2)):
            try:
                if s.js('return '+code): return True
            except RuntimeError as e: err=e
            time.sleep(.5)
        return False
    def close(s):
        try: s.c('DELETE','')
        except Exception: pass
        for p in (s.d,s.x): p.terminate()
