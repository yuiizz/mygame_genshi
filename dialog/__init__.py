import pygame

from game import SCREEN_WIDTH
from utils.text_render import bilt_text


class SysBaseDialog:
    def __init__(self, text_list: list, text_name_list, font):
        self.text_list = text_list
        self.text_name_list = text_name_list
        self.font = font
        self.current_id = 0
        self.dialog_image = pygame.image.load('resources/images/Texture2D/对话框_1.png')
        self.paimon_image = pygame.image.load('resources/images/Texture2D/派蒙立绘.png')
        self.ying_image = pygame.image.load('resources/images/Texture2D/Yin 立绘1.png')
        self.xiao_image = pygame.image.load('resources/images/Texture2D/魈立绘_特殊.png')
        self.xiao_normal_image = pygame.image.load('resources/images/Texture2D/魈立绘_可爱.png')
        self.windy_image = pygame.image.load('resources/images/Texture2D/温迪立绘.png')
        (x, y, w, h) = self.dialog_image.get_rect()
        self.pos_x = 0
        self.pos_y = 547
        self.finished = False

    def draw(self, surface, view_x, view_y):
        if self.current_id >= len(self.text_list):
            return
        surface.blit(self.dialog_image, (self.pos_x, self.pos_y))
        bilt_text(surface, self.text_name_list[self.current_id],
                  self.pos_x, self.pos_y + 10, self.font, 255, 255, 255)
        bilt_text(surface, self.text_list[self.current_id],
                  self.pos_x, self.pos_y + 50 + 10, self.font, 255, 255, 255)
        if self.text_name_list[self.current_id] == '派蒙':
            surface.blit(self.paimon_image, (self.pos_x + 1000, self.pos_y-250))
        elif self.text_name_list[self.current_id] == '荧':
            surface.blit(self.ying_image, (self.pos_x + 1000, self.pos_y-250))
        elif self.text_name_list[self.current_id] == '魈_特殊':
            surface.blit(self.xiao_image, (self.pos_x + 1000, self.pos_y-250))
        elif self.text_name_list[self.current_id] == '魈':
            surface.blit(self.xiao_normal_image, (self.pos_x + 1000, self.pos_y - 250))
        elif self.text_name_list[self.current_id] == '温迪':
            surface.blit(self.windy_image, (self.pos_x + 1000, self.pos_y - 250))

    def is_finished(self):
        return self.finished

    def next_text(self):
        self.current_id += 1
        # print('next')
        if self.current_id >= len(self.text_list):
            self.finished = True
            self.current_id = len(self.text_list)


class ActorBaseDialog(SysBaseDialog):
    def __init__(self, actor, text_list: list, font):
        super().__init__(text_list, font)
        self.text_list = text_list
        self.font = font
        self.current_id = 0
        self.dialog_image = pygame.image.load('resources/images/dialog/actor_dialog.png')
        self.actor = actor
        self.finished = False

    def draw(self, surface, view_x, view_y):
        if self.current_id >= len(self.text_list):
            return
        temp_x = self.actor.pos_x - view_x - 5
        temp_y = self.actor.pos_y - view_y - 50
        surface.blit(self.dialog_image, (temp_x, temp_y - 10))
        bilt_text(surface, self.text_list[self.current_id], temp_x, temp_y, self.font, 255, 255, 255)
