from asyncio import DefaultEventLoopPolicy
import string
m=string.punctuation #kirjavahemärgid !
t=["a", "e", "i", "o", "u", "õ", "ä", "ö", "ü"]
k= [ "b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p", "q", "r", "s", "š", "z", "ž", "t", "v", "w","x", "y"]
täis_arv=0
kaas_arv=0
märkude_arv=0
sõne=input("Siseta sõna või lause:").lower() #küsi sõne="PyThon" -> sõna.lower()="python"
for täht in sõne:
    if täht in sõne:
        if täht in t:
    elif täht in k:
        kaas_arv+=1
    elif täht in m or täht==" ":
        märkude_arv+=1
print(f"Sõne/Lauses on {täis_arv} täishääälikut")
print(f"{kaas_arv} kaashäälikut ja")
print(f"{märkude_arv}märki (sh tühikud).")

#2
nimelist = []
for i in range(5):
    nimi=input("Sisesta nimi:").capitalize() #capitalize muudab nime esitähe suureks
    nimelist.append(nimi)
print(f"Alguses list on {nimelist}")
#1. variant
for i in range(5):
    print(f"{nimelist[i]}")
#2. variant
for nimi in nimelist:
    print(f"{nimi}")
nimelist.sort()
print(f"Sorteeritud list on {nimelist}")
print(f"Viimane sisestatud {nimi}")
soov=input("Kas sa tahad nimesid muuda").lower()
if soov=="jah":
    vana_nimi=input("Siseta vana nimi: ").capitalize()
    uus_nimi=input("Siseta uus nimi: ").capitalize()
    if vana_nimi in nimelist:
        ind=nimelist.index(vana_nimi)
        nimelist[ind]=uus_nimi
print(f"Uus nimelist on {nimelist}")

mitu=0
ühekodselt_nimed=[]
for nime in nimelist:
    mitu=nimelist.count(nime)
    ühekordselt_nimed.append(nime)
    for i in range(mitu):
        nimelist.remove(nime)
    print(nimelist)
    print(ühekordselt_nimed)

print(f"Nimelist ilma kordusteta on {ühekodselt_nimed}")

unikalsed_nimed=list(set(nimelist)) #set eemaldab automaatselt korduvad nimed

#2.3
vanused = []
mitu = randint(5,15)
for i in range(mitu):
    vanus=randint(1,100)
    vanused.append(vanus)
print(f"Vanused: {vanused}")

#3
import random


andmed = [random.randint(5, 50) for _ in range(mitu)]

print("Tärnide lintdiagramm:")
for arv in andmed:
    print(f"{arv:2}: {'*' * arv}")








