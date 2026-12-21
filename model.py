from math import sqrt


class Gamemodel:
    def __init__(self):
        self.spel_gestart = False
        self.dopjes = [Dopjesmodel(200,200), Dopjesmodel(400,200), Dopjesmodel(600,200), Dopjesmodel(800,200)]
        self.geselecteerd_dopje = None
        self.beurt = 0
        self.dopjes[0].aan_de_beurt = True

    def beurtregeling(self):

        self.dopjes[self.beurt].aan_de_beurt = False

        self.beurt += 1
        if self.beurt == len(self.dopjes):
            self.beurt = 0

        self.dopjes[self.beurt].aan_de_beurt = True
        print(self.beurt)





class Dopjesmodel:
    def __init__(self,x,y):
        self.lancering_begonnen = False

        self.xdopjebegin = 0
        self.ydopjebegin = 0
        self.xdopjeend = 0
        self.ydopjeend = 0

        self.dopje_x = x
        self.dopje_y = y

        self.snelheid_x = 0
        self.snelheid_y = 0
        self.afstand = 0

        self.muis_x = 0
        self.muis_y = 0

        self.aan_de_beurt = False

    def bereken_trekafstand(self):
        self.snelheid_x = self.xdopjebegin - self.xdopjeend
        self.snelheid_y = self.ydopjebegin - self.ydopjeend
        self.afstand = sqrt((self.snelheid_x)**2 + (self.snelheid_y)**2)

    def update(self):
        self.dopje_x += self.snelheid_x * 0.1
        self.dopje_y += self.snelheid_y * 0.1

        self.snelheid_x *= 0.98
        self.snelheid_y *= 0.98

        if abs(self.snelheid_x) < 0.5:
            self.snelheid_x = 0

        if abs(self.snelheid_y) < 0:
            self.snelheid_y = 0

        if self.dopje_x <= 30 or self.dopje_x >= 970:
            self.snelheid_x = -self.snelheid_x
        if self.dopje_y <= 30 or self.dopje_y >= 570:
            self.snelheid_y = -self.snelheid_y







