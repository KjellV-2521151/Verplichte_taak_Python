import arcade
from pyglet.event import EVENT_HANDLE_STATE

from model import BREEDTE, HOOGTE


class Gamecontroller(arcade.Window):
    def __init__(self, model, view):
        self.model = model
        self.Gameview = view
        super().__init__(BREEDTE, HOOGTE, "Game", pixel_perfect=True, resizable=False)
        arcade.set_background_color(arcade.color.BLACK)

    def on_draw(self):
        self.clear()
        self.Gameview.on_draw()

    def on_update(self, delta_time):
        self.model.update(delta_time)
        self.Gameview.on_update(delta_time)

    def on_mouse_press(self, x, y, button, modifiers):

        if button == arcade.MOUSE_BUTTON_LEFT:

            if not self.model.spel_gestart:
                if self.Gameview.startknop_geraakt(x, y):
                    self.model.start_spel()

            else:
                self.model.selecteer_dopje(x, y)


    def on_mouse_release(self, x, y, button, modifiers):

        if button == arcade.MOUSE_BUTTON_LEFT:
            self.model.laat_los(x, y)

    def on_mouse_drag(self, x, y, dx, dy, buttons, modifiers):
        if self.model.geselecteerd_dopje is not None:
            self.model.geselecteerd_dopje.muis_x = x
            self.model.geselecteerd_dopje.muis_y = y



