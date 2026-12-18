
import arcade
from view import GameView
from controller import Gamecontroller
from model import Gamemodel

def main():

    # Maak het venster
    window = arcade.Window(1000, 600, "Button")

    model = Gamemodel()

    controller = Gamecontroller(model)

    # Maak de view
    view = GameView(model, controller)

    # Toon de view
    window.show_view(view)

    # Start het programma
    arcade.run()


if __name__ == "__main__":
    main()