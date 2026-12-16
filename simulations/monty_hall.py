import random

kazanc = 0
kayıp = 0

for i in range(10000):

    kapilar = [1,2,3]
    araba = random.randint(1,3)
    kapilar.remove(araba)
    secim = random.randint(1,3)
    ilksecim = secim

    try:
        kapilar.remove(secim)
    except:
        pass

    kesinkeci = kapilar[random.randint(0,len(kapilar)-1)]

    kapilar = [1,2,3]
    kapilar.remove(kesinkeci)

    if secim == kapilar[0]:
        secim = kapilar[1]
    else:
        secim = kapilar[0]

    if secim == araba:
        kazanc += 1

    else:
        kayıp += 1

    print(f'"İlk Seçim: " + {ilksecim} " Son Seçim: " {secim} + " Araba: " {araba}')



print("Kazanma oranı: ", (kazanc/(kazanc + kayıp)*100))