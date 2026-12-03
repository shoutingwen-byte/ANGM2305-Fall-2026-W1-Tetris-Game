from main import App
import pygame as pg


def initialize_game():
    return App()


def run_game(app):
    app.run()


def quit_game():
    pg.quit()


def main():
    app = initialize_game()

    try:
        run_game(app)
    finally:
        quit_game()


if __name__ == '__main__':
    main()