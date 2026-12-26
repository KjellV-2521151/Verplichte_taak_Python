
import arcade
from view import GameView
from controller import Gamecontroller
from model import Gamemodel


if __name__ == '__main__':

    model = Gamemodel()
    view = GameView(model)
    controller = Gamecontroller(model, view)



    # Start het programma
    arcade.run()
