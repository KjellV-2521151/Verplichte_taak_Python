class Gamecontroller:
    def __init__(self, model):
        self.model = model
    def start_spel(self):
        self.model.spel_gestart = True

    def start_trekken(self,x,y, dopje):
        self.model.geselecteerd_dopje = dopje
        dopje.lancering_begonnen = True
        dopje.xdopjebegin = x
        dopje.ydopjebegin = y

        dopje.muis_x = x
        dopje.muis_y = y
        print(dopje.muis_x, dopje.muis_y)

    def stop_trekken(self,x,y):
        dopje = self.model.geselecteerd_dopje
        dopje.xdopjeend = x
        dopje.ydopjeend = y

        dopje.lancering_begonnen = False
        dopje.bereken_trekafstand()

        self.model.geselecteerd_dopje = None
        print(dopje.xdopjeend, dopje.ydopjeend )


