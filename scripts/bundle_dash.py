#!/usr/bin/env python3
"""Inline dashboard css/js into one HTML file for static preview/screenshots: bundle_dash.py OUT.html"""
import re,sys,os
d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','dashboard')
h=open(d+'/index.html',encoding='utf-8').read()
h=h.replace('<link rel="stylesheet" href="css/app.css">','<style>'+open(d+'/css/app.css',encoding='utf-8').read()+'</style>')
dev=os.path.join(d,'..','dashboard-dev')
js=open(dev+'/demo.js',encoding='utf-8').read()+'\n'+''.join(open(d+'/src/%s.js'%n,encoding='utf-8').read()+'\n' for n in ['i18n','vault','core','views','views2','views3','views4','views5','views6','views7','icons','app'])
h=re.sub(r'<script src="config.js".*?</script>','',h)
h=h.replace('<meta name="robots"',open(d+'/src/shell.html',encoding='utf-8').read()+'<meta name="robots"',1)
h=h.replace('<script src="js/theme.js"></script>','')
rep='<script>window.__fb=null;window.__DEV=true;document.addEventListener("DOMContentLoaded",function(){document.body.classList.add("authed")});</script><script>'+js.replace('</script>','<\\/script>')+'</script>'
h=re.sub(r'<script type="module"[^>]*></script>',lambda m:rep,h,flags=re.S)
open(sys.argv[1],'w',encoding='utf-8').write(h)
