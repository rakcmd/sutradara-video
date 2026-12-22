#!/usr/bin/env python3
"""Latin (ejaan Sunda) -> aksara Sunda. Pakai: python aksara_sunda.py "teks"
é = taling, e = pepet, eu = paneuleung."""
import re, sys, unicodedata

U = lambda n: chr(n)
VOKAL = {'a':0x1B83,'i':0x1B84,'u':0x1B85,'é':0x1B86,'o':0x1B87,'e':0x1B88,'eu':0x1B89}
TANDA = {'a':None,'i':0x1BA4,'u':0x1BA5,'é':0x1BA6,'o':0x1BA7,'e':0x1BA8,'eu':0x1BA9}
KONS = dict(zip("k q g ng c j z ny t d n p f v b m y r l w s x h".split(), range(0x1B8A, 0x1BA1)))
KONS.update({'kh':0x1BAE,'sy':0x1BAF})
MEDIAL = {'y':0x1BA1,'r':0x1BA2,'l':0x1BA3}
AKHIR = {'ng':0x1B80,'r':0x1B81,'h':0x1B82}
TOKEN = re.compile(r"eu|ng|ny|kh|sy|[a-zé]|\d+|.", re.S)

def ubah(teks):
    t = TOKEN.findall(unicodedata.normalize('NFC', teks).lower())
    g = lambda i: t[i] if i < len(t) else ''
    out, i = [], 0
    while i < len(t):
        x = t[i]
        if x.isdigit():
            out.append('|' + ''.join(U(0x1BB0 + int(d)) for d in x) + '|'); i += 1; continue
        if x in KONS:
            out.append(U(KONS[x])); i += 1
            if g(i) in MEDIAL and g(i+1) in VOKAL:
                out.append(U(MEDIAL[g(i)])); i += 1
            if g(i) not in VOKAL:
                out.append(U(0x1BAA)); continue
            if TANDA[g(i)]: out.append(U(TANDA[g(i)]))
        elif x in VOKAL:
            out.append(U(VOKAL[x]))
        else:
            out.append(x); i += 1; continue
        i += 1
        if g(i) in AKHIR and g(i+1) not in VOKAL:
            out.append(U(AKHIR[g(i)])); i += 1
    return ''.join(out)

if __name__ == '__main__':
    print(ubah(' '.join(sys.argv[1:]) or sys.stdin.read()))
