"""Réécrit les notes de `## Source` qui montraient notre cuisine au lecteur, et recolle les phrases coupées.
   python3 corrections-notes.py <coffre>   — idempotent"""
import re,sys,os,glob
C=sys.argv[1]+'/lexique/'
gentile=lambda forme,ref: f"""Dans le texte hébreu, ce nom porte toujours l'article, « le » : {forme}, en *Genèse* {ref} par exemple. La forme sans article, donnée ici, est celle du dictionnaire. Aucun verset ne l'écrit telle quelle."""
compose=lambda ref,n: f"""Le nom s'écrit en {n} mots, mais les dictionnaires le comptent comme un seul nom, avec un seul numéro (*Genèse* {ref})."""
N={
'Perizzi':gentile('הַפְּרִזִּי','13:7'),'Tsemari':gentile('הַצְּמָרִי','10:18'),'Girgashi':gentile('הַגִּרְגָּשִׁי','10:16'),
'Sini':gentile('הַסִּינִי','10:17'),'Ḥiwwi':gentile('הַחִוִּי','10:17'),'Zouzim':gentile('הַזּוּזִים','14:5'),'Qadmoni':gentile('הַקַּדְמֹנִי','15:19'),
'Malki-tsedeq':compose('14:18','deux'),'Beʾer-laḥai-roʾi':compose('16:14','trois'),'Bet-ʾEl':compose('12:8','deux'),'Ḥatsatson-Tamar':compose('14:7','deux'),
'tevilah':"""La Bible hébraïque n'emploie pas ce nom : il n'a donc pas de numéro. Elle emploie le verbe dont il vient, *tāval* (2881), tremper, plonger, seize fois. Le nom **təvīlāh** est apparu plus tard, pour parler du *miqwèh*, le bain où l'on s'immerge.

Racine : 2881 · *tāval*.""",
'milah':"""La Bible hébraïque n'emploie pas ce nom sous cette forme : il n'a donc pas de numéro. Elle emploie le verbe dont il vient, *mūl* (4135 a), trente-quatre fois, dont *Genèse* 17:10. Elle a aussi un nom voisin, מוּלָה (4139), une seule fois, en *Exode* 4:26. La forme **mīlāh** vient des rabbins, qui nomment ainsi l'acte.

Racine : 4135 a · *mūl*.""",
'shaliaḥ':"""La Bible hébraïque n'emploie pas ce nom : il n'a donc pas de numéro. Elle emploie le verbe dont il vient, *shālaḥ* (7971), envoyer, huit cent quarante-sept fois. Le numéro 7972, parfois cité, est un verbe araméen. Le nom שָׁלִיחַ est apparu plus tard.

Racine : 7971 · *shālaḥ*.""",
'Reḥovot-ʿIr':"""Le nom est fait de deux mots, et chacun a son numéro dans les dictionnaires : רְחֹבֹת (7344), puis עִיר (5892 b), « ville » (*Genèse* 10:11).""",
'Shaweh-Qiryatayim':"""Le nom est fait de deux mots, et chacun a son numéro dans les dictionnaires : שָׁוֵה (7740), puis קִרְיָתַיִם (7156) (*Genèse* 14:5).""",
'YHWH ʾElohim':"""Ce sont deux mots, et chacun a son numéro. *Genèse* 2 et 3 les disent ensemble.""",
'ʾAdonai YHWH':"""Ce sont deux mots, et chacun a son numéro.""",
'refaʾim':"""Les dictionnaires donnent deux numéros à ce mot, selon ce qu'il désigne. 7496 : les ombres des morts, huit fois (*Psaumes* 88:11 (88:10) ; *Ésaïe* 14:9, 26:14 et 26:19 ; *Proverbes* 2:18, 9:18 et 21:16 ; *Job* 26:5). 7497 b : le peuple ancien, dix-neuf fois (*Genèse* 14:5 et 15:20, puis surtout *Deutéronome*, *Josué*, *Samuel* et *Chroniques*).""",
'shed':"""Le texte hébreu n'emploie que le pluriel, deux fois, sous la forme *la-shédīm*. Le singulier שֵׁד est la forme du dictionnaire. Aucun verset ne l'écrit.""",
'tsiyyi':"""Le texte hébreu n'emploie que le pluriel : *tsiyyīm* quatre fois, *lə-tsiyyīm* deux fois. Le singulier צִיִּי est la forme du dictionnaire. Aucun verset ne l'écrit. *Tsī*, le navire, est un autre mot (6716).""",
'saʿir':"""Trois mots s'écrivent de la même façon, et les dictionnaires les séparent par une lettre. 8163 a : « velu », dit de l'homme de *Genèse* 27:11 et 27:23. 8163 b : le bouc, 53 emplois. 8163 c, celui de cette page : les quatre emplois où le mot désigne des êtres, ceux à qui l'on sacrifiait et ceux qui hantent les ruines.""",
'roʾeh':"""Ce numéro est celui du voyant, un titre. Les cinq emplois sont dans *1 Samuel* 9 (9:9 deux fois, 9:11, 9:18 et 9:19), toujours avec l'article : הָרֹאֶה, « le voyant ». Le même mot sans article veut dire « voyant » au sens de « en train de voir ». C'est alors une forme du verbe *řāʾāh* (7200), comme en *Genèse* 13:15.

Les dictionnaires rangent aussi sous le verbe cinq autres versets où le mot est pourtant un titre : Shəmūʾél le **řoʾèh** (*1 Chroniques* 9:22, 26:28 et 29:29) et Ḥănānī le **řoʾèh** (*2 Chroniques* 16:7 et 16:10).""",
'roʿeh':"""Le berger n'a pas de numéro à lui. Les dictionnaires le rangent sous le verbe *řāʿāh*, « paître », dont il est une forme. Sous ce numéro, ==91 emplois== disent le berger, et 65 le verbe.""",
'Moreh':"""Les dictionnaires donnent deux numéros à ce mot. 4176 : le lieu (*Genèse* 12:6 ; *Deutéronome* 11:30 ; *Juges* 7:1). 4175 : le nom commun (*Joël* 2:23, deux fois ; *Psaumes* 84:7 (84:6)). Cette page réunit les deux, parce que ==le lieu porte le nom de la chose==.""",
'nakhar':"""Les dictionnaires partagent ce verbe en deux : 5234 a, quarante-deux emplois, et 5234 b, sept emplois.""",
'Tsevoyim':"""Le nom n'est écrit avec ses voyelles qu'une fois dans la *Genèse*, en 10:19 : וּצְבֹיִם. En 14:2 et 14:8, on n'en a que les consonnes, צביים. *Osée* 11:8 l'écrit avec un *ʾālèf* de plus : כִּצְבֹאיִם.""",
'Zamzummim':"""Le nom ne paraît qu'une fois dans tout le texte hébreu, en *Deutéronome* 2:20, et au pluriel.""",
'Zucheus':"""Le nom ne nous vient que du slavon d'église, une vieille langue de Russie et des Balkans, qui le tient d'un texte grec perdu. Aucun texte hébreu ne le porte : il n'a donc pas de numéro, et l'écrire en hébreu serait l'inventer.""",
'parashah':"""Le mot ne paraît que deux fois dans la Bible hébraïque, dans *Esther*, où il veut dire ==l'exposé exact== d'une somme ou d'une grandeur. L'ONT l'emploie dans l'autre sens qu'il a pris ensuite : une division du texte.""",
'Ben-ʿAmmi':"""Les dictionnaires comptent ce nom comme un seul, sous le numéro 1151, même s'il s'écrit en deux mots : בֶּן, « fils de », puis עַמִּי, « mon peuple » (*Genèse* 19:38).""",
}
temoin=re.compile(r"Dérivé du témoin, non tapé : l'hébreu que le corpus lui apparie,\s+retrouvé à \*(?:Bə-řéʾshīth|(1 Chroniques)\*) ([\d:]+)\*?\.")
def dit(m): return "On lit ce nom en *%s* %s."%(m[1] or 'Genèse',m[2])
memenum=re.compile(r"Le texte hébreu donne un seul numéro au nom, (\d+), et deux personnes le portent dans la même \*Bə-řéʾshīth\*\.")
jumeaux=re.compile(r"Aucune des deux fiches ne le prend : toucher le nom de l'une ouvrirait la fiche de l'autre\.")
def note(t,n):
    i=t.index('\n## Source'); j=t.find('\n## ',i+5); j=len(t) if j<0 else j+1
    bloc=t[i:j].strip().split('\n'); tete=next(l for l in bloc[1:] if l.strip())
    fin=t[j:]
    return t[:i]+'\n## Source\n\n'+tete+'\n\n'+n+'\n'+('\n'+fin if fin else '')
