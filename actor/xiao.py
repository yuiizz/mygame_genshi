import math
import random
import time

import pygame

from actor import WalkDir, DirWalkByAImage, KillImage, CyclePlay, XiaoDirWalkByAImage
from actor.F_button import FButton
from scene.task import TaskStatus
from scene.task.kill_wood import culdistance
from utils.text_render import bilt_text


def caldistance(x1, y1, x2, y2):
    return (x1 - x2) ** 2 + (y1 - y2) ** 2


pygame.mixer.init()
hit_sound_file = []
hit_sound_1 = pygame.mixer.Sound('resources/music/hit/Xiao/xiao_ult.mp3')
hit_sound_2 = pygame.mixer.Sound('resources/music/hit/Xiao/xiao_ult_1.mp3')
hit_sound_3 = pygame.mixer.Sound('resources/music/hit/Xiao/xiao_ult_2.mp3')
hit_sound_file.append(hit_sound_1)
hit_sound_file.append(hit_sound_2)
hit_sound_file.append(hit_sound_3)

normal_hit_file = []
normal_hit_1 = pygame.mixer.Sound("resources/music/hit/Xiao/xiao_normal_1.mp3")
normal_hit_2 = pygame.mixer.Sound("resources/music/hit/Xiao/xiao_normal_2.mp3")
normal_hit_file.append(normal_hit_1)
normal_hit_file.append(normal_hit_2)


