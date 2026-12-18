import arcade
from PIL import Image, ImageDraw, ImageFont
from controller import Gamecontroller


class button(arcade.Sprite):
    def __init__(self, breedte:int, hoogte:int,tekst:str, kleurbackgroundbutton:tuple, kleurfrontbutton:tuple):
        super().__init__()
        self.breedte = breedte
        self.hoogte = hoogte
        self.tekst = tekst
        self.kleurbackgroundbutton = kleurbackgroundbutton
        self.kleurfrontbutton = kleurfrontbutton

        kleurfrontbutton2 = (min(255, self.kleurfrontbutton[0] + 20), self.kleurfrontbutton[1], self.kleurfrontbutton[2])
        font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", self.hoogte/2)

        afbeelding = Image.new("RGBA",(breedte, hoogte),(0, 0, 0, 0))

        draw = ImageDraw.Draw(afbeelding)

        # Canvas: 400 x 100 pixels
        draw.rounded_rectangle([(3, 3), (self.breedte-3, self.hoogte -3)], radius=20, fill=kleurbackgroundbutton, outline=(0,0,0), width=2)
        draw.rounded_rectangle([(7, 7), (self.breedte -7, self.hoogte-7)], radius=20, fill=kleurfrontbutton, outline=(0,0,0), width=2)
        draw.rounded_rectangle([(12, 12), (self.breedte -12, self.hoogte-12)], radius=20, fill=kleurfrontbutton2)
        draw.text((breedte/2, hoogte/2), self.tekst, fill=(255,255,255), font_color=arcade.color.WHITE, font=font,anchor="mm")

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

    def on_draw(self):

        self.clear()

        if self.model.spel_gestart:
            self.teken_spel()

        else:
            self.teken_start_scherm()

    def teken_spel(self):
        print("werkt spel gestart")

    def teken_start_scherm(self):
        self.buttons.draw()




    def on_mouse_press(self, x, y, button, modifiers):

        if button == arcade.MOUSE_BUTTON_LEFT:

            if self.button1.collides_with_point((x, y)):
                self.controller.start_spel(self)

