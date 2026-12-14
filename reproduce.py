# Offline replay of selected calculations on saved numerical evidence.
import json, hashlib, math
from decimal import Decimal
from pathlib import Path

def check(ok, label):
    if not ok:
        raise ValueError(label)

raw = Path(__file__).with_name('values.json').read_bytes()
check(hashlib.sha256(raw).hexdigest() == '08c4da6a62b4b34bd744ee09aa193e2245bfadb4b8c437d05bb8a91b452ad02c', 'input fingerprint')
data = json.loads(raw)
def triplet(q,n):
    l,m,r = q
    return [round(x,n) for x in (m,m-l,r-m)]
check(len(data)==5,'five configurations')
for name,v in data.items():
    h = triplet(v['H0'],1)
    check(h==v['printed_H0'],name+' H0')
    print(name,h)
    if 'ifu' in name:
        for k in ('IFU','population'):
            t=triplet(v[k],2)
            check(t==v[k+'_reference'],name+' '+k)
            print(k,t)
print('PASS: selected summary calculations')
