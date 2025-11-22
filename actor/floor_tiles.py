import pygame

from actor import WalkDir, DirWalkByAImage, KillImage, CyclePlay, FloorTilesPlay


class FloorTiles(pygame.sprite.Sprite):
    image_width = 144
    image_height = 144

    def __init__(self, x, y):
        super(FloorTiles, self).__init__()
        self.current_action = FloorTilesPlay(self.image_width, self.image_height,
                                             True, 1)
        self.pos_x = x
        self.pos_y = y
        self.rect = pygame.Rect(self.pos_x, self.pos_y, 144, 144)
        self.light = False
        self.num = 0

    def draw(self, surface: pygame.Surface, x: int, y: int):
        """
        加未处理窗口移动时
        """
        current_image = self.current_action.get_image(self.light)
        surface.blit(current_image, (self.pos_x - x, self.pos_y - y ))
        # print("self.rect:", self.rect)
        # print('self.dir:', self.dir)

    def run(self, main_character):
        if self.rect.collidepoint(main_character.pos_x+30, main_character.pos_y+50):
            self.light = True
