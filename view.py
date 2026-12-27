import arcade
from PIL import Image, ImageDraw, ImageFont
from model import DOP_STRAAL, FLESJE_STRAAL



class button(arcade.Sprite):
    def __init__(self, breedte:int, hoogte:int,tekst:str, kleurbackgroundbutton:tuple, kleurfrontbutton:tuple):
        super().__init__()
        self.breedte = breedte
        self.hoogte = hoogte
        self.tekst = tekst
        self.kleurbackgroundbutton = kleurbackgroundbutton
        self.kleurfrontbutton = kleurfrontbutton

        kleurfrontbutton2 = (min(255, self.kleurfrontbutton[0] + 20), self.kleurfrontbutton[1],
                             self.kleurfrontbutton[2])
        font = ImageFont.truetype("assets/Regan.ttf", self.hoogte / 2)

        afbeelding = Image.new("RGBA", (breedte, hoogte), (0, 0, 0, 0))

        draw = ImageDraw.Draw(afbeelding)

        # Canvas: 400 x 100 pixels
        draw.rounded_rectangle([(3, 3), (self.breedte - 3, self.hoogte - 3)], radius=20, fill=kleurbackgroundbutton,
                               outline=(0, 0, 0), width=2)
        draw.rounded_rectangle([(7, 7), (self.breedte - 7, self.hoogte - 7)], radius=20, fill=kleurfrontbutton,
                               outline=(0, 0, 0), width=2)
        draw.rounded_rectangle([(12, 12), (self.breedte - 12, self.hoogte - 12)], radius=20, fill=kleurfrontbutton2)
        draw.text((breedte / 2, hoogte / 2), self.tekst, fill=(255, 255, 255), font_color=arcade.color.WHITE, font=font,
                  anchor="mm")

        self.texture = arcade.Texture(afbeelding)

class mat (arcade.Sprite):
    def __init__(self):
        super().__init__()

        afbeelding = Image.new("RGBA", (800, 500), (0, 0, 0, 0))
        draw = ImageDraw.Draw(afbeelding)

        draw.rectangle([(-53, -28), (831, 514)], fill="#ffe95c", outline="#1d1d1b", width=2)
        draw.rectangle([(15, 15), (785, 485)], fill="#000000", outline="#1d1d1b", width=2)
        draw.rounded_rectangle([(16, 200), (85, 300)], radius=10, fill="#ea3434", outline="#dc3a3b", width=4)
        draw.polygon([(60, 15), (15, 60), (15, 15)], fill="#fae964", outline="#fae964", width=5)
        draw.polygon([(60, 485), (15, 440), (15, 485)], fill="#fae964", outline="#fae964", width=5)
        draw.polygon([(740, 15), (785, 60), (785, 15)], fill="#fae964", outline="#fae964", width=5)
        draw.polygon([(740, 485), (785, 440), (785, 485)], fill="#fae964", outline="#fae964", width=5)
        draw.rounded_rectangle([(715, 200), (784, 300)], radius=10, fill="#ea3434", outline="#dc3a3b", width=4)

        self.texture = arcade.Texture(afbeelding)

class dopje(arcade.Sprite):
    def __init__(self):
        super().__init__()
        afbeelding = Image.new("RGBA", (65, 65), (0, 0, 0, 0))
        draw = ImageDraw.Draw(afbeelding)
        draw.circle((32, 32), DOP_STRAAL, fill="white")
        self.color = arcade.color.BLUE
        self.texture = arcade.Texture(afbeelding)

class flesje(arcade.Sprite):
    def __init__(self):
        super().__init__()
        afbeelding = Image.new("RGBA", (65, 65), (0, 0, 0, 0))
        draw = ImageDraw.Draw(afbeelding)
        draw.circle((32, 32), FLESJE_STRAAL, fill="green")
        self.texture = arcade.Texture(afbeelding)

class GameView:

    def __init__(self, model):

        self.model = model
        self.background_color = arcade.color.WHITE

        self.mat = mat()
        self.mat.position = (500, 300)



        self.button1 = button(300, 70, "Start", (128, 128, 128), (139, 0, 0))
        self.button1.position = (500, 300)

        self.buttons = arcade.SpriteList()
        self.buttons.append(self.button1)
        self.dopjes = arcade.SpriteList()

        self.flikker_tijd = 0
        self.flesjes = arcade.SpriteList()

        for i in range(4):
            self.flesje = flesje()
            self.flesjes.append(self.flesje)
            self.flesje.position = (self.model.flesjes[i].flesje_x, self.model.flesjes[i].flesje_y)

        for i in range(len(self.model.dopjes)):
            self.dopje = dopje()
            self.dopjes.append(self.dopje)
            self.dopje.position = (self.model.dopjes[i].dopje_x, self.model.dopjes[i].dopje_y)

    def on_draw(self):

        if self.model.spel_gestart:
            self.teken_spel()


        else:
            self.teken_start_scherm()

    def teken_spel(self):
        """ spel tekenen"""
        arcade.draw_sprite(self.mat)
        self.dopjes.draw()
        self.flesjes.draw()
        self.teken_treklijn()

    def teken_start_scherm(self):
        """ tekenen van het startscherm"""
        self.buttons.draw()

    def startknop_geraakt(self, x, y):
        return self.button1.collides_with_point((x, y))

    def on_update(self, delta_time):

        if self.model.spel_gestart:
            self.flikker_tijd = (self.flikker_tijd + delta_time * 1.2) % 1
            for i, sprite in enumerate(self.dopjes):
                modeldopje = self.model.dopjes[i]
                sprite.position = (modeldopje.dopje_x, modeldopje.dopje_y)
                self.flikker_dopje_aan_beurt(sprite, modeldopje)

    def flikker_dopje_aan_beurt(self, sprite, modeldopje):

        if self.model.is_aan_de_beurt(modeldopje):

            if self.flikker_tijd < 0.5:
                sprite.color = arcade.color.DARK_BLUE

            else:
                sprite.color = arcade.color.BLUE

        else:
            sprite.color = arcade.color.BLUE

    def teken_treklijn(self):
        dopje = self.model.geselecteerd_dopje

        if dopje is not None:
            arcade.draw_line(dopje.dopje_x,dopje.dopje_y,dopje.muis_x,dopje.muis_y,arcade.color.RED,5)
