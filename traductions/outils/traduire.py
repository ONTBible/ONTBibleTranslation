"""Traduire les fiches, phrase par phrase.

  traduire.py gabarits                    les phrases répétées, dans tr/gabarits.txt
  traduire.py lot <n> <fichier-de-clés>   les phrases de ces fiches, dans tr/lots/<n>.txt
  traduire.py verifier <langue> <fichier> marques figées, phrases manquantes
  traduire.py batir <langue> <vault> <sortie> [clés]   fiches complètes seulement
"""
import collections,hashlib,json,os,re,sys
S='/private/tmp/claude-501/s/853271753156/scratchpad/'; TR=S+'tr/'; LEX=S+'fiches/lexique/'
PONTS=json.load(open(TR+'ponts.json'))
LIVRES='Genèse Exode Lévitique Nombres Deutéronome Josué Juges Samuel Rois Ésaïe Jérémie Lamentations Ézéchiel Osée Joël Amos Abdias Jonas Michée Nahoum Habacuc Sophonie Aggée Zacharie Malachie Psaumes Proverbes Job Cantique Ruth Ecclésiaste Esther Daniel Esdras Néhémie Chroniques Matthieu Marc Luc Jean Actes Romains Corinthiens Galates Éphésiens Philippiens Colossiens Thessaloniciens Timothée Tite Philémon Hébreux Jacques Pierre Jude Apocalypse Siracide Jubilés'.split()
NUM=r'\d+(?::\d+(?:-\d+(?::\d+)?)?)?'
REF=re.compile(r'\*?(?:[1-3] )?(?:'+'|'.join(LIVRES)+r'|Psaume|Actes des [Aa]pôtres)\*? '+NUM+r'\*?(?: \('+NUM+r'\))?(?![\d:])')
FIGE=re.compile(REF.pattern+r'|\[\[[^\]]*\]\]|\*\*[^*]+\*\*|[֐-׿יִ-ﭏ](?:[֐-׿יִ-ﭏ  ]*[֐-׿יִ-ﭏ])?|(?<=\]\()https?://[^)]+|\d+')
def masque(l):
    v=[]
    def f(m): v.append(m[0]); return '⟦%d⟧'%len(v)
    return FIGE.sub(f,l),v
def cle(s): return hashlib.sha1(s.encode()).hexdigest()[:8]
SYLL=re.compile(r'^\*([^*]+)\* — on appuie sur \*([^*]+)\*\.$')
def fichiers(): return sorted(f for f in os.listdir(LEX) if f.endswith('.md') and f[0]!='.')
def fiche(f): return [l for l in open(LEX+f+'.md').read().split('\n') if l.strip()]
def compte():
    C=collections.Counter()
    for f in fichiers():
        for l in fiche(f[:-3]):
            if SYLL.match(l): l='*⟦1⟧* — on appuie sur *⟦2⟧*.'; C[l]+=1; continue
            C[masque(l)[0]]+=1
    return C
def lire(p):
    r={}; k=None
    if os.path.exists(p):
        for l in open(p):
            l=l.rstrip('\n')
            if l.startswith('@@@'): continue
            if l.startswith('@@ '): k=l[3:].strip(); r[k]=''
            elif k and l.strip(): r[k]+=l
    return r
def gabarits(): return lire(TR+'gabarits.txt')
TRIVIAL=re.compile(r'^[\s⟦⟧\d·—+*().,;:/a-c-]*$')
def segments(f,G):
    """(genre, clé, texte à traduire, valeurs)"""
    for l in fiche(f):
        m=SYLL.match(l)
        if m: yield 'syll',None,l,[m[1],m[2]]; continue
        if l.startswith('# ') or l in('## Source','## Formes'): yield 'nu',None,l,[]; continue
        t,v=masque(l)
        if TRIVIAL.match(t): yield 'nu',None,l,v
        elif cle(t) in G: yield 'gab',cle(t),t,v
        else: yield 'seg',cle(l),l,v
MOT=re.compile(r"(?:[\wʾʿ]|-(?=[\wʾʿ]))+",re.U)
FRANCAIS=set('Temple Le La Les Dieu Bible Lettre Loi Jardin Égypte Rome L Un Une Sa Son Ce Leur Comment Samaritaine Belle Porte Cantique Brebis Droite Trente Douze Sept Perse Oint Orient Zélé Qénites Celui Celui-là Celle Deux'.split())
SAVANT=re.compile('[ʾʿřḥṭāēīōūăĕŏə]')
def descripteur(d):
    """« Lèmèkh, fils de Məthūshèlaḥ » → « ⟦1⟧, fils de ⟦2⟧ », et les noms."""
    v=[]
    def f(m):
        w=m[0]
        if w in FRANCAIS or (w[0].islower() and not SAVANT.search(w)) or not (SAVANT.search(w) or w.lstrip('ʾʿ')[:1].isupper()): return w
        v.append(w); return '⟦%d⟧'%len(v)
    t=MOT.sub(f,d); 
    while True:   # deux noms qui se suivent sont un seul nom
        m=re.search(r'⟦(\d+)⟧ ⟦(\d+)⟧',t)
        if not m: break
        i=int(m[1]); v[i-1]+=' '+v.pop(i); t=t[:m.start()]+'⟦%d⟧'%i+re.sub(r'⟦(\d+)⟧',lambda q:'⟦%d⟧'%(int(q[1])-1),t[m.end():])
    return t,v
