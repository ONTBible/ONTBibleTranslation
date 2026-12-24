"""Sens, italiques, fautes relevées par les traducteurs (lots 1 à 49). corrections-2.py <coffre>"""
import sys,os,re
L=sys.argv[1]+'/lexique/'
C=[
('Aristarkhos',"Il compte parmi les rares hommes","Aristarkhos compte parmi les rares hommes"),
('Aristarkhos',"Dans la lettre à Philémon, il salue encore, parmi les compagnons de travail de Shāʾūl, entre","Dans la lettre à Philémon, il envoie encore son salut. Shāʾūl le nomme parmi ses compagnons de travail, entre"),
('Barzillay-pere-de-ʿAdriʾel',"[[Shaʾul-fils-de-Qish|Shāʾūl]] est l'autre.","Leur autre grand-père est [[Shaʾul-fils-de-Qish|Shāʾūl]]."),
('Mivsam-fils-de-Shallum',"et le suivant ou presque s'appelle","et le suivant s'appelle"),
('Mikhayehu-fils-de-Gemaryahu',"Son père, Gəmařyāhū, l'a supplié","Gəmařyāhū, le père de Mīkhāyhū, a supplié le roi"),
('Loʾ-Ruḥamah',"Le verset suivant nous apprend","La suite nous apprend"),
('Lewi',"Le texte hébreu range aussi sous ce numéro l'homme, une vingtaine de fois ; le texte hébreu y nomme la tribu plus souvent, une quarantaine de fois.","Ce numéro vaut aussi pour l'homme, une vingtaine de fois. Le texte hébreu nomme plus souvent la tribu, une quarantaine de fois."),
('Qoraḥ',"Le corpus garde la mémoire d'un troisième.","Le récit du désert garde la mémoire d'un quatrième."),
('Pinḥas',"## Deux hommes portent ce nom","## Trois hommes portent ce nom"),
('Lavan',"[[Yaʿaqov-fils-de-Yitsḥaq|Yaʿăqov]] s'enfuit avec ses filles et ses troupeaux. Lāvān le poursuit","[[Yaʿaqov-fils-de-Yitsḥaq|Yaʿăqov]] s'enfuit avec les filles de Lāvān et ses propres troupeaux. Lāvān le poursuit"),
('Le-disciple-que-Yeshuaʿ-aimait',"et personne ne le reconnaît. C'est lui qui dit","et personne ne le reconnaît. C'est le disciple que Yéshūaʿ aimait qui dit"),
('Lamekh-fils-de-Metoushael',"un enfant pour ma meurtrissure.\n> Si [[Qayin]] est vengé sept fois, ==Lèmèkh==","un enfant pour ma meurtrissure.* »\n> « *Si [[Qayin]] est vengé sept fois, ==Lèmèkh=="),
('Shewaʾ',"Ses filles : [[Makhbenah|Makhbénāh]] et [[Givʿaʾ|Givʿāʾ]].","Le texte le dit « père » de [[Makhbenah|Makhbénāh]] et de [[Givʿaʾ|Givʿāʾ]], deux noms qui sont peut-être ceux de villages."),
('Yarovʿam-fils-de-Yoʾash',"jusqu'à la mer Morte","jusqu'à la mer du Sel, la mer Morte"),
('Yehudah',"Des deux fils de Léʾāh, l'un donne","De ces deux fils de Léʾāh, l'un donne"),
('Zevadyah-fils-d-ʾElpaʿal',"Un verset plus haut","Deux versets plus haut"),
('Yoḥanan-fils-de-Yoʾshiyyahu',"« **YHWH** a fait grâce », il s'est penché vers nous","« **YHWH** a montré sa faveur », il s'est penché vers nous"),
('lev',"Le troisième mot du tableau est","Le deuxième verbe du tableau est"),
('kanaf',"24:12 (24:4 et 24:11))","24:12 (24:11))"),
('naviʾ',"C'est aussi pourquoi elle appelle","C'est aussi pourquoi l'ONT appelle"),
('tevel',"C'est la troisième ligne qui décide, et il faut s'y arrêter : les deux premiers mots nomment","C'est le troisième mot qui décide, et il faut s'y arrêter : les deux premiers nomment"),
('ʾAmatsyah-kohen-de-Bet-ʾEl',"père de [[ʿUzziyyāhū]], sous le fils de qui ʿĀmōs date sa parole","père de [[ʿUzziyyāhū]]. C'est sous le règne d'ʿUzziyyāhū que ʿĀmōs date sa parole"),
('shanah',"On n'en est pas sûr. Les dictionnaires le rapprochent","Son origine n'est pas sûre. Les dictionnaires rapprochent le mot"),
('neqevah',"Regarde les deux petits mots de la fin. La phrase dit","Regarde les deux petits mots qui désignent l'humain. La phrase dit"),
('neshamah',"Ce qui donne son poids à une phrase","Cela donne son poids à une phrase"),
('neshamah',"« *à la sueur de tes* ʾappayim*, tu mangeras du pain* »","« *à la sueur de tes* ʾappayim, *tu mangeras du pain* »"),
('shavat',"il* shāvath*, et il reprit souffle*","il* shāvath, *et il reprit souffle*"),
('Dan-fils-de-Yaʿaqov',"« *ʾĔlohīm m'a rendu le droit, et il a aussi entendu ma voix, et il m'a donné un fils ; c'est pourquoi elle l'appela Dan* »","« **ʾĔlohīm** *m'a rendu le droit, et il a aussi entendu ma voix, et il m'a donné un fils* ». Et le récit ajoute : « *c'est pourquoi elle l'appela Dan* »"),
('Paras',"« *le sar du royaume","« *le **sař** du royaume"),
('Paras',"combattre le sar de Pāřas","combattre le **sař** de Pāřas"),('Paras',"viendra le sar de","viendra le **sař** de"),
('Paras',"l'un des premiers sāřīm","l'un des premiers **sāřīm**"),
('Neri',"avec *nér*, la lampe","avec *néř*, la lampe"),('Neri',"*Nériyyāh*","*Néřiyyāh*"),
('Delilah',"comme *lāylāh* (*laylāh* / לַיְלָה)","comme *laylāh* (לַיְלָה)"),
('Lappidot',"qu'en Juges 4:4","qu'en *Juges* 4:4"),
('La-fille-de-Meshullam',"(*Néhémie* 4:1-2)","(*Néhémie* 4:1-2 (4:7-8))"),
('Mikhah',"et les **kohén** et les","et les **kohănīm** et les"),
('Mivtsar',"(*Psaumes* 108:11)","(*Psaumes* 108:11 (108:10))"),
('Yoʾshiyyahu',"et de tout sa **nèfèsh**","et de toute sa **nèfèsh**"),
('Yoḥanan-fils-de-Zavdai',"==doter== . C'est","==doter==. C'est"),
('gavoah',"rien de son lév.==","rien de son **lév**.=="),
('Shaʾul-fils-de-Qish',"« *fils de la Kenaʿanite* »","« *fils de la Kənaʿănīth* »"),
('Shaʾul-fils-de-Qish',"un lévite des listes","un Léwī des listes"),
('Shaweh-Qiryatayim',"en Nephtali","en Naftālī"),
('parashah',"Le grand rouleau d'Isaïe","Le grand rouleau d'*Ésaïe*"),
('yeled',"le mot *ben* :","le mot *bén* :"),
('ʾAgur',"participe passif de *ʾagar*","participe passif de *ʾāgař*"),
('ʾAdoniyyah',"et de *-yah*, **YHWH**","et de *-yāh*, **YHWH**"),
('ʾAdoniyyah',"la source de Rogel","la source de Řogél"),
('ʾAmatsyah-fils-de-Yoʾash',"et de *-yah*, **YHWH**","et de *-yāh*, **YHWH**"),
('ʾAmatsyah-kohen-de-Bet-ʾEl',"et de *-yah*, **YHWH**","et de *-yāh*, **YHWH**"),
('ʾAmatsyah-kohen-de-Bet-ʾEl',"fils de Nevat,","fils de Nəvāṭ,".replace('ṭ','t')),
('ʾAdonai YHWH',"109:21 ; 140:8 ; 141:8)","109:21 ; 140:8 (140:7) ; 141:8)"),
('ʾAdonai YHWH',"Le plus souvent, le prophète ouvre","Le plus souvent, le **nāvīʾ** ouvre"),
('ʾAdoniqam',"Les fils de ʾĂdonīqām","Les fils d'ʾĂdonīqām"),('ʾAdoniqam',"Pour les fils de ʾĂdonīqām","Pour les fils d'ʾĂdonīqām"),
('ʾAviḥayil-pere-de-Tsuriʾel',"et une **ʾishshāh** du **mèlèkh** Řəḥavʿām (*2 Chroniques* 11:18)","et une femme de la maison de Dāwid, dans le récit des mariages du **mèlèkh** Řəḥavʿām (*2 Chroniques* 11:18)"),
('ʾAsaf-fils-de-Berekhyahu',"frappent les cymbales (3:10)","frappent les cymbales (*Esdras* 3:10)"),
('ʾUriyyah-le-Ḥitti',"[[Bat-Shevaʿ|Bath-Shèvaʿ]], sa **ʾishshāh**, et elle","[[Bat-Shevaʿ|Bath-Shèvaʿ]], la **ʾishshāh** d'ʾŪřiyyāh, et elle"),
('ʾel-shaddai',"L'akkadien *shadū*","L'akkadien *šadû*"),
('ʿAzaryah-compagnon-de-Daniyyeʾl',"disait « YHWH a aidé »","disait « **YHWH** a aidé »"),
('ʿAtalyah',"*2 Rois* 8:18, 26 et 11 ;","*2 Rois* 8:18 et 8:26, puis tout le chapitre 11 ;"),
('ʿEver',"un pays du sud de l'Arabie","un pays du midi de l'Arabie"),
('ʾElyoʿenay-de-la-tribu-de-Shimʿon',"« *se sont étendus en grand nombre* »","« *se sont étendues en grand nombre* »"),
('ʾElyashiv-kohen-du-onzieme-tour',"la porte des moutons","la porte des Brebis"),
('ʿanah',"roi de Moab, dresse","roi de Mōʾāv, dresse"),('ʿanah',"« *courbé Moab pendant","« *courbé Mōʾāv pendant"),
('ʿanah',"la **shifḥāh** égyptienne de","la **shifḥāh** mitsřīth de"),
('ʿOuts',"və-ʾèřèts-ʿŪts","və-ʾèřèts-ʿŪts".replace('və','bə')),
('ʿorlah',"« *ce Philistin, cet* **ʿāřél** »","« *ce Pəlishtī, ce* **ʿāřél** »"),
('ʿod',"« *ʿOd tous","« *ʿŌd tous"),
('Ḥananyah-compagnon-de-Daniyyeʾl',"*We-hen la* —","*Wə-hén lā* —"),
('ʿavad',"Book_of_Jubilees.8.30","Book_of_Jubilees.8.19"),
('Yerushalayim',"Juges 19:10 l'appelle","*Juges* 19:10 l'appelle"),('Yerushalayim',"un lévite passe","un Léwī passe"),
('Yoḥaʾ-fils-de-Beriʿah',"« *fils de Vəřīʿāh* »","« *fils de Bəřīʿāh* »"),
('Yehoshuaʿ-fils-de-Yehotsadaq',"c'est le numéro du fils de Nūn, que le témoin nomme ainsi plus de deux cents fois, et c'est sa fiche qui s'ouvre sur un יְהוֹשֻׁעַ, même chez *Aggée*.","c'est aussi le numéro du fils de Nūn, que le texte hébreu nomme ainsi plus de deux cents fois."),
('Shimʿon-le-magicien',"que le témoin nomme sous ce numéro","que le texte hébreu nomme sous ce numéro"),
('Naqdimon',"et ce n'est pas le témoin : ==aucun numéro de Strong ne peut lui être attribué==","et la Bible hébraïque ne le porte pas : ==il n'a donc pas de numéro=="),
('Palti-fils-de-Layish',"(*Paltī* / פַּלְטִי) On ne sait pas ce que ce nom veut dire. *2 Samuel* 3:15 l'appelle Paltīʾél, une forme plus longue.","(*Paltī* / פַּלְטִי). Le nom vient du verbe *pālat*, s'échapper, être mis hors de danger. *2 Samuel* 3:15 l'appelle Paltīʾél, une forme plus longue : « délivrance de **ʾÉl** »."),
('Ninweh',"vers l'an 700. En 612,","vers l'an 700 avant notre ère. En 612,"),
('Mattityahu',"L'ONT la range parmi les *Eduyot*","L'ONT la range parmi les *ʿÉdūyōth*"),
('Yisraʾel',"Au IXᵉ siècle, la stèle","Au IXᵉ siècle avant notre ère, la stèle"),
('ḥozeh',"ʿĀmōs, qu'un prêtre veut chasser, se fait appeler **ḥozèh**","ʿĀmōs est appelé **ḥozèh** par le prêtre qui veut le chasser"),
('Ḥawwah',"l'un d'eux fait dire à l'homme : le serpent","l'un d'eux met ces mots dans la bouche de l'homme : le serpent"),
]
for n in ('Bar-Talmay','Bar-Yeshuaʿ','Bar-ʾAbbaʾ'): C.append((n,"L'hébreu donné ici est le nom qui se tient derrière.","Les lettres hébraïques données ici écrivent le nom araméen qui se tient derrière."))
n=0; reste=[]
for f,a,b in C:
    p=L+f+'.md'
    if not os.path.exists(p): reste.append(('absente',f)); continue
    s=open(p).read()
    N=chr(160); fin=lambda x:x.replace('« ','«'+N).replace(' »',N+'»')
    ra=re.compile(re.escape(a).replace('\\ ','[ '+N+']')    ); rb=re.compile(re.escape(b).replace('\\ ','[ '+N+']'))
    if ra.search(s) and not (rb.search(s) and a in b): open(p,'w').write(ra.sub(lambda m:fin(b),s)); n+=1
    elif not rb.search(s): reste.append((f,a[:60]))
print(n,'corrections'); [print(*r) for r in reste]
# le même roi avait deux fiches
D='ʾAḥazyahu-fils-d-ʾAḥʾav'; G='ʾAḥazyah-fils-de-ʾAḥʾav'
if os.path.exists(L+D+'.md') and os.path.exists(L+G+'.md'): os.remove(L+D+'.md'); print('doublon retiré')
for r,_,fs in os.walk(sys.argv[1]):
    if '/.git' in r: continue
    for f in fs:
        if f.endswith(('.md','.json')):
            q=os.path.join(r,f); s=open(q).read()
            if D in s: open(q,'w').write(s.replace(D,G)); print('renvoi',f)
