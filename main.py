# 1-topshiriq
# kiyimlar = ["Ko'ylak", "Shim", "Kurtka", "Futbolka", "Kostyum"]
# kiyimlar.sort()
# print(kiyimlar)

# 2-topshiriq
# balanslar = [2500, 12000, 850, 43000, 15000]
# balanslar.sort()
# print(balanslar)

# 3-topshiriq
# yuklar = [54, 12, 89, 23, 45]
# saralangan_yuklar = sorted(yuklar)
# print("Saralangan nusxasi:", saralangan_yuklar)
# print("Original tartib:", yuklar)

# 4-topshiriq
# narxlar = [15000, 22000, 48000, 9500, 31000]
# print(max(narxlar))

# 5-topshiriq
# chiptalar = [450, 380, 520, 290, 410]
# print(min(chiptalar))

# 6-topshiriq
# tushumlar = [45,120, 30, 85, 210, 65]
# print(sum(tushumlar))

# 7-topshiriq
# bemorlar = ["Aliyev", "Valiyev", "Karimov", "Umarova", "Nazarov"]
# print(len(bemorlar))

# 8-topshiriq
# talabalar = ["Anvar", "Sardor", "Dilnoza", "Jasur", "Malika"]
# print(talabalar[0:3])

# 9-topshiriq
# sportchilar = ["Olim", "Bobur", "Rustam", "Hikmat", "Zafar"]
# print(sportchilar[2:])

# 10-topshiriq
# shaxsiy_malumotlar = ("AA1234567", 2009, "Erkak")
# print(shaxsiy_malumotlar)

# 11-topshiriq
# hafta = ("Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma")
# hafta.append("Shanba")
# print(hafta) # print qilganimizda bizda AttributeError chiqadi, chunki tuple shaklidagi ro'yxatda append() metodi ishlamaydi

# 12-topshiriq
# kodlar = (101, 102, 103, 104)
# kodlar.remove(102)
# print(kodlar) # print qilganimizda bizda AttributeError chiqdi

# 13-topshiriq
# bekatlar = ("Markaz", "Chilonzor", "Paxtakor", "Beruniy")
# print(bekatlar[0])

# 14-topshiriq
# oila_azolari = ("Ota", "Ona", "Singil", "Aka",)
# print(len(oila_azolari))

# 15-topshiriq
# eksponatlar = ("Qilich", "Qalqon", "Dubalg'a")
# eksponatlar = list (eksponatlar)
# eksponatlar.append("Xanjar")
# eksponatlar = tuple (eksponatlar)
# print(eksponatlar)

# 16-topshiriq
#avtolar=["Cobalt","Malibu","Spark"]
#avtolar.appended("Gentra")
#avtolar= tuple (avtolar)
#print(avtolar)

#17-topshiriq
# taomlar = ("Palov", "Manti", "Shashlik", "Somsa")
# taomlar = list (taomlar)
# taomlar.remove("Manti")
# taomlar = tuple (taomlar)
# print(taomlar)

#18-topshiriq
# mevalar = ["Olma", "Anor"]
# mevalar = tuple(mevalar)
# mevalar.append("Banan")
# list ro'yxati tuplega o'tqazilgan va keyin append() metodi bilan "Banan" qo'shilgan,
# ammo tuple shaklidagi ro'yxatda append() metodi yo'q, ishlamaydi

#19-topshiriq
#baholar=(5,4,3)
#baholar[0]=2
#tuple turidagi ro'yxat o'zgarmasdir, uni indeks bo'yicha qaytib yozib bo'lmaydi

#20-topshiriq
#boylar=[165,172,158,180,169,160]
#print(max(boylar)-min(boylar))