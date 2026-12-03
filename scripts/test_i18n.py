#!/usr/bin/env python3
"""Admin guard (CI): (1) no Vietnamese diacritics outside the string tables (src/i18n.js, js/login.js), (2) vi/en keys identical,
(3) every t('key') used exists, (4) public pre-auth files hold only the login card (no app shell, no emails),
(5) js/app/main.js is up to date, (6) data fields in HTML templates are escaped. Exit 1 on failure."""
import re,os,sys,json,subprocess
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','dashboard')
VI=re.compile(r"[àáảãạăắằẳẵặâấầẩẫậèéẻẽẹêếềểễệìíỉĩịòóỏõọôốồổỗộơớờởỡợùúủũụưứừửữựỳýỷỹỵđÀÁẢÃẠĂẮẰẲẴẶÂẤẦẨẪẬÈÉẺẼẸÊẾỀỂỄỆÌÍỈĨỊÒÓỎÕỌÔỐỒỔỖỘƠỚỜỞỠỢÙÚỦŨỤƯỨỪỬỮỰỲÝỶỸỴĐ]")
bad=[]
files=['index.html','src/shell.html']+['js/'+f for f in sorted(os.listdir(R+'/js')) if f.endswith('.js') and f!='login.js']+['src/'+f for f in sorted(os.listdir(R+'/src')) if f.endswith('.js') and f!='i18n.js']
for f in files:
    for i,l in enumerate(open(os.path.join(R,f),encoding='utf-8').read().split('\n'),1):
        if VI.search(l) and 'i18n-allow' not in l:bad.append('%s:%d hard-coded Vietnamese: %s'%(f,i,l.strip()[:80]))
node=subprocess.run(['node','-e',"global.window={};global.document={documentElement:{},readyState:'x',addEventListener(){},querySelectorAll(){return[]}};global.navigator={language:'en'};global.localStorage={getItem(){return null},setItem(){}};eval(require('fs').readFileSync(process.argv[1],'utf8'));console.log(JSON.stringify({vi:Object.keys(window.STR.vi),en:Object.keys(window.STR.en)}))",R+'/src/i18n.js'],capture_output=True,text=True)
if node.returncode:print(node.stderr);sys.exit(1)
k=json.loads(node.stdout);vi,en=set(k['vi']),set(k['en'])
for x in sorted(vi-en):bad.append('missing en key: '+x)
for x in sorted(en-vi):bad.append('missing vi key: '+x)
used=set()
for f in files:
    used|=set(re.findall(r"\bt\('([A-Za-z0-9_]+)'\)",open(os.path.join(R,f),encoding='utf-8').read()))
for x in sorted(used-vi):bad.append('t() key not defined: '+x)
# (4) public surface = login only
pub=open(R+'/index.html',encoding='utf-8').read()+open(R+'/js/login.js',encoding='utf-8').read()+open(R+'/js/boot.js',encoding='utf-8').read()
for m in ['id="nav"','appshell','class="side"','tabbar','nav_overview']:
    if m in pub:bad.append('public pre-auth file contains app markup: '+m)
for f in ['index.html','js/login.js','js/boot.js','config.js','src/shell.html']:
    p2=os.path.join(R,f)
    if os.path.exists(p2):
        for e in re.findall(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}',open(p2,encoding='utf-8').read()):
            if not e.endswith('@example.com'):bad.append('email in public file %s'%f)
node2=subprocess.run(['node','-e',"global.window={};global.document={documentElement:{},readyState:'x',addEventListener(){},querySelectorAll(){return[]}};global.navigator={language:'en'};global.localStorage={getItem(){return null},setItem(){}};global.sessionStorage=localStorage;global.location={};var src=require('fs').readFileSync(process.argv[1],'utf8');eval(src.slice(0,src.indexOf('var f=window.__fb'))+'})()');console.log(JSON.stringify({vi:Object.keys(window.STR.vi),en:Object.keys(window.STR.en)}))",R+'/js/login.js'],capture_output=True,text=True)
if node2.returncode:bad.append('login.js: '+node2.stderr[:200])
else:
    k2=json.loads(node2.stdout)
    if set(k2['vi'])!=set(k2['en']):bad.append('login.js vi/en keys differ')
    lu=set(re.findall(r"note\('err','([A-Za-z0-9_]+)'",open(R+'/js/login.js',encoding='utf-8').read()))|set(re.findall(r"out\('([A-Za-z0-9_]+)'",open(R+'/js/login.js',encoding='utf-8').read()))
    for x in sorted(lu-set(k2['en'])):bad.append('login.js key not defined: '+x)
# (5) bundle fresh
chk=subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'build_admin.py'),'--check'],capture_output=True,text=True)
if chk.returncode:bad.append(chk.stdout.strip())
# (6) unescaped data fields concatenated into HTML
DATA=r"(title|name|email|from|subject|body|msg|text|desc|note|reason|url|by|who|target|channel|lang|label|handle|slug|id|file|summary|message)"
for f in [x for x in files if x.startswith('src/')]:
    for i,l in enumerate(open(os.path.join(R,f),encoding='utf-8').read().split('\n'),1):
        for m in re.finditer(r"'\+\s*([a-z][A-Za-z0-9_]*)\."+DATA+r"\s*\+'",l):
            pre=l[max(0,m.start()-12):m.start()+1]
            ctx=l[max(0,m.start()-60):m.start()]
            if 'logAct(' in ctx or 'toast(' in ctx or 'confirm(' in ctx or 'prompt(' in ctx:continue
            if 'xss-ok' in l:continue
            bad.append('%s:%d unescaped %s.%s in HTML'%(f,i,m.group(1),m.group(2)))
print('keys vi=%d en=%d used=%d'%(len(vi),len(en),len(used)))
if bad:print('\n'.join(bad[:60]));print(len(bad),'problem(s)');sys.exit(1)
print('i18n OK')
