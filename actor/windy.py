import math
import random
import time

import pygame

from actor import WalkDir, DirWalkByAImage, KillImage, CyclePlay
from actor.F_button import FButton
from scene.task.kill_wood import culdistance
from utils.text_render import bilt_text


def text():
    text_list = []
    text_name_list = []
    text_name_list.append("温迪")
    text_list.append("你好，我是风神巴巴托斯，其实我一直在守护蒙德")
    text_name_list.append("温迪")
    text_list.append("我的神器——天空之琴被夺走了，无法施展神力。")
    text_name_list.append("温迪")
    text_list.append("现在只需要你转账给我50000摩拉，就可以解封神器，助我重新取回神力。")
    text_name_list.append("温迪")
    text_list.append("事成之后我封你为西风骑士团总教头，率领十万西风骑士。")
    text_name_list.append("派蒙")
    text_list.append("你刚刚说，有埋藏着神器？！。")
    text_name_list.append("荧")
    text_list.append("“警察叔叔吗，我要通报，对，是个自称巴巴托斯的。。。。”")
    text_name_list.append("温迪")
    text_list.append("有内鬼，交易取消。")
    text_name_list.append("派蒙")
    text_list.append("诶！他一下就不见了，难道他真是风神吗")
    text_name_list.append("任务")
    text_list.append("寻找天空之琴")
    return text_list, text_name_list


class Windy(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super(Windy, self).__init__()
        self.image = pygame.image.load('resources/images/Texture2D/温迪.png')
        self.dialog_image = pygame.image.load('resources/images/Texture2D/对话框_1.png')
        self.paimon_image = pygame.image.load('resources/images/Texture2D/派蒙立绘.png')
        self.ying_image = pygame.image.load('resources/images/Texture2D/Yin 立绘1.png')
        self.xiao_image = pygame.image.load('resources/images/Texture2D/魈立绘_特殊.png')
        self.windy_image = pygame.image.load('resources/images/Texture2D/温迪立绘.png')
        self.disappear_image = CyclePlay('resources/images/Texture2D/飓风特效.png',
                                 124, 82, True, 7)
        self.cycle_times = 0
        self.pos_x = x - 100
        self.pos_y = y - 500
        self.rect = pygame.Rect(self.pos_x + 23, self.pos_y + 50, 20, 10)
        self.font = pygame.font.Font("resources/font/迷你简粗宋.TTF", 20)
        self.dilog = False
        self.current_id = 0
        self.Button_image_index = 0
        self.text_list, self.text_name_list = text()
        self.finished = False
        self.is_image = True

    # 0 下 1 左  2 右 3 上
    def run(self, down_flag, key_list, obstacle_group: pygame.sprite.Group, main_character):
        # print(self.current_id)
        if down_flag and self.dilog:
            self.next_text()
        if (self.pos_x - main_character.pos_x) ** 2 + (self.pos_y - main_character.pos_y) ** 2 < 10000:
            if down_flag and key_list[pygame.K_f]:
                self.dilog = True

    def draw(self, surface: pygame.Surface, x: int, y: int, down_flag, key_list, main_character):
        if self.is_image:
            if (self.pos_x - main_character.pos_x) ** 2 + (self.pos_y - main_character.pos_y) ** 2 < 10000:
                f_button = FButton(self.pos_x+40, self.pos_y+20, self.Button_image_index)
                # print("f_button.is_loop", f_button.is_loop)
                # print("image_index:",self.Button_image_index)
                if f_button.is_loop:
                    f_button.draw(surface, x, y)
                    self.Button_image_index += 1
                    if self.Button_image_index >= 3:
                        self.Button_image_index = 0
                if down_flag and key_list[pygame.K_f]:
                    f_button.change_loop()
        if self.is_image:
            surface.blit(self.image, (self.pos_x - x, self.pos_y - y))
        if not self.is_image and self.cycle_times <= 21:
            current_image = self.disappear_image.get_image()
            surface.blit(current_image, (self.pos_x - x, self.pos_y - y))
            self.cycle_times += 1
        if self.dilog:
            if self.current_id >= len(self.text_list):
                return
            surface.blit(self.dialog_image, (0, 547))
            bilt_text(surface, self.text_name_list[self.current_id],
                      0, 547 + 10, self.font, 255, 255, 255)
            bilt_text(surface, self.text_list[self.current_id],
                      0, 547 + 50 + 10, self.font, 255, 255, 255)
            if self.text_name_list[self.current_id] == '派蒙':
                surface.blit(self.paimon_image, (1000, 547 - 250))
            elif self.text_name_list[self.current_id] == '荧':
                surface.blit(self.ying_image, (1000, 547 - 250))
            elif self.text_name_list[self.current_id] == '魈':
                surface.blit(self.ying_image, (1000, 547 - 250))
            elif self.text_name_list[self.current_id] == '温迪':
                surface.blit(self.windy_image, (1000, 547 - 250))
        if self.current_id == 6:
            self.is_image = False

    def next_text(self):
        self.current_id += 1
        # print('next')
        if self.current_id >= len(self.text_list):
            self.finished = True
            self.current_id = len(self.text_list)
