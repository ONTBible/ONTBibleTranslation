"""Derniers défauts : le roi Méshaʿ, la note d'ʿĂzāʾzél. corrections-3.py <coffre>"""
import sys
L=sys.argv[1]+'/lexique/'
for f,a,b in (('Nevo','Méshāʿ','Méshaʿ'),('Yisraʾel','Méshāʿ','Méshaʿ'),('ʿAzaʾzel',"Dérivé du témoin, non tapé : l'hébreu que le corpus lui apparie, retrouvé à *Lévitique* 16:8.","On lit ce nom en *Lévitique* 16:8.")):
    p=L+f+'.md'; s=open(p).read(); n=s.count(a); open(p,'w').write(s.replace(a,b)); print(f,n)
