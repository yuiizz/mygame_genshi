import pygame
from pygame import Color

from actor import WalkDir, DirWalkByAImage, KillImage, CyclePlay


class CrushWood(pygame.sprite.Sprite):
    image_width = 18
    image_height = 32
    current_status = "boy"
    name = '艾琳'

    def __init__(self, x, y):
        super(CrushWood, self).__init__()
        self.current_action = CyclePlay("resources/images/Texture2D/蒙德守卫.png",
                                        self.image_width, self.image_height, True, 1)
        self.pos_x = x
        self.pos_y = y
        self.rect = pygame.Rect(self.pos_x + 23, self.pos_y + 50, 20, 10)

    def draw(self, surface: pygame.Surface, x: int, y: int):
        """
        加未处理窗口移动时
        """
        current_image = self.current_action.get_image()
        surface.blit(current_image, (self.pos_x - x - 10, self.pos_y - y - 10))
        # print("self.rect:", self.rect)
        # print('self.dir:', self.dir)


class Wood(pygame.sprite.Sprite):
    image_width = 18
    image_height = 32
    current_status = "boy"

    def __init__(self, x, y):
        super(Wood, self).__init__()
        self.current_action = CyclePlay("resources/images/Texture2D/路牌.png",
                                        self.image_width, self.image_height, True, 1)
        self.pos_x = x
        self.pos_y = y
        self.rect = pygame.Rect(self.pos_x-5, self.pos_y-5, 20, 10)

    def draw(self, surface: pygame.Surface, x: int, y: int):
        """
        加未处理窗口移动时
        """
        current_image = self.current_action.get_image()
        surface.blit(current_image, (self.pos_x - x - 10, self.pos_y - y - 10))
        # pygame.draw.rect(surface, pygame.Color(255, 255, 0),
        #                  (self.pos_x - x-5  , self.pos_y - y-5,
        #                   20, 10), 1)

        # print("self.rect:", self.rect)
        # print('self.dir:', self.dir)
