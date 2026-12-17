import sys, collections, html, re
D = sys.argv[1]
def rows(f): return [l.rstrip('\n') for l in open(f, encoding='ascii') if l.strip()]
def flat(f): return ''.join(rows(f))
def keypage(path):
    t = open(path).read(); t = re.sub(r'<[^>]*>', ' ', t); t = html.unescape(t)
    keys = {}; cur = None
    for line in t.splitlines():
        s = line.split()
        if line.strip() in ('Z408:', 'Z340:'): cur = line.strip()[:-1]; keys[cur] = {}; continue
        if cur and len(s) == 2 and len(s[0]) == 1 and s[0].isupper():
            for c in s[1]: keys[cur][c] = s[0]
    return keys
def report(name, c, p):
    assert len(c) == len(p), (name, len(c), len(p))
    print(f"== {name}: {len(c)} símbolos, {len(set(c))} distintos; texto {len(p)}")
    m = collections.defaultdict(collections.Counter)
    for a, b in zip(c, p): m[a][b] += 1
    bad = {k: v for k, v in m.items() if len(v) > 1}
    print("  símbolos con >1 letra:", len(bad))
    for k, v in sorted(bad.items()):
        pos = [i for i, (a, b) in enumerate(zip(c, p)) if a == k]
        minor = [(i // 17 + 1, i % 17 + 1, p[i]) for i in pos if p[i] != v.most_common(1)[0][0]]
        print(f"   {k!r}: {dict(v)}  minoritarias (fila,col,letra): {minor}")
    return m
z408, p408 = flat(f'{D}/z408.txt'), flat(f'{D}/z408_plain.txt')
z340, p340 = flat(f'{D}/z340.txt'), flat(f'{D}/z340_plain.txt')
assert [len(r) for r in rows(f'{D}/z408.txt')] == [len(r) for r in rows(f'{D}/z408_plain.txt')]
assert [len(r) for r in rows(f'{D}/z340.txt')] == [len(r) for r in rows(f'{D}/z340_plain.txt')]
m408 = report('Z408', z408, p408); m340 = report('Z340', z340, p340)
# independent key (Oranchak z340-z408-keys.html)
K = keypage(sys.argv[2])
for nm, c, p in (('Z408', z408, p408), ('Z340', z340, p340)):
    k = K[nm]; miss = sorted(set(c) - set(k))
    dec = ''.join(k.get(x, '?') for x in c)
    diff = [(i // 17 + 1, i % 17 + 1, c[i], p[i], dec[i]) for i in range(len(c)) if dec[i] != p[i]]
    print(f"== clave independiente {nm}: símbolos sin clave {miss}; discrepancias con texto alineado {len(diff)}: {diff}")
# Z340 transposition (Oranchak/Blake/Van Eycke 2020): sections 1 (rows1-9) and 2 (rows10-18)
# read by stepping +1 row, +2 cols (wrapping) from top-left; section 3 (rows 19-20) read straight.
def untranspose(s):
    # Nils Kopal's reverser (github.com/n1k0m0/Zodiac-340-Transposition-Reverser), ported
    def walk(b, skip=lambda x, y: False):
        out=[]; x=y=0
        for _ in range(153):
            if not skip(x, y): out.append(b[x + y*17])
            x=(x+2)%17; y=(y+1)%9
        return ''.join(out)
    b1=s[:153]
    b2=s[153:306]
    b2=b2[:88]+b2[101]+b2[88:]   # error de desplazamiento del Zodiac en la 6.a fila del bloque 2
    b2=b2[:102]+b2[103:]
    p2=walk(b2, lambda x, y: y==0 and x>=11) + b2[11:17]   # "LIFEIS" (fila 10, cols 12-17) sin transponer
    return walk(b1)+p2+s[306:]
def fix_sec3(t):
    # sección 3 (filas 19-20) se lee recta, pero el texto tiene palabras escritas al revés
    return t[:306]+t[306:].replace('EFILWILLEBNAEASYENONIECIDARAPDEATH','LIFEWILLBEANEASYONEINPARADICEDEATH')
dec340 = ''.join(K['Z340'].get(x, '?') for x in z340)
read = fix_sec3(untranspose(dec340))
print("== Z340 clave independiente + transposición:\n ", read)
ref = flat(sys.argv[3])
print("  coincide con 'Zodiac 340 solved.txt' (AZdecrypt):", read == ref, [(i, read[i], ref[i]) for i in range(340) if read[i] != ref[i]][:20])
print("  untranspose(z340_plain) == solved:", fix_sec3(untranspose(p340)) == ref)
