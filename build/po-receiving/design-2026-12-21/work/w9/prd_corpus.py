import re,json,glob
def norm(s):
    s=s.replace('\\[','[').replace('\\]',']').replace('\\_','_').replace('\\*','*')
    s=s.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"').replace('\u2026','...')
    s=s.replace('**','').replace('\u00a0',' ')
    s=re.sub(r'\s+',' ',s).strip().lower()
    return s
def load():
    corpus={}
    for f in sorted(glob.glob('requirements/RQ-part*.md')):
        cur=None; inv=False
        for line in open(f,encoding='utf-8'):
            m=re.match(r'^### (S\d+-[A-Z]+\d+[a-z]?)\s*$',line)
            if m: cur=m.group(1); inv=False; continue
            if line.startswith('**Verbatim'): inv=True; continue
            if line.startswith('**Testable') or line.startswith('**Screen'): inv=False
            if cur and inv and line.startswith('>'):
                corpus.setdefault(cur,'')
                corpus[cur]+=' '+line.lstrip('> ').rstrip()
            m=re.match(r"^- `\| (S\d+-[A-Z]+\d+[a-z]?) \| (.*?) \| (.*) \|`",line)
            if m:
                corpus.setdefault(m.group(1),'')
                corpus[m.group(1)]+=' §8: '+m.group(2)+' :: '+m.group(3)
    return {k:norm(v) for k,v in corpus.items()}
if __name__=='__main__':
    c=load(); print(len(c)); print(sum(len(v) for v in c.values()))
    json.dump(c,open('design-2026-12-21/work/w9/prd-corpus.json','w'),indent=0)
