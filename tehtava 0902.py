class Auto:
    def __init__(self,rekisteritunnus,huippunopeus):
        self.rekisteritunnus = rekisteritunnus
        self.huippunopeus = huippunopeus
        self.nopeus=0
        self.matka=0

    def kiihdytä(self,nopeudenmuutoksen):
        uusi_nopeus = self.nopeus +nopeudenmuutoksen
        if uusi_nopeus > self.huippunopeus:
            self.nopeus =self.huippunopeus
        elif uusi_nopeus < 0:
            self.nopeus=0
        else:
            self.nopeus=uusi_nopeus

Auto1= Auto("ABC-123",142 )
Auto1.kiihdytä(30)
Auto1.kiihdytä(50)
Auto1.kiihdytä(70)

print(f"kiihdytä kolme kerttaa nopeus:{Auto1.nopeus}km/h")

Auto1.kiihdytä(-200)

print(f"hätäjarrutus: {Auto1.nopeus}km/h")

