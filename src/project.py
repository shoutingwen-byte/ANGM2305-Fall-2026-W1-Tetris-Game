
from main import App


def initialize_game():
    return App()


def run_game(app):
    app.run()


def quit_game():
    import pygame as pg
    pg.quit()


def main():
    app = initialize_game()
    run_game(app)


if __name__ == '__main__':
    main()
