import sys,glob,re
L,p=sys.argv[1],sys.argv[2]; S='/private/tmp/claude-501/s/853271753156/scratchpad/tr/%s/'%L
F={f:open(f).read().split('\n') for f in sorted(glob.glob(S+'lot-*.txt'))}
n=0; fait=set()
for l in open(p).read().split('\n'):
    if not l.strip(): continue
    c=l.split('\t'); k,a,b=c[0],c[1],c[2]; ok=False
    for f,T in F.items():
        for i,x in enumerate(T):
            if x=='@@ '+k:
                if T[i+1].count(a)==1: T[i+1]=T[i+1].replace(a,b); ok=True; fait.add(f)
    n+=ok
    if not ok: print('NON',k,a[:60])
for f in fait: open(f,'w').write('\n'.join(F[f]))
print(n,'corrections',len(fait),'fichiers')
