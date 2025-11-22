import math
import random

import pygame

from actor import WalkDir, DirWalkByAImage, KillImage
from actor.F_button import FButton
from game import SCREEN_HALF_WIDTH, FULL_WIDTH, SCREEN_WIDTH, SCREEN_HALF_HEIGHT, FULL_HEIGHT, SCREEN_HEIGHT
from scene.task.kill_wood import culdistance
from utils.text_render import bilt_text

pygame.mixer.init()
hit_sound_file = []
hit_sound_1 = pygame.mixer.Sound('resources/music/hit/Ying/hit_1.wav')
hit_sound_2 = pygame.mixer.Sound('resources/music/hit/Ying/hit_2.wav')
hit_sound_3 = pygame.mixer.Sound('resources/music/hit/Ying/hit_3.wav')
hit_sound_file.append(hit_sound_1)
hit_sound_file.append(hit_sound_2)
hit_sound_file.append(hit_sound_3)


class MainCharacter(pygame.sprite.Sprite):
    hp = 1000
    name = '主角'
    pos_x = 100
    pos_y = 100
    image_width = 68
    image_height = 67
    current_status = "boy"
    boy_base_action = None
    dir = WalkDir.down
    kill_times = 0

    def __init__(self, x, y):
        super(MainCharacter, self).__init__()
        self.cos_y = 0
        self.cos_x = 0
        self.run_finished = True
        self.boy_base_action = DirWalkByAImage("resources/images/Texture2D/荧-待机和走路.png",
                                               self.image_width, self.image_height, True)
        self.kill_action = KillImage('resources/images/Texture2D/武器剑_down.png', 55, 52, False)
        self.boy_base_action.set_dir(self.dir)
        self.current_action = self.boy_base_action
        self.pos_x = x
        self.pos_y = y
        self.Button_image_index = 0
        self.rect = pygame.Rect(self.pos_x + 23, self.pos_y + 50, 20, 10)
        self.font = pygame.font.Font("resources/font/迷你简粗宋.TTF", 8)
        self.target_x = 0
        self.target_y = 0
        self.exchange_move = 1

    # 0 下 1 左  2 右 3 上
    def run(self, down_flag, key_list, obstacle_group: pygame.sprite.Group,mouse_pos,mouse_flag,view_x,view_y):
        # print("x:",self.pos_x,"y:",self.pos_y)
        if key_list[pygame.K_q]:
            self.exchange_move = self.exchange_move^1
        print(self.exchange_move)
        if self.exchange_move == 1:
            off_x = 0
            off_y = 0
            # print("self_x:",self.pos_x,"self_y",self.pos_y)
            if not down_flag and self.dir == WalkDir.down:
                self.dir = WalkDir.stand_down
            if not down_flag and self.dir == WalkDir.up:
                self.dir = WalkDir.stand_up
            if key_list[pygame.K_s]:
                self.dir = WalkDir.down
                off_y += 10

            elif key_list[pygame.K_w]:
                self.dir = WalkDir.up
                off_y += -10

            elif key_list[pygame.K_a]:
                self.dir = WalkDir.left
                off_x += -10

            elif key_list[pygame.K_d]:
                self.dir = WalkDir.right
                off_x += 10
            # print(self.dir)

            self.boy_base_action.set_dir(self.dir)
            temp_rect = self.rect
            self.rect = self.rect.move(off_x, off_y)

            collidate_list = pygame.sprite.spritecollide(self, obstacle_group, False)
            # print(len(obstacle_group))
            if len(collidate_list) > 0:
                self.rect = temp_rect
            else:
                self.pos_x += off_x
                self.pos_y += off_y
        else:
            if mouse_flag[2]:
                self.run_finished = False
                self.target_x = mouse_pos[0]
                self.target_y = mouse_pos[1]
            # print(mouse_flag)
            # print(self.pos_x + 30, self.pos_y+50,mouse_pos[0],mouse_pos[1])
            # print(self.target_x, self.target_y)
            # print(mouse_pos)
            # view_x,view_y =  self.boundary()
            # print(view_x,view_y)
            self.cos_x = ( self.target_x+view_x - self.pos_x - 30) / (
                math.sqrt((self.pos_x + 30 - self.target_x-view_x) ** 2 + (self.pos_y + 50 - self.target_y-view_y) ** 2))
            self.cos_y = ( self.target_y+view_y - self.pos_y - 50) / (
                math.sqrt((self.pos_x + 30 - self.target_x-view_x) ** 2 + (self.pos_y + 50 - self.target_y-view_y) ** 2))
            print(self.cos_x,self.cos_y)
            # print(self.run_finished)
            # print(self.cos_x,self.cos_y)
            # print(abs(self.pos_x+30 - self.target_x),abs(self.pos_y+50 - self.target_y))
            # print("mouse_pos:",mouse_pos[0],mouse_pos[1])
            if abs(self.pos_x+30 - self.target_x) < 10 and abs(self.pos_y+50 - self.target_y)< 10:
                self.run_finished = True
            # print(self.run_finished)
            # 0 下 1 左  2 上 3 右
            if self.cos_x > 0 > self.cos_y:
                if self.cos_x < math.sqrt(2) / 2:
                    # print("ok")
                    self.dir = WalkDir.up
                else:
                    self.dir = WalkDir.right
            elif self.cos_x < 0 and self.cos_y < 0:
                if self.cos_y < -math.sqrt(2) / 2:
                    self.dir = WalkDir.up
                else:
                    self.dir = WalkDir.left
            elif self.cos_x < 0 < self.cos_y:
                if self.cos_x < -math.sqrt(2) / 2:
                    self.dir = WalkDir.down
                else:
                    self.dir = WalkDir.left
            else:
                if self.cos_x < math.sqrt(2) / 2:
                    self.dir = WalkDir.down
                else:
                    self.dir = WalkDir.right
            self.boy_base_action.set_dir(self.dir)
            temp_rect = self.rect
            self.rect = self.rect.move(self.cos_x*10, self.cos_y*10)

            collidate_list = pygame.sprite.spritecollide(self, obstacle_group, False)
            # print(len(obstacle_group))
            if len(collidate_list) > 0:
                self.rect = temp_rect
            else:
                if not self.run_finished:
                    self.pos_x += self.cos_x * 10
                    self.pos_y += self.cos_y * 10
    def draw(self, surface: pygame.Surface, x: int, y: int, down_flag, key_list, crush_wood_group):
        """
        加未处理窗口移动时
        """
        if self.exchange_move == 'mouse':
            # print("1")
            current_image = self.current_action.mouse_get_image(self.cos_x,self.cos_y)
            surface.blit(current_image, (self.pos_x - x, self.pos_y - y))
        else:
            current_image = self.current_action.get_image()
            surface.blit(current_image, (self.pos_x - x, self.pos_y - y))
        # print(x,y)
        # pygame.draw.rect(surface, pygame.Color(255, 255, 0),
        #                  (self.pos_x - x + 23, self.pos_y - y + 50,
        #                   20, 10), 1)
        # print("self.rect:",self.rect)
        # print('self.dir:', self.dir)
        # pygame.draw.rect(surface, pygame.Color(255, 255, 0),
        #                  (self.pos_x + 20 - x, self.pos_y + 25 - y,
        #                   45, 45), 1)
        # (self.main_character.pos_x + 20,
        #  self.main_character.pos_y + 25, 45, 45)
        if (down_flag and key_list[pygame.K_j]) or self.kill_times:
            if down_flag and key_list[pygame.K_j]:
                key = random.randint(0, 2)
                hit_sound_file[key].play()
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
            # pygame.draw.rect(surface, pygame.Color(255, 0, 0),
            #                  (self.pos_x - x + off_x, self.pos_y - y + off_y + 20,
            #                   40, 40), 1)
        # print(len(crush_wood_group))
        self.draw_hp(surface)
        if crush_wood_group is None:
            return
        for crush_wood in crush_wood_group:
            # print("draw", culdistance(self.pos_x, self.pos_y, crush_wood.pos_x,
            #                           crush_wood.pos_y))
            if culdistance(self.pos_x, self.pos_y, crush_wood.pos_x,
                           crush_wood.pos_y) < 100:
                f_button = FButton(crush_wood.pos_x, crush_wood.pos_y, self.Button_image_index)
                # print("f_button.is_loop", f_button.is_loop)
                # print("image_index:",self.Button_image_index)
                if f_button.is_loop:
                    f_button.draw(surface, x, y)
                    self.Button_image_index += 1
                    if self.Button_image_index >= 3:
                        self.Button_image_index = 0
                if down_flag and key_list[pygame.K_f]:
                    f_button.change_loop()

    def set_pos(self, x, y):
        self.pos_x = x
        self.pos_y = y
        self.rect = pygame.Rect(self.pos_x + 15, self.pos_y + 60, 20, 10)

    def draw_hp(self, surface):
        image = pygame.image.load('resources/images/Texture2D/hp_3.png')
        surface.blit(image, (538, 620))
        back_image = pygame.image.load('resources/images/Texture2D/green_back.png')
        x, y, w, h = 0, 0, 250, 9
        sub_w = w * (self.hp / 1000)
        if sub_w < 1:
            sub_w = 1
        # print(sub_w)
        rect = (x, y, sub_w, h)
        sub_back_image = back_image.subsurface(rect)
        surface.blit(sub_back_image, (538, 620))
        bilt_text(surface, "1000/" + str(self.hp),
                  630, 620, self.font, 255, 0, 0)

    def boundary(self):
        pos_x = self.pos_x
        pos_y = self.pos_y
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
