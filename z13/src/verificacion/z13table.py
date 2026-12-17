import sys, collections
D=sys.argv[1]
f=lambda n: ''.join(open(f'{D}/{n}').read().split())
C={'Z408':(f('z408.txt'),f('z408_plain.txt')),'Z340':(f('z340.txt'),f('z340_plain.txt'))}
z13=f('z13.txt'); z32=f('z32.txt')
print('Z13', z13, len(z13), 'distintos', len(set(z13)), collections.Counter(z13).most_common())
def info(s):
    out=[]
    for nm,(c,p) in C.items():
        cnt=collections.Counter(b for a,b in zip(c,p) if a==s)
        out.append(f"{nm}: " + (', '.join(f'{k}×{v}' for k,v in cnt.most_common()) if cnt else 'no aparece'))
    return ' | '.join(out)
for s in dict.fromkeys(z13+'t()68'): print(repr(s), info(s))
print('Z32', len(z32), len(set(z32)))
for s in dict.fromkeys(z32): print(repr(s), info(s))
