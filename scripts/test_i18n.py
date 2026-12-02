#!/usr/bin/env python3
"""i18n guard for dashboard/: (1) no Vietnamese diacritics outside js/i18n.js (HTML/JS), (2) vi/en keys identical,
(3) every t('key') used exists in both languages. Exit 1 on failure. Run in CI: python3 scripts/test_i18n.py"""
import re,os,sys,json,subprocess
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','dashboard')
VI=re.compile(r"[àáảãạăắằẳẵặâấầẩẫậèéẻẽẹêếềểễệìíỉĩịòóỏõọôốồổỗộơớờởỡợùúủũụưứừửữựỳýỷỹỵđÀÁẢÃẠĂẮẰẲẴẶÂẤẦẨẪẬÈÉẺẼẸÊẾỀỂỄỆÌÍỈĨỊÒÓỎÕỌÔỐỒỔỖỘƠỚỜỞỠỢÙÚỦŨỤƯỨỪỬỮỰỲÝỶỸỴĐ]")
bad=[]
files=['index.html']+['js/'+f for f in sorted(os.listdir(R+'/js')) if f!='i18n.js']
for f in files:
    for i,l in enumerate(open(os.path.join(R,f),encoding='utf-8').read().split('\n'),1):
        if VI.search(l) and 'i18n-allow' not in l:bad.append('%s:%d hard-coded Vietnamese: %s'%(f,i,l.strip()[:80]))
js=open(R+'/js/i18n.js',encoding='utf-8').read()
node=subprocess.run(['node','-e',"global.window={};global.document={documentElement:{},readyState:'x',addEventListener(){},querySelectorAll(){return[]}};global.navigator={language:'en'};global.localStorage={getItem(){return null},setItem(){}};eval(require('fs').readFileSync(process.argv[1],'utf8'));console.log(JSON.stringify({vi:Object.keys(window.STR.vi),en:Object.keys(window.STR.en)}))",R+'/js/i18n.js'],capture_output=True,text=True)
if node.returncode:print(node.stderr);sys.exit(1)
k=json.loads(node.stdout);vi,en=set(k['vi']),set(k['en'])
for x in sorted(vi-en):bad.append('missing en key: '+x)
for x in sorted(en-vi):bad.append('missing vi key: '+x)
used=set()
for f in files:
    used|=set(re.findall(r"\bt\('([A-Za-z0-9_]+)'\)",open(os.path.join(R,f),encoding='utf-8').read()))
for x in sorted(used-vi):bad.append('t() key not defined: '+x)
print('keys vi=%d en=%d used=%d'%(len(vi),len(en),len(used)))
if bad:print('\n'.join(bad[:60]));print(len(bad),'problem(s)');sys.exit(1)
print('i18n OK')
