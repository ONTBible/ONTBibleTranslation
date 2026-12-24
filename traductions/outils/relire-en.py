import os,re,sys,collections
D=sys.argv[1]+'/'; FR=re.compile(r"\b(le|la|les|des|du|une|est|dans|avec|qui|fils|fille|père|mère|roi|pour|sur|pas|ville|était|sont|aux|chez|sous|après|avant|comme|celui|où|leur|deux)\b",re.I)
LIV=re.compile(r"\b(Genèse|Exode|Lévitique|Nombres|Deutéronome|Josué|Juges|Rois|Ésaïe|Jérémie|Ézéchiel|Osée|Joël|Abdias|Michée|Aggée|Zacharie|Malachie|Psaumes?|Proverbes|Cantique|Ecclésiaste|Esdras|Néhémie|Chroniques|Matthieu|Marc|Luc|Jean|Actes|Romains|Corinthiens|Galates|Éphésiens|Philippiens|Colossiens|Timothée|Philémon|Hébreux|Jacques|Pierre|Apocalypse|Maccabées|Siracide|Jubilés|Hénoch|Tobie)\b")
c=collections.Counter()
for f in sorted(os.listdir(D)):
    for l in open(D+f).read().split('## Formes')[0].split('\n'):
        m=re.sub(r'\[\[[^|\]]*\|?|\]\(http[^)]*\)|\*[^*]{0,400}?\*(?=\])','',l)
        x=re.sub(r'\*[^*]*\*|“[^”]*”|‘[^’]*’','',m)
        if len(FR.findall(x))>=2: c['fr']+=1; print('FR',f[:-3],'|',l[:230])
        for q in LIV.finditer(m): c['livre']+=1; print('LIVRE',f[:-3],'|',m[max(0,q.start()-60):q.end()+40])
        if re.search(r' [;?!:](?=[ *]|$)|«|»',l): c['ponct']+=1; print('PONCT',f[:-3],'|',l[:200])
        if re.search(r"\b(don't|isn't|doesn't|didn't|can't|won't)\b",l): c['contr']+=1; print('CONTR',f[:-3],l[:120])
print(c)
