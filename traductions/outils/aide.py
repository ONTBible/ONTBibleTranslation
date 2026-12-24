import sys,os,difflib
S='/private/tmp/claude-501/s/853271753156/scratchpad/'; lang=sys.argv[1]; sys.argv=['x']; sys.path.insert(0,S)
import traduire as T
G=T.gabarits(); TS={}
for f in sorted(os.listdir(T.TR+lang)):
    if f.startswith('lot-'): TS.update(T.lire(T.TR+lang+'/'+f))
R=T.lire(T.TR+'lots/lot-050.txt'); fait=set(); o=[]
for f in T.fichiers():
    n=f[:-3]; T.LEX=S+'fiches/lexique/'
    new=[(k,t) for g,k,t,v in T.segments(n,G) if g=='seg' and k in R and k not in fait]
    if not new: continue
    T.LEX=S+'avant-lex/'; old=[(k,t) for g,k,t,v in T.segments(n,G) if g=='seg'] if os.path.exists(T.LEX+f) else []
    o.append('@@@ fiche : '+n)
    for k,t in new:
        fait.add(k); o+=['@@ '+k,t]
        for q,a in old:
            if q in TS and len(a)>12 and sum(b.size for b in difflib.SequenceMatcher(None,a,t,False).get_matching_blocks() if b.size>9)/len(a)>.6: o.append('    en : '+TS[q])
open(S+'tr/lots/lot-050-aide.txt','w').write('\n'.join(o)+'\n')
