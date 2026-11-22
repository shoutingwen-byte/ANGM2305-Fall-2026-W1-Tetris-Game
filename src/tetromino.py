from settings import *
import random

class Block(pg.sprite.Sprite):
    def _init_(self, tetromino, pos):
        self.tetromino = tetromino
        self.pos = vec(pos) + INIT_POS_OFFSET
        self.next_pos = vec(pos) + NEXT_POS_OFFSET
        self.alive = True

        super()._init_(tetromino.tetris.sprite_group)
        self.image = tetromino.image
        self. rect = self.image.get_rect()
        