import pygame

from actor import WalkDir, DirWalkByAImage, KillImage, CyclePlay, CyclePlayButton


class FButton(pygame.sprite.Sprite):
    image_width = 18*2*0.7
    image_height = 24*2*0.7

    def __init__(self, x, y, image_index):
        super(FButton, self).__init__()
        self.is_loop = True
        self.pos_x = x
        self.pos_y = y
        self.current_action = CyclePlayButton("resources/images/Texture2D/按键-F.png",
                                        self.image_width, self.image_height, True, 4,image_index)

    def draw(self, surface: pygame.Surface, x: int, y: int):
        """
        加未处理窗口移动时
        """
        current_image = self.current_action.get_image()
        surface.blit(current_image, (self.pos_x - x, self.pos_y - y))

    def change_loop(self):
        self.is_loop = False
