import random

# Tehlikeli eşyaların sabit listesi
YASAKLI_ESYALAR = ["bıçak", "silah", "patlayıcı", "yanıcı madde"]

# Bu fonksiyon rastgele bir eşya döner
# %10 ihtimalle yasaklı eşya, %90 ihtimalle normal eşya
def rastgele_esya():
    if random.random() < 0.1:  # %10 tehlikeli
        return random.choice(YASAKLI_ESYALAR)
    else:
        return random.choice(NORMAL_ESYALAR)

# Normal eşyalar
NORMAL_ESYALAR = ["kitap", "kalem", "giysi", "telefon", "şarj aleti", "kamera", "tablet"]

# Bir eşya yasaklı mı kontrol et
def esya_tehlikeli_mi(esya):
    return esya in YASAKLI_ESYALAR
