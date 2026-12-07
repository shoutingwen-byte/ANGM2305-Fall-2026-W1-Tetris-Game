from settings import *
from tetris import Tetris, Text
import sys
import pathlib

class App:
    def __init__(self):
        pg.init()
        pg.mixer.init()
        pg.mixer.music.load(str(BASE_DIR / 'assets' / 'music' / 'background.mp3'))
        pg.mixer.music.set_volume(0.3)
        pg.mixer.music.play(-1)
        self.line_clear_sound = pg.mixer.Sound(str(BASE_DIR / 'assets' / 'music' / 'line_clear.mp3'))
        self.game_over_sound = pg.mixer.Sound(str(BASE_DIR / 'assets' / 'music' / 'game_over.mp3'))
        self.line_clear_sound.set_volume(0.6)
        self.game_over_sound.set_volume(0.7)
        pg.display.set_caption('Tetris')
        display_info = pg.display.Info()
        scale = min((display_info.current_w - 80) / WIN_W, (display_info.current_h - 180) / WIN_H)
        window_size = (int(WIN_W * scale), int(WIN_H * scale))
        self.screen = pg.Surface(WIN_RES)
        self.window = pg.display.set_mode(window_size, pg.RESIZABLE)
        self.clock = pg.time.Clock()
        self.move_delay = 150
        self.move_interval = 50
        self.move_timer = 0
        self.last_direction = None
        self.set_timer()
        self.images = self.load_images()
        self.tetris = Tetris(self)
        self.text = Text(self)


    def load_images(self):
        files = [item for item in pathlib.Path(SPRIE_DIR_PATH).rglob('*.png') if item.is_file()]
        images = [pg.image.load(file).convert_alpha() for file in files]
        images = [pg.transform.scale(image, (TILE_SIZE, TILE_SIZE)) for image in images]
        return images
    
    def set_timer(self):
        self.user_event = pg.USEREVENT + 0
        self.fast_user_event = pg.USEREVENT + 1
        self.anim_trigger = False
        self.fast_anim_trigger = False
        pg.time.set_timer(self.user_event, ANIM_TIME_INTERVAL)
        pg.time.set_timer(self.fast_user_event, FAST_ANIM_TIME_INTERVAL)

    def update(self):
        self.tetris.update()
        self.clock.tick(FPS)

    def draw(self):
        self.screen.fill(color=BG_COLOR)
        self.screen.fill(color=FIELD_COLOR, rect=(0, 0, *FIELD_RES))

        self.tetris.draw()
        self.text.draw()

        window_surface = pg.display.get_surface()
        scaled_surface = pg.transform.smoothscale(self.screen, window_surface.get_size())

        window_surface.blit(scaled_surface, (0, 0))
        pg.display.flip()

    def check_events(self):
        self.anim_trigger = False
        self.fast_anim_trigger = False

        for event in pg.event.get():
            if event.type == pg.QUIT or (event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE):
                pg.quit()
                sys.exit()
            elif event.type == pg.KEYDOWN:
                self.tetris.control(pressed_key=event.key)
            elif event.type == self.user_event:
                self.anim_trigger = True
            elif event.type == self.fast_user_event:
                self.fast_anim_trigger = True

        keys = pg.key.get_pressed()

        if not self.tetris.game_over:
            direction = None

            if keys[pg.K_LEFT]:
                direction = 'left'
            elif keys[pg.K_RIGHT]:
                direction = 'right'

            if direction:
                now = pg.time.get_ticks()

                if direction != self.last_direction:
                    self.tetris.tetromino.move(direction=direction)
                    self.last_direction = direction
                    self.move_timer = now + self.move_delay

                elif now >= self.move_timer:
                    self.tetris.tetromino.move(direction=direction)
                    self.move_timer = now + self.move_interval
            else:
                self.last_direction = None

            self.tetris.speed_up = keys[pg.K_DOWN]

    def run(self):
        while True:
            self.check_events()
            self.update()
            self.draw()


if __name__ == '__main__':
    app = App()
    app.run()