def dits():
    """Tous les noms à descripteur que les fiches affichent : titres et liens."""
    C=collections.Counter()
    for f in fichiers():
        x=open(LEX+f).read()
        for d in re.findall(r'^# (.+)$',x,re.M)+re.findall(r'\[\[[^\]|]+\|([^\]]+)\]\]',x):
            t,v=descripteur(d)
            if re.search('[a-zéèà]',re.sub(r'⟦\d+⟧','',t)): C[t]+=1
    return C
HE={}
def noms_hebreux():
    par_cle={}; par_nom={}
    for f in fichiers():
        x=open(LEX+f).read(); m=re.search(r'^(?:[^·\n]*) · ([\u0590-\u05ff][\u0590-\u05ff ]*)$',x[x.find('\n## Source'):],re.M); t=re.search(r'^# (.+)$',x,re.M)
        if m and t:
            h=re.sub('[\u0591-\u05c7]',lambda q:q[0] if q[0]=='\u05be' else '',m[1]).strip(); par_cle[f[:-3]]=h
            v=descripteur(t[1])[1]
            if v: par_nom.setdefault(v[0],h)
    return par_cle,par_nom
def traduit_nom(d,TD,cle_fiche=None):
    t,v=descripteur(d); k=cle(t)
    if HE:
        if t=='⟦1⟧' and cle_fiche in HE['cle']: return HE['cle'][cle_fiche]
        if t=='⟦1⟧': return HE['nom'].get(d,d)
        v=[HE['nom'].get(x,x) for x in v]
    return re.sub(r'⟦(\d+)⟧',lambda m:v[int(m[1])-1],TD[k]) if k in TD else d
def liens(s): return collections.Counter(re.findall(r'\[\[([^\]|]+)',s))
def marques(s):
    c=liens(s); s2=re.sub(r'\[\[[^\]]*\]\]','',s)
    c.update(re.findall(r'\*\*[^*]+\*\*',s2)); c.update(m[0] for m in REF.finditer(s2)); s3=REF.sub('',s2)
    c.update(re.findall(r'[֐-׿יִ-ﭏ]+|https?://[^)\s]+',s3)); return c
def livre(n,lang):
    n=n.strip('*'); m=re.match(r'([1-3]) (.+)',n); num,b=(m[1],m[2]) if m else ('',n)
    X=json.load(open(TR+lang+'/livres.json')) if os.path.exists(TR+lang+'/livres.json') else {}
    if n in X: return X[n]
    if (num+' '+b).strip() in PONTS: return PONTS[(num+' '+b).strip()][lang]
    raise KeyError(n)
def ref(r,lang):
    m=re.match(r'(\*?)(.+?)(\*?) ('+NUM+r')(\*?)( \(.*\))?$',r); return m[1]+livre(m[2],lang)+m[3]+' '+m[4]+m[5]+(m[6] or '')
REP=lambda b:b.startswith(('gabarits','descripteurs'))
def verifier(lang,p):
    G=gabarits(); src={} 
    base=os.path.basename(p)
    src=lire(TR+base) if REP(base) else lire(TR+'lots/'+base)
    t=lire(p); e=[]
    for k,s in src.items():
        if k not in t or not t[k].strip(): e.append((k,'manque')); continue
        if REP(base): a,b=(collections.Counter(re.findall(r'⟦\d+⟧',x)) for x in (s,t[k]))
        else: a,b=marques(s),marques(t[k])
        if lang=='he' and not REP(base):
            h=re.compile('[ְ-ׇ]'); a,b=({x:n for x,n in c.items() if not re.match('[֐-׿]',x)} for c in (a,b))
        if a!=b: e.append((k,'marques : attendu %s ; reçu %s'%(dict(collections.Counter(a)-collections.Counter(b)),dict(collections.Counter(b)-collections.Counter(a)))))
        for q in ('**','=='):
            if s.count(q)!=t[k].count(q): e.append((k,'%s : %d au lieu de %d'%(q,t[k].count(q),s.count(q))))
        if t[k].count('*')%2: e.append((k,'étoiles impaires'))
        if t[k]==s and len(s)>40 and re.search(r' (le|la|les|des|une?|est) ',s): e.append((k,'non traduit'))
    for k in t:
        if k not in src: e.append((k,'clé inconnue'))
    return e
