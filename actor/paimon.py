import random

import pygame

from actor import WalkDir, DirWalkByAImage, KillImage, PaimonWalkByAImage
from actor.F_button import FButton
from scene.task.kill_wood import culdistance
from utils.text_render import bilt_text


class PWalkDir:
    down = 0
    left = 1
    right = 2
    up = 3


class Paimon(pygame.sprite.Sprite):
    hp = 1000
    name = '主角'
    pos_x = 100
    pos_y = 100
    image_width = 16
    image_height = 27
    current_status = "boy"
    boy_base_action = None
    dir = PWalkDir.down
    kill_times = 0

    def __init__(self, x, y, main_character):
        super(Paimon, self).__init__()
        self.boy_base_action = PaimonWalkByAImage("resources/images/Texture2D/派蒙 #8960.png.",
                                                  self.image_width, self.image_height, True)
        self.current_action = self.boy_base_action
        self.pos_x = main_character.pos_x + 100
        self.pos_y = main_character.pos_y + 100
        self.button_image_index = 0
        self.rect = pygame.Rect(self.pos_x + 23, self.pos_y + 50, 20, 10)
        self.font = pygame.font.Font("resources/font/迷你简粗宋.TTF", 8)

    # 0 下 1 左  2 右 3 上
    def run(self, down_flag, key_list, obstacle_group: pygame.sprite.Group, main_character):
        off_x = 0
        off_y = 0
        if key_list[pygame.K_s]:
            self.dir = PWalkDir.down

        elif key_list[pygame.K_w]:
            self.dir = PWalkDir.up

        elif key_list[pygame.K_a]:
            self.dir = PWalkDir.left

        elif key_list[pygame.K_d]:
            self.dir = PWalkDir.right
        # print(self.dir)

        temp_rect = self.rect
        self.rect = self.rect.move(off_x, off_y)
        self.pos_x = main_character.pos_x + 40
        self.pos_y = main_character.pos_y - 40
        # 0 下 1 左  2 上 3 右

    def draw(self, surface: pygame.Surface, x: int, y: int, down_flag, key_list):
        """
        加未处理窗口移动时
        """
        current_image = self.current_action.get_image(self.dir)
        surface.blit(current_image, (self.pos_x - x, self.pos_y - y))
    def set_pos(self, x, y):
        self.pos_x = x
        self.pos_y = y
        self.rect = pygame.Rect(self.pos_x + 15, self.pos_y + 60, 20, 10)
