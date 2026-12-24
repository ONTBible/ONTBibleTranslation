import sys,os
S='/private/tmp/claude-501/s/853271753156/scratchpad/'; sys.argv=['x']; sys.path.insert(0,S)
import traduire as T
G=T.gabarits(); vu=set(); n=101; buf=[]; c=0; tot=0
essai=[x for x in T.lire(T.TR+'lots/lot-essai.txt')]+[x for x in T.lire(T.TR+'lots/lot-essai-2.txt')]
def ecrire():
    global buf,c,n
    if buf: open(T.TR+'lots/lot-%d.txt'%n,'w').write('\n'.join(buf)+'\n'); n+=1; buf=[]; c=0
for f in T.fichiers():
    L=[(k,t) for g,k,t,v in T.segments(f[:-3],G) if g=='seg' and k not in vu and k not in essai]
    L=[x for i,x in enumerate(L) if x[0] not in [y[0] for y in L[:i]]]
    if not L: continue
    if c>92000: ecrire()
    buf.append('@@@ fiche : '+f[:-3])
    for k,t in L: vu.add(k); buf+=['@@ '+k,t]; c+=len(t); tot+=1
ecrire(); print(n-101,'lots,',tot,'phrases')
