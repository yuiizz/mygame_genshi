import random

import pygame

from actor.enemy import Enemy
from actor.kill import Kill
from dialog.instance_dialog import InstanceTask1BeginDialog, InstanceTaskFailDialog, InstanceTaskDialog1, \
    InstanceTask1EndDialog
from dialog.mengde_dialog import MengDeTask1BeginDialog, MengDeTask1EndDialog, MengDeTaskFailDialog, MengDePaimonDialog1
from game import SCREEN_WIDTH, SCREEN_HEIGHT
from scene.task import BaseTask, TaskStatus


class KillTask(BaseTask):
    def __init__(self, main_character, enemy_group, font):
        self.score = 0
        self.main_character = main_character
        self.init_main_character = self.main_character
        self.enemy_group = enemy_group
        self.init_enemy_group = enemy_group
        self.font = font
        self.start_dialog = InstanceTask1BeginDialog(font)
        self.win_dialog = InstanceTask1EndDialog(font)
        self.fail_dialog = InstanceTaskFailDialog(font)
        self.first_dialog = InstanceTaskDialog1(font)
        self.task_status = TaskStatus.first_dialog
        # print('self.task_status',self.task_status)
        self.current_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT)).convert()
        self.start_ticks = pygame.time.get_ticks()

        super(KillTask, self).__init__(self.start_dialog, self.win_dialog, self.fail_dialog, self.first_dialog,self.task_status)

    def do_self_task(self, key_down, key_list, view_x, view_y):
        self.main_character.rect = pygame.Rect(self.main_character.pos_x + 5, self.main_character.pos_y + 5, 20, 60)
        collided_sprites = None
        # print(len(self.enemy_group))
        main_character_get_hurt = pygame.sprite.Sprite()
        main_character_get_hurt.rect = pygame.Rect((self.main_character.pos_x + 20,
                                                   self.main_character.pos_y + 25, 45, 45))
        elapsed_time = pygame.time.get_ticks() - self.start_ticks
        if elapsed_time > 5000:
            random_enemy_group = self.random_enemy()
            for random_enemy in random_enemy_group:
                self.enemy_group.add(random_enemy)
            self.start_ticks = pygame.time.get_ticks()
        # print(elapsed_time)
        for enemy in self.enemy_group:
            if pygame.sprite.collide_rect(main_character_get_hurt, enemy):
                self.main_character.hp -= 5
        if key_down and key_list[pygame.K_j]:
            kill = Kill(self.main_character.pos_x, self.main_character.pos_y, self.main_character.dir,
                        self.current_surface)
            # print("斩击")
            # x, y, h, w = self.kill.rect
            # print(x,y,h,w)
            # pygame.draw.rect(self.current_surface, pygame.Color(255, 255, 0), (500,400,20,20), 1)
            # pygame.draw.rect(self.current_surface, pygame.Color(255, 255, 0), (x - view_x, y - view_y, h, w), 1)
            # collide_list = pygame.sprite.spritecollide(kill, self.enemy_group, True)
            for enemy in self.enemy_group:
                if pygame.sprite.collide_rect(kill, enemy):
                    enemy.hp -= 30
                    if enemy.hp <= 0:
                        enemy.kill()
                        self.score += 1
            # print("collide_list", collide_list)
            # self.kill.draw(self.current_surface,view_x,view_y)
            if self.score >= 15:
                self.task_status = TaskStatus.win_dialog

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
        # print(self.first_dialog.current_id)
        # print(len(self.first_dialog.text_list))
        # print(len(self.first_dialog.text_name_list))
        # print(self.first_dialog.text_name_list[0])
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
                # print('self.fail_dialog.current_id:',self.fail_dialog.current_id)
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