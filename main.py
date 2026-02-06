# 11
class Oquvchi:
    def __init__(self, ism, yosh, fanlar):
        self.ism = ism
        self.yosh = yosh
        self.fanlar = fanlar

    def fan_qosh(self, fan):
        self.fanlar.append(fan)

    def malumot(self):
        return self.ism, self.yosh, self.fanlar


# 12
class Telefon:
    def __init__(self, brend, model, batareya):
        self.brend = brend
        self.model = model
        self.batareya = batareya

    def batareya_korsat(self):
        return self.batareya

    def zaryadla(self, foiz):
        self.batareya = min(100, self.batareya + foiz)


# 13
class Taom:
    def __init__(self, nom, narx):
        self.nom = nom
        self.narx = narx

class Restoran:
    def __init__(self):
        self.taomlar = []

    def taom_qosh(self, taom):
        self.taomlar.append(taom)

    def umumiy_narx(self):
        return sum(t.narx for t in self.taomlar)


# 14
class Kompyuter:
    def __init__(self, model, ram, disk_hajmi):
        self.model = model
        self.ram = ram
        self.disk_hajmi = disk_hajmi

    def malumot(self):
        return self.model, self.ram, self.disk_hajmi

    def ram_yangila(self, yangi_ram):
        self.ram = yangi_ram


# 15
class Tortburchak:
    def __init__(self, uzunlik, kenglik):
        self.uzunlik = uzunlik
        self.kenglik = kenglik

    def yuza(self):
        return self.uzunlik * self.kenglik

    def perimetr(self):
        return 2 * (self.uzunlik + self.kenglik)
