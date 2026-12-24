"""Reporte une traduction après des corrections du français : la phrase dont seule la graphie change garde sa traduction, les autres sont à refaire.
reporter.py <langue> <lexique d'avant>"""
import sys,os,re,difflib,json
S='/private/tmp/claude-501/s/853271753156/scratchpad/'; lang,av=sys.argv[1],sys.argv[2].rstrip('/')+'/'
sys.argv=['x']; sys.path.insert(0,S)
import traduire as T; from graphies import graphie
G=T.gabarits(); TS={}
D=T.TR+lang+'/'
for f in sorted(os.listdir(D)):
    if f.startswith('lot-') and f!='lot-reporte.txt': TS.update(T.lire(D+f))
def segs(f): return [(k,t) for g,k,t,v in T.segments(f,G) if g=='seg']
besoin={}
for f in T.fichiers():
    for k,t in segs(f[:-3]): besoin.setdefault(k,(f[:-3],t))
manque={k:v for k,v in besoin.items() if k not in TS}
rep={}; T.LEX=av; vieux={}
for f in T.fichiers():
    for k,t in segs(f[:-3]):
        n=graphie(t); vieux[T.cle(n)]=(k,t)
reste={}
for k,(f,t) in manque.items():
    if k in vieux and vieux[k][0] in TS:
        rep[k]=graphie(TS[vieux[k][0]])
    else: reste[k]=(f,t)
open(D+'lot-reporte.txt','w').write(''.join('@@ %s\n%s\n'%x for x in rep.items()))
open(T.TR+'lots/lot-reporte.txt','w').write(''.join('@@ %s\n%s\n'%(k,besoin[k][1]) for k in rep))
if not os.path.exists(T.TR+'lots/lot-050.txt') or reste: open(T.TR+'lots/lot-050.txt','w').write(''.join('@@ %s\n%s\n'%(k,t) for k,(f,t) in reste.items()))
print(len(besoin),'phrases ;',len(manque),'nouvelles clés ;',len(rep),'reportées ;',len(reste),'à traduire,',sum(len(t) for _,t in reste.values()),'caractères')
