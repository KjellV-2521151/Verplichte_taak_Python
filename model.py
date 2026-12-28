from math import sqrt

BREEDTE = 1200
HOOGTE = 600
DOP_STRAAL = 15
FLESJE_STRAAL = 20
VOLGORDES = [[0, 2, 1, 3], [2, 0, 3, 1], [1,3,0,2],[3,1,2,0]]

class Gamemodel:
    def __init__(self):
        self.spel_gestart = False
        self.dopjes = [Dopjesmodel(135,90), Dopjesmodel(135,510), Dopjesmodel(1065,510), Dopjesmodel(1065,90)]
        self.flesjes = [Flesje(165, 260), Flesje(165, 340), Flesje(1035, 260), Flesje(1035, 340)]
        self.geselecteerd_dopje = None
        self.beurt = 0
        self.volgorde = VOLGORDES[0]
        self.wacht_op_stilstand = False
        self.ronde = 1
        self.aantal_geschoten = 0


    def start_spel(self):
        self.spel_gestart = True

    def update(self, delta_time):
        if self.spel_gestart:
            for dopje in self.dopjes:
                dopje.update(delta_time)
            self.CheckBotsingen()
            if self.wacht_op_stilstand and self.alle_dopjes_stil():
                self.wacht_op_stilstand = False
                if self.aantal_geschoten == len(self.dopjes):
                    self.einde_ronde()
                else:
                    self.beurtregeling()
    def einde_ronde(self):
        self.ronde += 1
        self.volgorde = VOLGORDES[(self.ronde - 1) % len(VOLGORDES)]
        self.aantal_geschoten = 0
        self.beurt = 0
        for dopje in self.dopjes:
            dopje.terug_naar_start()
    def alle_dopjes_stil(self):
        for dopje in self.dopjes:
            if not dopje.staat_stil():
                return False
        return True

    def selecteer_dopje(self, x, y):
        if not self.wacht_op_stilstand:
            for dopje in self.dopjes:
                afstand = sqrt((dopje.dopje_x - x) ** 2 + (dopje.dopje_y - y) ** 2)

                if afstand <= DOP_STRAAL and self.is_aan_de_beurt(dopje):
                    self.start_trekken(x, y, dopje)

    def start_trekken(self,x,y, dopje):
        self.geselecteerd_dopje = dopje
        dopje.lancering_begonnen = True
        dopje.xdopjebegin = x
        dopje.ydopjebegin = y

        dopje.muis_x = x
        dopje.muis_y = y

    def stop_trekken(self,x,y):
        dopje = self.geselecteerd_dopje
        dopje.xdopjeend = x
        dopje.ydopjeend = y

        dopje.lancering_begonnen = False
        dopje.bereken_trekafstand()

        self.geselecteerd_dopje = None

    def laat_los(self, x, y):
        if self.geselecteerd_dopje is not None:
            self.stop_trekken(x, y)
            self.wacht_op_stilstand = True
            self.aantal_geschoten += 1

    def is_aan_de_beurt(self, dopje):
        return dopje is self.dopjes[self.volgorde[self.beurt]]

    def beurtregeling(self):
        self.beurt += 1
        if self.beurt == len(self.dopjes):
            self.beurt = 0

    def sleep(self, x, y):
        if self.geselecteerd_dopje is not None:
            self.geselecteerd_dopje.muis_x = x
            self.geselecteerd_dopje.muis_y = y

    def CheckBotsingen(self):
        for i in range(len(self.dopjes)):
            for j in range(i+1, len(self.dopjes)):
                dopje1 = self.dopjes[i]
                dopje2 = self.dopjes[j]
                afstand = sqrt((dopje1.dopje_x - dopje2.dopje_x) ** 2 + (dopje1.dopje_y - dopje2.dopje_y) ** 2)
                if afstand <= 2*DOP_STRAAL:
                    if afstand > 0:
                        overlapping = 2 * DOP_STRAAL - afstand

                        dopje1.dopje_x -= (dopje2.dopje_x - dopje1.dopje_x) / afstand * overlapping / 2
                        dopje1.dopje_y -= (dopje2.dopje_y - dopje1.dopje_y) / afstand * overlapping / 2

                    if dopje1.snelheid_x == 0 and dopje1.snelheid_y == 0:
                        dopje1.snelheid_x = dopje2.snelheid_x/1.5
                        dopje1.snelheid_y = dopje2.snelheid_y/1.5

                    else:
                        dopje2.snelheid_x = dopje1.snelheid_x/1.5
                        dopje2.snelheid_y = dopje1.snelheid_y/1.5

        for i in range(len(self.flesjes)):
            for j in range(len(self.dopjes)):
                flesje = self.flesjes[i]
                dopje = self.dopjes[j]
                afstand = sqrt((flesje.flesje_x - dopje.dopje_x) ** 2 + (flesje.flesje_y - dopje.dopje_y) ** 2)
                if afstand <= DOP_STRAAL+FLESJE_STRAAL:
                    if afstand > 0:
                        overlapping =  DOP_STRAAL+FLESJE_STRAAL - afstand

                        dopje.dopje_x -= (flesje.flesje_x - dopje.dopje_x) / afstand * overlapping / 2
                        dopje.dopje_y -= (flesje.flesje_y - dopje.dopje_y) / afstand * overlapping / 2
                        dopje.snelheid_x = -dopje.snelheid_x
                        dopje.snelheid_y = -dopje.snelheid_y


class Dopjesmodel:
    def __init__(self,x,y):
        self.lancering_begonnen = False

        self.start_x = x
        self.start_y = y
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

        self.wrijving = 0.95
    def terug_naar_start(self):
        self.dopje_x = self.start_x
        self.dopje_y = self.start_y


    def bereken_trekafstand(self):
        self.snelheid_x = self.xdopjebegin - self.xdopjeend
        self.snelheid_y = self.ydopjebegin - self.ydopjeend
        self.afstand = sqrt((self.snelheid_x)**2 + (self.snelheid_y)**2)

    def staat_stil(self):
        return self.snelheid_x == 0 and self.snelheid_y ==0

    def update(self, delta_time):
        self.dopje_x += self.snelheid_x * 12*delta_time
        self.dopje_y += self.snelheid_y * 12*delta_time

        self.snelheid_x *= self.wrijving ** (delta_time *60)
        self.snelheid_y *= self.wrijving ** (delta_time *60)

        if abs(self.snelheid_x) < 0.5:
            self.snelheid_x = 0

        if abs(self.snelheid_y) < 0.5:
            self.snelheid_y = 0

        if self.dopje_x <= DOP_STRAAL or self.dopje_x >= BREEDTE-DOP_STRAAL:
            self.snelheid_x = -self.snelheid_x
        if self.dopje_y <= DOP_STRAAL or self.dopje_y >= HOOGTE-DOP_STRAAL:
            self.snelheid_y = -self.snelheid_y



class Flesje:
    def __init__(self, x, y):
        self.flesje_x = x
        self.flesje_y = y
