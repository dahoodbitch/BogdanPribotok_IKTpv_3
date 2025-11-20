import random

p = random.randint(2,10)
print(f"Sõprade arv: {p}")

pitsa_hind = 12.90
hind_jootrahaga = 1.1 * pitsa_hind
maksumus = hind_jootrahaga / p
print(f"Iga sõber peab maksma: {maksumus:.2f} eurot")
print(f"iga sõber maksab: {round(maksumus,2)} eurot")

while True:
    try:
        a = int(input("siseta kolmnurga a külje pikkus: "))
        break
    except:
        print("Viga! Palun sisesta täisarv")

while True:
    try:
        b = int(input("siseta kolmnurga b külje pikkus: "))
        break
    except:
        print("Viga! Palun sisesta täisarv")

while True:
    try:
        c = int(input("siseta kolmnurga c külje pikkus: "))
        break
    except:
        print("Viga! Palun sisesta täisarv")

print("Arvutamine...")
if a > 0 and b > 0 and c > 0:
    print("Kõik küljed on positiivsed.")
    print("Kontrollime, kas nad on ühe kolmnurga küljed?")

    if a + b > c and a + c > b and b + c > a:
        print("Jah, need on ühe kolmnurga küljed.")
        P = a + b + c
        print(f"Kolmnurga ümbermõõt on: {P}")
    else:
        print("Ei, sellist kolmnurka ei saa olemas olla.")
else:
    print("Kõik küljed peavad olema positiivsed.")
print("Lõpp")

# --- 15 arvu kontroll esimene variant ---
t_arvud = 0
for i in range(15):
    arv = input("Siseta arv: ")
    try:
        int_arv = int(arv)
        print(f"{arv} on täisarv.")
        t_arvud += 1
    except ValueError:
        print(f"{arv} ei ole täisarv.")
print(f"Sisetatud {t_arvud} täisarvu.")

# --- 15 arvu kontroll teine variant ---
t_arvud = 0
count = 0
while True:
    arv = input("Siseta arv: ")
    try:
        int_arv = int(arv)
        print(f"{arv} on täisarv.")
        t_arvud += 1
    except ValueError:
        print(f"{arv} ei ole täisarv.")

    count += 1
    if count == 15:
        break
print(f"Sisetatud {t_arvud} täisarvu.")

# --- 15 arvu kontroll kolmas variant ---
t_arvud = 0
count = 0
while count < 15:
    arv = input("Siseta arv: ")
    try:
        int_arv = int(arv)
        print(f"{arv} on täisarv.")
        t_arvud += 1
    except ValueError:
        print(f"{arv} ei ole täisarv.")
    count += 1
print(f"Sisetatud {t_arvud} täisarvu.")

# --- naturaalarv + summa ---
while True:
    try:
        a = int(input("Siseta arv: "))
        if a > 0:
            print("Arv on naturaalne")
            break
        else:
            print("Arv ei ole naturaalne")
    except ValueError:
        print("Arv ei ole naturaalne")

summa = 0
for i in range(1, a + 1):
    summa += i
print(f"Summa on {summa}")







    
    


