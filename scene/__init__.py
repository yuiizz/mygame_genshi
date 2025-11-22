import enum

import pygame

from game import SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_HALF_WIDTH, SCREEN_HALF_HEIGHT, FULL_WIDTH, FULL_HEIGHT


class ScenePassStatus(enum.Enum):
    final_win = 0
    final_fail = 1
    over = 3
    level_pass = 4
    level_fail = 5
    normal = 6


class BaseScene:
    def __init__(self, main_character, backgroud_path):
        self.name = 'name'
        self.main_character = main_character
        self.backgroud_path = backgroud_path
        self.backgroud_image = pygame.image.load(backgroud_path)
        self.current_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT)).convert()

        if (self.backgroud_image.get_width() <= SCREEN_WIDTH) and \
                (self.backgroud_image.get_height() <= SCREEN_HEIGHT):
            self.sub_scene_flag = False
        else:
            self.sub_scene_flag = True
        self.pass_status = ScenePassStatus.normal

    def __boundary(self):
        pos_x = self.main_character.pos_x
        pos_y = self.main_character.pos_y
        if pos_x < SCREEN_HALF_WIDTH:
            view_x = 0
        elif pos_x > FULL_WIDTH - SCREEN_HALF_WIDTH - 1:
            view_x = FULL_WIDTH - SCREEN_WIDTH - 1
        else:
            view_x = pos_x - SCREEN_HALF_WIDTH

        if pos_y < SCREEN_HALF_HEIGHT:
            view_y = 0
        elif pos_y > FULL_HEIGHT - SCREEN_HALF_HEIGHT - 1:
            view_y = FULL_HEIGHT - SCREEN_HEIGHT - 1
        else:
            view_y = pos_y - SCREEN_HALF_HEIGHT

        return view_x, view_y

    def get_current_surface(self, key_down, key_list,mouse_flag):
        if not self.sub_scene_flag:
            self.current_surface.blit(self.backgroud_image, self.current_surface.get_rect())
        else:
            self.view_x, self.view_y = self.__boundary()
            # print(self.view_x,self.view_y)
            image = self.backgroud_image.subsurface(self.view_x, self.view_y, SCREEN_WIDTH, SCREEN_HEIGHT)
            self.current_surface.blit(image, (self.current_surface.get_rect()))
        # print("view_x:",self.view_x,"view_y:",self.view_y)
        # print(self.current_surface.get_rect())
        self.draw_actor(key_down, key_list)
        return self.current_surface

    def draw_actor(self,key_down,key_list):
        pass

    def run(self, down_flag, key_list,view_x,view_y,mouse_pos,mouse_flag):
        pass

    def get_pass_status(self):
        """
        获取通关状态
        :return: 状态，下一个场景
        """
        return self.pass_status,None
