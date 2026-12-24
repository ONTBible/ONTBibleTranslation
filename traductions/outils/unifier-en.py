import re,glob,sys,os
S='/private/tmp/claude-501/s/853271753156/scratchpad/'; sys.argv=['x']; sys.path.insert(0,S)
import traduire as T
FR={}
for p in glob.glob(S+'tr/lots/lot-*.txt'):
    if 'aide' not in p: FR.update(T.lire(p))
STORE='7625b161 895ed67d 1edb0932 3863d617 b3b66e01 31c78f2e e4d29520 6b26b5f6 c48be5a3 8aba92f1 061f45ca f2052a07 45041061'.split()
UN={'5fd48523':('some twelve miles','some twenty kilometers'),'25ca0ec9':('about fifty miles','about eighty kilometers'),'273498ac':('about five miles','about eight kilometers'),'57ff085d':('a little over half a mile','just under a kilometer'),'fb3a9d77':('a few miles','a few kilometers'),'5260859e':('the engagement that','the commitment that')}
n=0
for p in sorted(glob.glob(S+'tr/en/lot-*.txt')):
    if re.search('lot-(001|002|050|reporte)',p): continue
    out=[];k=None
    for l in open(p).read().split('\n'):
        if l.startswith('@@ '): k=l[3:].strip(); out.append(l); continue
        o=l; f=FR.get(k,'')
        if k in UN: assert UN[k][0] in l or UN[k][1] in l,(k,l[:200]); l=l.replace(*UN[k])
        if k in STORE: l=re.sub(r'\bstores\b','storerooms',l)
        if 'engagement' in re.sub(r'\[\[[^|\]]*','',f) and 'bəřīth' not in f: l=re.sub(r'(?<!-)\bcommitment(s?)\b',r'pledge\1',l)
        if 'tenture' in f: l=re.sub(r'\bten curtains','ten hangings',l); l=re.sub(r'\bfifty curtains','fifty hangings',l); l=l.replace('the curtains are fastened','the hangings are fastened')
        l=l.replace('Sea of Salt','Salt Sea').replace('Hadramaut','Hadhramaut') if 'Hadramut”' not in l else l
        if 'ʾallūf' in l: l=l.replace('clan leader','clan chief').replace('list of leaders','list of chiefs').replace('leaders of ʾĔdōm','chiefs of ʾĔdōm')
        l=re.sub(r'(before|for|when those who carry|have set) the chest(?= of \*\*(?:YHWH|the)|\b)(?! of [\[\w]*Yésh)',r'\1 the ark',l) if 'coffre' in f else l
        l=re.sub(r'Once the chest has arrived','Once the ark has arrived',l); l=l.replace('objects: the chest, the table','objects: the ark, the table').replace('those who carry the chest','those who carry the ark')
        n+=l!=o; out.append(l)
    open(p,'w').write('\n'.join(out))
print(n,'lignes')
