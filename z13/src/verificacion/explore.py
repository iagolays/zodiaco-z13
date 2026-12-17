import sys
D=sys.argv[1]
p=''.join(l.strip() for l in open(D+'/z340_plain.txt') if l.strip())
ref=''.join(l.strip() for l in open(sys.argv[2]) if l.strip())
g=[p[r*17:(r+1)*17] for r in range(20)]
for r in range(9,18): print(r+1, g[r])
sec=ref[153:306]
print(sec)
# expected path
for k in range(153):
    r,c=k%9,(2*k)%17
    ch=g[9+r][c]
    if ch!=sec[k]: print(k, 'pos',(10+r,c+1),'tiene',ch,'debería',sec[k])
