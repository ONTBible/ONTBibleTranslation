"""Une seule graphie par nom. graphie(ligne) vaut pour le français comme pour une traduction.
graphies.py <coffre>"""
import re,sys,os
B=r"(?<![\w\u02be\u02bf/|\[-])"; F=r"(?![\w\u02be\u02bf]|-(?=\w)|\|)"
M=dict(x.split('>') for x in """Tsōř>Tsoř|Gilboʿa>Gilboaʿ|ʾÈdōm>ʾĔdōm|Ləwiyyīm>Ləwiyyim|Tsiqlāg>Tsīqəlag|Tsiqlag>Tsīqəlag|Yəřéḥō>Yəřīḥō|Rivlah>Řivlāh|Tsidonīm>Tsīdonīm|Tsīdōn>Tsīdon|Datan>Dāthān|Mosheh>Moshèh|ʾAhărōn>ʾAhăřon|məvassér>məvasséř|Machéronte>Makhairous|Binyāmīn>Binyāmin|Zəvulūn>Zəvūlun|Zevulun>Zəvūlun|Pāřās>Pāřas|Qidron>Qidřōn|Kaftōřīm>Kaftořīm|Hāgār>Hāgāř|kèrèm>kèřèm|Petor>Pəthōř|Shafan>Shāfān|ʾAgagi>ʾĂgāgī|ʾAkhīsh>ʾĀkhīsh|ʾÎsh>ʾĪsh|ʿĒsāw>ʿÉsāw|Dammāsèq>Dammèsèq|ʾĂgag>ʾĂgāg|Nebuchadnetstsar>Nəvūkhadnètstsař|Nəvūkhadnèʾttsař>Nəvūkhadnètstsař|Shūshān>Shūshan|Yēshūaʿ>Yéshūaʿ|ʿAmmonīth>ʿAmmōnīth|ʿAmmonit>ʿAmmōnīth|Yahu>Yāhū|Troas>Trōas|Mikhāyhū>Mīkhāyhū|Sīnāy>Sīnay|Yərūshālayim>Yəřūshālayim|Ḥārān>Ḥāřān|Tappuaḥ>Tappūaḥ|ʾÈlpāʿal>ʾÈlpaʿal|Shīloh>Shiloh|Refidim>Řəfīdīm|Dāwīd>Dāwid|Boaz>Boʿaz|ʿOmrī>ʿOmřī|Barakhyah>Barakhyāh|ʾOholīvāmāh>ʾOhŏlīvāmāh|Sotah>Sotāh|pantokratōř>pantokratōr|Lewites>Ləwiyyim|Martha>Marta|ʿAnoq>ʿĂnōq|ʿAnaqi>ʿĂnāqī|Tsōʿař>Tsoʿař|Béth-Lèḥèm>Béth Lèḥèm|Salluʾ>Sallūʾ|Řāmōth>Řāmoth|ʾÈth-Baʿal>ʾÈthbaʿal|ʾĪkhāvōd>ʾĪ-Khāvōd|ʾAřnon>ʾAřnōn|ḥātsér>ḥātséř|ḥéleq>ḥélèq|Shabbat>Shabbat""".split('|'))
del M['Shabbat']
R=re.compile(B+'('+'|'.join(map(re.escape,sorted(M,key=len,reverse=True)))+')'+F)
PAIRE=re.compile(r"\(\*[^)]*?[\u05d0-\u05ea][^)]*\)|\[[^\]|]*\]\(https?[^)]*\)|\[\[[^\]|]*(?:\]\]|\|)|\*[^*]*\* / [\u0590-\u05ff]+")
def nu(s):
    s=R.sub(lambda q:M[q[1]],s)
    s=s.replace("Beit-Shan","Béth Shəʾān").replace("ʿOved-ʾEdom","ʿOvéd ʾĔdōm").replace("Qiřyath-Yəʿāřīm","Qiřyath Yəʿāřīm")
    s=re.sub(r"ʾĂřam(?!m| Nahăř| Naharayim| Tsōv| Béth| Maʿă)",'ʾĂřām',s)
    s=re.sub(B+r"(?<!Tel )Dan"+F,"Dān",s)
    return re.sub(r"\bd'Yisřāʾél","de Yisřāʾél",s)
def graphie(l):
    if l.startswith(('*ʾ',)) and '— on appuie' in l: return l
    r=[];i=0
    for m in PAIRE.finditer(l): r.append(nu(l[i:m.start()])); r.append(m[0]); i=m.end()
    r.append(nu(l[i:])); s=''.join(r)
    s=s.replace("Ramot-[[Gilʿād]]","Řāmoth [[Gilʿād]]")
    s=re.sub(r"(?<![\w\[|-])\*Yeho-\*","*Yəhō-*",s); s=s.replace("**malʾakh**","**malʾākh**").replace("**Sheʾōl**","**Shəʾōl**")
    s=s.replace('Nəvūkhadnèʾttsař','Nəvūkhadnèʾtstsař').replace("*mot tāmūth","*mōth tāmūth").replace("veut dire « YHWH ","veut dire « **YHWH** ")
    return s
if __name__=='__main__':
    L=sys.argv[1]+'/lexique/'; n=0
    for f in sorted(os.listdir(L)):
        if not f.endswith('.md'): continue
        if f.startswith('Shiloh-un-mot'): continue
        t=open(L+f).read(); a,sep,b=t.partition('\n## Formes'); a,s2,c=a.partition('\n## Source')
        u='\n'.join(map(graphie,a.split('\n')))+s2+c+sep+b
        if u!=t: open(L+f,'w').write(u); n+=1
    print(n,'fiches unifiées')