DEB=re.compile(r'\s*(?:[-*+] |\d+\. |[|>#]|---|===|```)|\s{4}|\s*$')
def recolle(t):
    out=[]; code=False
    for l in t.split('\n'):
        if l.startswith('```'): code=not code
        if out and not code and not DEB.match(l) and out[-1].strip() and not re.match(r'\s*[|>#]|\s{4}|---|```',out[-1]) and not out[-1].endswith('  ') and not out[-1].endswith('\\'):
            a=out[-1].rstrip()
            out[-1]=(a[:-1]+'-' if False else a+' ')+l.strip()
        else: out.append(l)
    return '\n'.join(out)
if __name__=='__main__':
    ch=[]
    for f,n in N.items():
        p=C+f+'.md'
        if not os.path.exists(p): print('absente',f); continue
        t=open(p).read(); u=note(t,n)
        if u!=t: open(p,'w').write(u); ch.append(f)
    r=0
    for p in glob.glob(C+'*.md'):
        t=open(p).read(); t2=memenum.sub(r'Les dictionnaires donnent un seul numéro à ce nom, \1, et deux hommes le portent dans la *Genèse*.',temoin.sub(dit,t)); u=recolle(jumeaux.sub("Aucune des deux pages ne le porte, parce qu'il désigne autant l'un que l'autre.",t2))
        if u!=t: open(p,'w').write(u); r+=1
    print(len(ch),'notes réécrites ;',r,'fiches recollées')
