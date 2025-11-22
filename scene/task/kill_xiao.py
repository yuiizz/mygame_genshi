import random

import pygame

from actor.enemy import Enemy
from actor.kill import Kill
from dialog.instance_dialog import InstanceTask1BeginDialog, InstanceTaskFailDialog, InstanceTaskDialog1, \
    InstanceTask1EndDialog
from dialog.kill_xiao import XiaoTask1BeginDialog, XiaoTask1EndDialog, XiaoTaskFailDialog, XiaoDialog1
from dialog.mengde_dialog import MengDeTask1BeginDialog, MengDeTask1EndDialog, MengDeTaskFailDialog, MengDePaimonDialog1
from game import SCREEN_WIDTH, SCREEN_HEIGHT
from scene.task import BaseTask, TaskStatus


class KillXiao(BaseTask):
    def __init__(self, main_character, xiao, font):
        self.score = 0
        self.main_character = main_character
        self.init_main_character = self.main_character
        self.xiao = xiao
        self.init_xiao = xiao
        self.font = font
        self.start_dialog = XiaoTask1BeginDialog(font)
        self.win_dialog = XiaoTask1EndDialog(font)
        self.fail_dialog = XiaoTaskFailDialog(font)
        self.first_dialog = XiaoDialog1(font)
        self.task_status = TaskStatus.start_dialog
        # print("first_task_status:", self.task_status)
        self.current_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT)).convert()
        self.start_ticks = pygame.time.get_ticks()

        super(KillXiao, self).__init__(self.start_dialog, self.win_dialog, self.fail_dialog, self.first_dialog,self.task_status)

    def do_self_task(self, key_down, key_list, view_x, view_y):
        print('self.task_status',self.task_status)
        # print(self.xiao.hp)
        self.main_character.rect = pygame.Rect(self.main_character.pos_x + 5, self.main_character.pos_y + 5, 20, 60)
        collided_sprites = None
        # print(len(self.enemy_group))
        main_character_get_hurt = pygame.sprite.Sprite()
        main_character_get_hurt.rect = pygame.Rect((self.main_character.pos_x + 20,
                                                   self.main_character.pos_y + 25, 45, 45))
        if key_down and key_list[pygame.K_j]:
            kill = Kill(self.main_character.pos_x, self.main_character.pos_y, self.main_character.dir,
                        self.current_surface)
            # print("斩击")
            # x, y, h, w = self.kill.rect
            # print(x,y,h,w)
            # pygame.draw.rect(self.current_surface, pygame.Color(255, 255, 0), (500,400,20,20), 1)
            # pygame.draw.rect(self.current_surface, pygame.Color(255, 255, 0), (x - view_x, y - view_y, h, w), 1)
            # collide_list = pygame.sprite.spritecollide(kill, self.enemy_group, True)
            if pygame.sprite.collide_rect(kill, self.xiao):
                self.xiao.hp -= 30
                if self.xiao.hp <= 0:
                    self.task_status = TaskStatus.win_dialog
        if self.xiao.deltime > 3000:
            xiao_kill = Kill(self.xiao.pos_x, self.xiao.pos_y, self.xiao.dir,
                             self.current_surface)
            self.start_ticks = pygame.time.get_ticks()
            collision = pygame.sprite.collide_rect(xiao_kill, main_character_get_hurt)
            if collision:
                self.main_character.hp -= 100
            self.xiao.time = pygame.time.get_ticks()
        if self.xiao.ult_time_gap > 7000:
            self.main_character.hp -= 200
            self.xiao.ult_time = pygame.time.get_ticks()
        if self.score > 50:
            self.task_status = TaskStatus.win_dialog
        print(self.main_character.hp)
        print(self.xiao.hp)
        if self.main_character.hp <= 0:
            self.task_status = TaskStatus.fail_dialog
            # print("score=", self.score)
        # print(self.mainCharacter.hp)
        # print(collided_sprites)

    def random_enemy(self):
        num = random.randint(1, 5)
        random_enemy_group = pygame.sprite.Group()
        for i in range(0, num):
            pos_x = [-20, 1300]
            pos_y = [-20, 750]
            key_x = random.randint(0, 1)
            key_y = random.randint(0, 1)
            enemy = Enemy(pos_x[key_x], pos_y[key_y], "resources/images/Texture2D/boar_left_0.png")
            random_enemy_group.add(enemy)
        return random_enemy_group

    def draw(self, surface, view_x, view_y, key_down, key_list):
        # print("self.task_status:",self.task_status)

        if self.task_status == TaskStatus.win_over or \
                self.task_status == TaskStatus.fail_over:
            return
        if self.task_status == TaskStatus.before_dialog:
            return
        if self.task_status == TaskStatus.first_dialog:
            self.first_dialog.draw(surface, view_x, view_y)
        elif self.task_status == TaskStatus.start_dialog:
            self.start_dialog.draw(surface, view_x, view_y)
            # print(self.start_dialog.is_finished())
        elif self.task_status == TaskStatus.win_dialog:
            self.win_dialog.draw(surface, view_x, view_y)
        elif self.task_status == TaskStatus.fail_dialog:
            self.fail_dialog.draw(surface, view_x, view_y)
        self.draw_task(surface, view_x, view_y)

    def do_task(self, key_down, key_list, view_x, view_y,mouse_flag):
        if key_down or mouse_flag[0] or mouse_flag[1]:
            if self.task_status == TaskStatus.first_dialog:
                self.first_dialog.next_text()
                print('self.fail_dialog.current_id:', self.fail_dialog.current_id)
                if self.first_dialog.is_finished():
                    self.task_status = TaskStatus.start_dialog
            elif self.task_status == TaskStatus.fail_dialog:
                self.fail_dialog.next_text()
                if self.fail_dialog.is_finished():
                    self.task_status = TaskStatus.fail_over
            elif self.task_status == TaskStatus.start_dialog:
                self.start_dialog.next_text()
                if self.start_dialog.is_finished():
                    self.task_status = TaskStatus.do_task
            elif self.task_status == TaskStatus.win_dialog:
                self.win_dialog.next_text()
                if self.win_dialog.is_finished():
                    self.task_status = TaskStatus.win_over
        if self.task_status == TaskStatus.do_task or self.task_status == TaskStatus.before_dialog:
            self.do_self_task(key_down, key_list, view_x, view_y)
