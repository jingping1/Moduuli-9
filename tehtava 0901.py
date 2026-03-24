class Auto:
    def __init__(self,rekisteritunnus,huippunopeus):
        self.rekisteritunnus = rekisteritunnus
        self.huippunopeus = huippunopeus
        self.nopeus=0
        self.matka=0

Auto1= Auto("ABC-123", huippunopeus='142 km/h')

print(f"nimi:{Auto1.rekisteritunnus} on {Auto1.huippunopeus}.")
