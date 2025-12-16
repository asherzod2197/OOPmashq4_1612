# 1
class Soat:
    def __init__(self, soat, minut):
        self.soat = soat
        self.minut = minut

    def vaqt_korsat(self):
        return f"{self.soat:02d}:{self.minut:02d}"

    def minut_qosh(self, m):
        self.minut += m
        self.soat += self.minut // 60
        self.minut %= 60
        self.soat %= 24


s1 = Soat(10, 45)

print(s1.vaqt_korsat())
s1.minut_qosh(30)
print(s1.vaqt_korsat())


# 2
class Oyin:
    def __init__(self, jamoa1, jamoa2, hisob):
        self.jamoa1 = jamoa1
        self.jamoa2 = jamoa2
        self.hisob = hisob

    def malumot(self):
        return f"{self.jamoa1} vs {self.jamoa2} — {self.hisob}"


class Stadion:
    def __init__(self):
        self.oyinlar = []

    def oyin_qosh(self, oyin):
        self.oyinlar.append(oyin)

    def oyinlar_royxati(self):
        return [oyin.malumot() for oyin in self.oyinlar]


oyin1 = Oyin("Paxtakor", "Bunyodkor", "2:1")
oyin2 = Oyin("Nasaf", "Navbahor", "1:1")

stadion = Stadion()
stadion.oyin_qosh(oyin1)
stadion.oyin_qosh(oyin2)

print(stadion.oyinlar_royxati())
