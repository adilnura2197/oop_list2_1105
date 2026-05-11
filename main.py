class Kitob:
    def __init__(self, nom):
        self.nom = nom


class Kutubxona:
    def __init__(self):
        self.kitoblar = []

    def qoshish(self, kitob):
        self.kitoblar.append(kitob.nom)

    def show(self):
        print(self.kitoblar)


k1 = Kitob("Python")
k2 = Kitob("Java")

kutubxona = Kutubxona()
kutubxona.qoshish(k1)
kutubxona.qoshish(k2)
kutubxona.show()
