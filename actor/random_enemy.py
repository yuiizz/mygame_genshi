import pygame

from actor import WalkDir, DirWalkByAImage, EnemyWalkDir, EnemyDirWalkByAImage
from actor.main_character import MainCharacter


class RandomEnemy(pygame.sprite.Sprite):
    def __init__(self, x, y, image_path: str):
        super(RandomEnemy, self).__init__()
        self.kill_base_action = EnemyDirWalkByAImage(image_path,
                                                     self.image_width, self.image_height, True)
        self.current_action = self.kill_base_action
        self.pos_x = x
        self.pos_y = y
        self.rect = pygame.Rect(self.pos_x + 15, self.pos_y, 50, 50)