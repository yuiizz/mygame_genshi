import pygame
import math

from actor.F_button import FButton
from actor.kill import Kill
from dialog.mengde_dialog import MengDeTask1BeginDialog, MengDeTask1EndDialog, MengDeTaskFailDialog, MengDePaimonDialog1
from game import SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_HALF_WIDTH, FULL_WIDTH, SCREEN_HALF_HEIGHT, FULL_HEIGHT
from scene.task import BaseTask, TaskStatus


def culdistance(x1, y1, x2, y2):
    return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


class KillWood(BaseTask):
    def __init__(self, main_character, wood_group, font, crush_wood_group):
        self.score = 0
        self.main_character = main_character
        self.wood_group = wood_group
        self.font = font
        self.view_x, self.view_y = self.__boundary()
        self.pos_x = 0
        self.pos_y = 0
        self.time = pygame.time.get_ticks()
        for crush in crush_wood_group:
            self.pos_x = crush.pos_x
            self.pos_y = crush.pos_y
        self.first_dialog = MengDePaimonDialog1(font)
        self.start_dialog = MengDeTask1BeginDialog(font)
        self.win_dialog = MengDeTask1EndDialog(font)
        self.fail_dialog = MengDeTaskFailDialog(font)
        # print(self.first_dialog.current_id)
        # print(len(self.first_dialog.text_list))
        # print(len(self.first_dialog.text_name_list))
        # print(self.first_dialog.text_name_list[0])
        # self.task_status = self.first_dialog
        self.task_status = TaskStatus.first_dialog
        self.current_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT)).convert()
        self.crush_wood_group = crush_wood_group
        self.task_on = False
        self.deltime = 0
        self.temp_wood_group = wood_group

        super(KillWood, self).__init__(self.start_dialog, self.win_dialog, self.fail_dialog,self.first_dialog,self.task_status)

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

    def do_self_task(self, key_down, key_list, view_x, view_y):
        # print(self.mainCharacter.pos_x, self.mainCharacter.pos_y)
        self.main_character.rect = pygame.Rect(self.main_character.pos_x + 23, self.main_character.pos_y + 50, 20, 10)
        collided_sprites = None
        # print("斩击")
        for crush_wood in self.crush_wood_group:
            # print(self.task_on,
            #       culdistance(self.mainCharacter.pos_x, self.mainCharacter.pos_y, crush_wood.pos_x, crush_wood.pos_y))
            if culdistance(self.main_character.pos_x, self.main_character.pos_y, crush_wood.pos_x,
                           crush_wood.pos_y) < 100:
                if key_down and key_list[pygame.K_f]:
                    self.task_on = True
                    self.task_status = TaskStatus.start_dialog
                    if self.task_status == TaskStatus.fail_dialog:
                        self.task_status = TaskStatus.start_dialog
        if not self.task_on:
            self.time = pygame.time.get_ticks()
        else:
            self.deltime = pygame.time.get_ticks() - self.time
        if (key_down and key_list[pygame.K_j]) and self.task_on:
            # print(self.deltime)
            kill = Kill(self.main_character.pos_x, self.main_character.pos_y, self.main_character.dir,
                        self.current_surface)
            # print("斩击")
            x, y, h, w = kill.rect
            # pygame.draw.rect(self.current_surface, pygame.Color(255, 0, 0),
            #                  (self.mainCharacter.pos_x - view_x + 23, self.mainCharacter.pos_y - view_y + 50,
            #                   20, 10), 1)
            # pygame.draw.rect(self.current_surface, pygame.Color(255, 255, 0), (500,400,20,20), 1)
            # pygame.draw.rect(self.current_surface, pygame.Color(255, 0, 0),
            #                  (x - view_x, y - view_y, h, w), 1)
            collide_list = pygame.sprite.spritecollide(kill, self.wood_group, True)
            if len(collide_list):
                self.score += len(collide_list)
        if self.score >= 4:
            self.task_status = TaskStatus.win_dialog
        if self.deltime >= 3000000:
            self.task_status = TaskStatus.fail_dialog
            # print("collide_list", collide_list)
            # self.kill.draw(self.current_surface,view_x,view_y)
            # print("score=", self.score)

        # print(collided_sprites)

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
            if self.start_dialog.is_finished() and key_down:
                self.task_status = TaskStatus.before_dialog
        elif self.task_status == TaskStatus.start_dialog:
            self.start_dialog.draw(surface, view_x, view_y)
            # print(self.start_dialog.is_finished())
            if self.start_dialog.is_finished() and key_down:
                self.task_status = TaskStatus.before_dialog
        elif self.task_status == TaskStatus.win_dialog:
            self.win_dialog.draw(surface, view_x, view_y)
        elif self.task_status == TaskStatus.fail_dialog:
            self.fail_dialog.draw(surface, view_x, view_y)
        self.draw_task(surface, view_x, view_y)
