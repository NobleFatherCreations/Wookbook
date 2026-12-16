import re
exec(open('docs/mozilla/optc/fields.py').read())
allt=""
for n,L,(lo,hi),u,t in F:
    v=len(t) if u=='c' else len(t.split()); allt+=t+"\n"
    print('ok ' if lo<=v<=hi and (L is None or v<=L) else 'CHK',v,f"{lo}-{hi}",L,n)
def grams(x):
    w=re.findall(r"[a-z0-9']+",x.lower()); return set(tuple(w[i:i+3]) for i in range(len(w)-2))
A=open('docs/mozilla/MOZILLA-LOI-FINAL.md').read(); B=open('docs/mozilla/MOZILLA-LOI-OPTION-B.md').read()
C=grams(allt); ov=C&(grams(A)|grams(B))
print('3-gram overlap %.1f%%'%(100*len(ov)/len(C))); print(sorted(' '.join(g) for g in ov))
ban=["tap back","nightlight","3 a.m","statue on the shelf","necklace","i'd rather show you","bank card","wristband","shopping list","father of four","medication list","two million","i've made the things","i have the idea"]
print('banned images:',[b for b in ban if b in allt.lower()],'| emdash',allt.count('—'))
print('banned words:',re.findall(r'(?i)\b(delve|tapestry|testament|paradigm|democratiz\w*|foster|leverag\w*|empower\w*|holistic|underserved|ecosystem|architect|robust|seamless)\b',allt))
nums=re.findall(r'\b(?:\d[\d,]*|one|two|three|four|five|six|seven|eight|nine|ten|twelve|fifteen|thousand)\b',allt.lower()); 
from collections import Counter; print('numbers used:',Counter(nums))
