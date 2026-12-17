import sys
D=sys.argv[1]
p=''.join(l.strip() for l in open(D+'/z340_plain.txt') if l.strip())
ref=''.join(l.strip() for l in open(sys.argv[2]) if l.strip())
def seg(base, nrows, text):
    cells=[(r,c) for r in range(nrows) for c in range(17)]
    g=lambda rc: p[(base+rc[0])*17+rc[1]]
    used=set(); path=[]; k=0; segs=[]
    def run(start,k):
        n=0; rc=start; u=set()
        while k+n<len(text) and rc not in used and rc not in u and g(rc)==text[k+n]:
            u.add(rc); n+=1; rc=((rc[0]+1)%nrows,(rc[1]+2)%17)
        return n
    while k<len(text):
        best=max((run(s,k),s) for s in cells if s not in used)
        n,s=best; segs.append((k,n,(base+s[0]+1,s[1]+1)))
        rc=s
        for i in range(n):
            used.add(rc); path.append((base+rc[0])*17+rc[1]); rc=((rc[0]+1)%nrows,(rc[1]+2)%17)
        k+=n
    return segs,path
for base,txt in ((0,ref[:153]),(9,ref[153:306])):
    segs,path=seg(base,9,txt); print('sección base',base,'segmentos (k,len,(fila,col) inicio):',segs)
