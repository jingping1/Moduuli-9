class Auto:
    def __init__(self,rekisteritunnus,huippunopeus):
        self.rekisteritunnus = rekisteritunnus
        self.huippunopeus = huippunopeus
        self.nopeus=0
        self.matka=0

    def kiihdyta(self,nopeudenmuutoksen):
        uusi_nopeus = self.nopeus +nopeudenmuutoksen
        if uusi_nopeus > self.huippunopeus:
            self.nopeus =self.huippunopeus
        elif uusi_nopeus < 0:
            self.nopeus=0
        else:
            self.nopeus=uusi_nopeus

    def kulje(self,tuntimaara):
        self.matka=self.matka + self.nopeus*tuntimaara
Auto1= Auto("ABC-123",142 )

Auto1.kiihdyta(30)
Auto1.kiihdyta(50)
Auto1.kiihdyta(70)
print(f"kiihdyta kolme kerttaa nopeus:{Auto1.nopeus}km/h")

Auto1.kulje(1.5)
print(f"uusi matka: {Auto1.matka} km")

Auto1.kiihdyta(-200)
print(f"hätäjarrutus: {Auto1.nopeus}km/h")