class Xiao(pygame.sprite.Sprite):
    hp = 1500
    name = 'xiao'
    pos_x = 100
    pos_y = 100
    image_width = 68
    image_height = 78
    current_status = "boy"
    boy_base_action = None
    dir = WalkDir.down
    kill_times = 0

    def __init__(self, x, y):
        super(Xiao, self).__init__()
        self.boy_base_action = XiaoDirWalkByAImage("resources/images/Texture2D/魈方格图.png",
                                               self.image_width, self.image_height, True)
        self.ult_action = CyclePlay('resources/images/Texture2D/魈-技能.png', 112, 200, True, 10)
        self.kill_action = KillImage('resources/images/Texture2D/武器剑_down.png', 55, 52, False)
        self.boy_base_action.set_dir(self.dir)
        self.current_action = self.boy_base_action
        self.pos_x = x
        self.pos_y = y
        self.rect = pygame.Rect(self.pos_x + 23, self.pos_y + 50, 20, 10)
        self.font = pygame.font.Font("resources/font/迷你简粗宋.TTF", 8)
        self.time = pygame.time.get_ticks()
        self.ult_time = pygame.time.get_ticks()
        self.ult_time_gap = pygame.time.get_ticks()
        self.ult_times_index = 0
        self.deltime = 0
        self.tick_gap = pygame.time.get_ticks()
        self.is_run = 1
        self.first_image = self.current_action.get_stand()

    # 0 下 1 左  2 右 3 上
    def run(self, down_flag, key_list, obstacle_group: pygame.sprite.Group, main_character):
        # print("x:",self.pos_x,"y:",self.pos_y)
        off_x = 0
        off_y = 0
        self.dir = main_character.dir
        # print("move_x:", move_x, "move_y:", move_y)
        # print("self_x:",self.pos_x,"self_y:",self.pos_y)
        if self.pos_x > main_character.pos_x:
            if self.pos_x - main_character.pos_x > 50:
                off_x -= 5
            self.dir = WalkDir.left
        else:
            self.dir = WalkDir.right
            if main_character.pos_x - self.pos_x > 50:
                off_x += 5
        if self.pos_y > main_character.pos_y:
            if self.pos_y - main_character.pos_y > 5:
                off_y -= 5
        else:
            if main_character.pos_y - self.pos_y > 5:
                off_y += 5
        temp_rect = self.rect
        self.rect = self.rect.move(off_x, off_y)
        self.boy_base_action.set_dir(self.dir)
        # collidate_list_1 = pygame.sprite.spritecollide(self, obstacle_group, False)
        collidate_list_2 = pygame.sprite.collide_rect(self, main_character)
        # print(len(obstacle_group))
        if collidate_list_2:
            self.rect = temp_rect
            # print("ture")
        else:
            self.pos_x += off_x
            self.pos_y += off_y
        # print(self.pos_x,self.pos_y)

    def draw(self, surface: pygame.Surface, x: int, y: int, down_flag, key_list, main_character, task):
        """
        加未处理窗口移动时
        """
        self.ult_time_gap = pygame.time.get_ticks() - self.ult_time
        if not self.is_run:
            surface.blit(self.first_image, (self.pos_x - x, self.pos_y - y))
        else:
            self.draw_hp(surface)
            if self.ult_time_gap > 7000 or self.ult_times_index:
                if task != TaskStatus.start_dialog:
                    if self.ult_time_gap > 7000:
                        key = random.randint(0, 2)
                        hit_sound_file[key].play()
                    print(self.tick_gap, pygame.time.get_ticks())
                    if pygame.time.get_ticks() - self.tick_gap > 20:
                        current_image = self.ult_action.get_image()
                        surface.blit(current_image, (self.pos_x - x, self.pos_y - y - 100))
                        self.ult_times_index += 1
                        if self.ult_times_index > 10:
                            self.draw_ult(surface)
                            self.ult_times_index = 0
                    self.rect = pygame.Rect(self.pos_x + 23, self.pos_y + 50, 20, 10)
            else:
                current_image = self.current_action.get_image()
                surface.blit(current_image, (self.pos_x - x, self.pos_y - y))

    def draw_hit(self, surface, x, y, task):
        self.deltime = pygame.time.get_ticks() - self.time
        if self.deltime > 3000 or self.kill_times:
            if task != TaskStatus.start_dialog:
                if self.deltime > 3000:
                    key = random.randint(0, 1)
                    normal_hit_file[key].play()
                if task != TaskStatus.start_dialog:
                    kill_current_image = self.kill_action.get_image(self.dir)
                    dir_index = 0
                    if self.dir == WalkDir.down or self.dir == WalkDir.stand_down:
                        dir_index = 0
                    elif self.dir == WalkDir.left:
                        dir_index = 1
                    elif self.dir == WalkDir.up or self.dir == WalkDir.stand_up:
                        dir_index = 2
                    else:
                        dir_index = 3
                    off_x = 0
                    off_y = 0
                    if self.dir == WalkDir.up or self.dir == WalkDir.stand_up:
                        off_x += 0
                        off_y -= 30
                    elif self.dir == WalkDir.down or self.dir == WalkDir.stand_down:
                        off_x += 0
                        off_y += 30
                    elif self.dir == WalkDir.left:
                        off_x -= 30
                        off_y += 0
                    elif self.dir == WalkDir.right:
                        off_x += 50
                        off_y += 0
                    # print('off_x:', off_x, 'off_y', off_y)
                    surface.blit(kill_current_image[dir_index][self.kill_times],
                                 (self.pos_x - x + off_x, self.pos_y - y + off_y))
                    self.kill_times += 1
                    if self.kill_times == 4:
                        self.kill_times = 0

    def set_pos(self, x, y):
        self.pos_x = x
        self.pos_y = y
        self.rect = pygame.Rect(self.pos_x + 15, self.pos_y + 60, 20, 10)

    def draw_hp(self, surface):
        image = pygame.image.load('resources/images/Texture2D/hp_3.png')
        scaled_image = pygame.transform.scale(image, (400, 9))
        surface.blit(scaled_image, (438, 100))
        back_image = pygame.image.load('resources/images/Texture2D/red_back.png')
        scaled_back_image = pygame.transform.scale(back_image, (400, 9))
        x, y, w, h = 0, 0, 400, 9
        sub_w = w * (self.hp / 1500)
        if sub_w < 1:
            sub_w = 1
        # print(sub_w)
        rect = (x, y, sub_w, h)
        sub_back_image = scaled_back_image.subsurface(rect)
        surface.blit(sub_back_image, (438, 100))
        bilt_text(surface, "1000/" + str(self.hp),
                  630, 620, self.font, 255, 0, 0)

    def draw_ult(self, surface):
        for i in range(0, 360, 36):
            ult_image = CyclePlay('resources/images/Texture2D/鬼火.png',
                                  19, 27, True, 3)
            current_image = ult_image.get_image()
            surface.blit(current_image, (self.pos_x + 50 * math.cos(i) + 25, self.pos_y + 50 * math.sin(i) + 25))