LIVRE_SEUL=re.compile(r'\*((?:[1-3] )?(?:'+'|'.join(LIVRES)+r'))\*')
def livres_seuls(l,lang):
    """Titres de livres cités sans numéro de chapitre."""
    def t(m):
        try: return '*'+livre(m[1],lang)+'*'
        except KeyError: return m[0]
    return LIVRE_SEUL.sub(t,l)
def finir_en(l):
    """Ponctuation anglaise, et titres de livres cités sans numéro."""
    if '](http' not in l or True:
        l=re.sub('[ \u00a0\u202f]+([;?!])',r'\1',l); l=re.sub('[ \u00a0\u202f]+:(?=[ \n*]|$)',':',l)
        l=re.sub('«[ \u00a0\u202f]*','“',l); l=re.sub('[ \u00a0\u202f]*»','”',l)
    def t(m):
        try: return '*'+livre(m[1],'en')+'*'
        except KeyError: return m[0]
    l=LIVRE_SEUL.sub(t,l); l=re.sub(r'\*Exode Rabbah\*','*Exodus Rabbah*',l)
    return l.replace('1 Maccabées','1 Maccabees').replace('2 Maccabées','2 Maccabees')
def batir(lang,out,cles):
    G=gabarits(); TG=lire(TR+lang+'/gabarits.txt'); TS={}; TD=lire(TR+lang+'/descripteurs.txt')
    for f in os.listdir(TR+lang):
        if re.match(r'^lot-',f): TS.update(lire(TR+lang+'/'+f))
    R=json.load(open(TR+lang+'/syllabes.json')); os.makedirs(out,exist_ok=True); n=0; manque=0
    def dit(s):
        for a,b in R: s=re.sub(a,b,s)
        return s
    if lang=='he': 
        HE['cle'],HE['nom']=noms_hebreux(); p=TR+'he/noms.json'
        if os.path.exists(p): HE['nom'].update(json.load(open(p)))
    for f in cles:
        r=[]; ok=True
        src=open(LEX+f+'.md').read().split('\n'); it=iter(segments(f,G))
        for l in src:
            if not l.strip(): r.append(l); continue
            g,k,t,v=next(it)
            if l.startswith('# '): x='# '+traduit_nom(l[2:],TD,f)
            elif l in('## Source','## Formes') or g=='nu': x=l
            elif g=='syll':
                a=[dit(q) for q in v]; x=TG[cle('*⟦1⟧* — on appuie sur *⟦2⟧*.')].replace('⟦1⟧',a[0]).replace('⟦2⟧',a[1])
            elif g=='gab':
                if k not in TG: ok=False; break
                x=re.sub(r'⟦(\d+)⟧',lambda m:v[int(m[1])-1],TG[k])
            else:
                if k not in TS: ok=False; break
                x=TS[k]
            x=re.sub(r'(\[\[[^\]|]+\|)([^\]]+)(\]\])',lambda m:m[1]+traduit_nom(m[2],TD,m[1][2:-1])+m[3],x)
            x=x if g=='syll' else REF.sub(lambda m:ref(m[0],lang),x)
            r.append(finir_en(x) if lang=='en' else livres_seuls(x,lang))
        if ok: open(out+'/'+f+'.md','w').write('\n'.join(r)); n+=1
        else: manque+=1
    print(lang,n,'fiches bâties,',manque,'incomplètes')
if __name__=='__main__':
    a=sys.argv
    if a[1]=='gabarits':
        C=compte(); L=[(t,n) for t,n in C.most_common() if n>=3 and not TRIVIAL.match(t)]
        open(TR+'gabarits.txt','w').write(''.join('@@ %s\n%s\n'%(cle(t),t) for t,n in L)); print(len(L),'gabarits,',sum(n for _,n in L),'lignes couvertes')
    elif a[1]=='descripteurs':
        C=dits(); open(TR+'descripteurs.txt','w').write(''.join('@@ %s\n%s\n'%(cle(t),t) for t,n in C.most_common())); print(len(C),'descripteurs')
    elif a[1]=='lot':
        G=gabarits(); vu={}
        for f in open(a[3]).read().split('\n'):
            if f:
                for g,k,t,v in segments(f,G):
                    if g=='seg': vu.setdefault(k,(f,t))
        os.makedirs(TR+'lots',exist_ok=True)
        open(TR+'lots/lot-%s.txt'%a[2],'w').write(''.join('@@ %s\n%s\n'%(k,t) for k,(f,t) in vu.items())); print(len(vu),'phrases',sum(len(t) for _,t in vu.values()))
    elif a[1]=='verifier':
        e=verifier(a[2],a[3]); [print(*x) for x in e]; print(len(e),'erreur(s)')
    elif a[1]=='batir':
        batir(a[2],a[3],[x for x in open(a[4]).read().split('\n') if x] if len(a)>4 else [f[:-3] for f in fichiers()])
