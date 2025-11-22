import pygame

from actor import WalkDir, DirWalkByAImage, KillImage, CyclePlay


class Fountain(pygame.sprite.Sprite):
    image_width = 54
    image_height = 54
    current_status = "boy"

    def __init__(self, x, y):
        super(Fountain, self).__init__()
        self.current_action = CyclePlay("resources/images/Texture2D/喷泉.png",
                                        self.image_width, self.image_height, True, 3)
        self.pos_x = x
        self.pos_y = y
        self.rect = pygame.Rect(self.pos_x + 23, self.pos_y + 50, 20, 10)

    def draw(self, surface: pygame.Surface, x: int, y: int):
        """
        加未处理窗口移动时
        """
        current_image = self.current_action.get_image()
        surface.blit(current_image, (self.pos_x - x-25, self.pos_y - y-30))
        # print("self.rect:", self.rect)
        # print('self.dir:', self.dir)
