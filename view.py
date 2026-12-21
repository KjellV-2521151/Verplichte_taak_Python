import arcade
from PIL import Image, ImageDraw, ImageFont
from model import Gamemodel
from math import sqrt



class button(arcade.Sprite):
    def __init__(self, breedte:int, hoogte:int,tekst:str, kleurbackgroundbutton:tuple, kleurfrontbutton:tuple):
        super().__init__()
        model = Gamemodel()
        self.breedte = breedte
        self.hoogte = hoogte
        self.tekst = tekst
        self.kleurbackgroundbutton = kleurbackgroundbutton
        self.kleurfrontbutton = kleurfrontbutton

        kleurfrontbutton2 = (min(255, self.kleurfrontbutton[0] + 20), self.kleurfrontbutton[1], self.kleurfrontbutton[2])
        font = ImageFont.truetype("assets/Regan.ttf", self.hoogte/2)

        afbeelding = Image.new("RGBA",(breedte, hoogte),(0, 0, 0, 0))

        draw = ImageDraw.Draw(afbeelding)

        # Canvas: 400 x 100 pixels
        draw.rounded_rectangle([(3, 3), (self.breedte-3, self.hoogte -3)], radius=20, fill=kleurbackgroundbutton, outline=(0,0,0), width=2)
        draw.rounded_rectangle([(7, 7), (self.breedte -7, self.hoogte-7)], radius=20, fill=kleurfrontbutton, outline=(0,0,0), width=2)
        draw.rounded_rectangle([(12, 12), (self.breedte -12, self.hoogte-12)], radius=20, fill=kleurfrontbutton2)
        draw.text((breedte/2, hoogte/2), self.tekst, fill=(255,255,255), font_color=arcade.color.WHITE, font=font,anchor="mm")

        self.texture = arcade.Texture(afbeelding)


class dopje(arcade.Sprite):
    def __init__(self, kleur):
        super().__init__()
        afbeelding = Image.new("RGBA", (65,65), (0,0,0,0))
        draw = ImageDraw.Draw(afbeelding)
        draw.circle((32,32),30, fill = "white")
        self.color = arcade.color.BLUE
        self.texture = arcade.Texture(afbeelding)



class GameView(arcade.View):

    def __init__(self, model, controller):
        super().__init__()

        self.controller = controller
        self.model = model
        self.background_color = arcade.color.WHITE

        self.button1 = button(300,70,"Start",(128,128,128), (139,0,0))
        self.button1.position = (500, 300)

        self.buttons = arcade.SpriteList()
        self.buttons.append(self.button1)
        self.dopjes = arcade.SpriteList()

        self.flikker_tijd = 0

        for i in range(len(self.model.dopjes)):
            self.dopje = dopje("blue")
            self.dopjes.append(self.dopje)
            self.dopje.position = (self.model.dopjes[i].dopje_x,self.model.dopjes[i].dopje_y)

    def on_draw(self):

        self.clear()

        if self.model.spel_gestart:
            self.teken_spel()

        else:
            self.teken_start_scherm()

    def teken_spel(self):
        """ spel tekenen"""
        self.clear()
        self.dopjes.draw()




    def teken_start_scherm(self):
        """ tekenen van het startscherm"""
        self.buttons.draw()




    def on_mouse_press(self, x, y, button, modifiers):

        if button == arcade.MOUSE_BUTTON_LEFT:

            if not self.model.spel_gestart:
                if self.button1.collides_with_point((x, y)):
                    self.controller.start_spel()

            for i, sprite in enumerate(self.dopjes):
                afstand = sqrt((sprite.center_x - x) ** 2 + (sprite.center_y - y) ** 2)
                if afstand <= 30 and self.model.dopjes[i].aan_de_beurt:
                    self.model.dopjes[i].lancering_begonnen = True
                    self.controller.start_trekken(x, y, self.model.dopjes[i])


    def on_mouse_release(self, x, y, button, modifiers):

        if button == arcade.MOUSE_BUTTON_LEFT:
            dopje = self.model.geselecteerd_dopje

            if dopje is not None and dopje.lancering_begonnen:
                self.controller.stop_trekken(x,y)
                self.model.beurtregeling()

    def on_update(self, delta_time):

        if self.model.spel_gestart:
            for i, sprite in enumerate(self.dopjes):
                modeldopje = self.model.dopjes[i]
                modeldopje.update()
                sprite.position = (modeldopje.dopje_x,modeldopje.dopje_y)
                self.flikker_tijd += delta_time*0.3
                self.flikker_dopje_aan_beurt(sprite, modeldopje)

    def flikker_dopje_aan_beurt(self, sprite, modeldopje):

        if modeldopje.aan_de_beurt:

            if self.flikker_tijd % 1 < 0.5:
                sprite.color = arcade.color.DARK_BLUE

            else:
                sprite.color = arcade.color.BLUE

        else:
            sprite.color = arcade.color.BLUE

