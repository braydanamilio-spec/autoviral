#!/usr/bin/env python3
"""One-off: move hard-coded Vietnamese UI strings of dashboard/js/*.js into the i18n table (keys xNNN).
Usage: i18n_extract.py [--apply]. Writes dashboard-dev/i18n-vi.json (key->vi text)."""
import re,json,sys,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','dashboard','js')
VI=re.compile(r"[àáảãạăắằẳẵặâấầẩẫậèéẻẽẹêếềểễệìíỉĩịòóỏõọôốồổỗộơớờởỡợùúủũụưứừửữựỳýỷỹỵđÀÁẢÃẠĂẮẰẲẴẶÂẤẦẨẪẬÈÉẺẼẸÊẾỀỂỄỆÌÍỈĨỊÒÓỎÕỌÔỐỒỔỖỘƠỚỜỞỠỢÙÚỦŨỤƯỨỪỬỮỰỲÝỶỸỴĐ]")
LIT=re.compile(r"'((?:[^'\\\n]|\\.)*)'")
table={};rev={}
def key(txt):
    if txt in rev:return rev[txt]
    k='x%03d'%(len(table)+1);table[k]=txt;rev[txt]=k;return k
def seg_repl(text):
    # text: raw (still escaped) segment; returns list of parts [('s',str)|('t',key)]
    m=re.match(r"^(\s*)(.*?)(\s*)$",text,re.S);lead,core,trail=m.groups()
    if not core or not VI.search(core):return None
    core_u=core.replace("\\'","'").replace('\\\\','\\')
    return lead,key(core_u),trail
def conv(lit):
    # split into tags and text
    parts=re.split(r'(<[^>]*>)',lit);out=[];any_=False
    for p in parts:
        if p.startswith('<') and p.endswith('>'):
            def attr(m):
                nonlocal any_
                r=seg_repl(m.group(2))
                if not r:return m.group(0)
                any_=True;l,k,tr=r;return m.group(1)+'"'+l+"'+t('"+k+"')+'"+tr+'"'
            out.append(re.sub(r'(=\s*)"([^"]*)"',attr,p));continue
        # text: also split on ${..}? none. keep entities
        r=seg_repl(p) if p else None
        if r:any_=True;l,k,tr=r;out.append(l+"'+t('"+k+"')+'"+tr)
        else:out.append(p)
    return ''.join(out) if any_ else None
def run(fn,apply):
    s=open(os.path.join(D,fn),encoding='utf-8').read()
    def sub(m):
        body=m.group(1)
        if not VI.search(body):return m.group(0)
        c=conv(body)
        if c is None:return m.group(0)
        res="'"+c+"'"
        res=res.replace("''+","").replace("+''","")  # tidy empty
        return res
    n=LIT.sub(sub,s)
    if apply:open(os.path.join(D,fn),'w',encoding='utf-8').write(n)
    return s!=n
for fn in ['app.js','views2.js','views3.js','gate.js','core.js']:
    run(fn,'--apply' in sys.argv)
os.makedirs(os.path.join(D,'..','..','dashboard-dev'),exist_ok=True)
json.dump(table,open(os.path.join(D,'..','..','dashboard-dev','i18n-vi.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=0)
print(len(table),'keys')
