import random

import pygame

from actor import CyclePlay
from actor.enemy import Enemy
from actor.kill import Kill
from dialog.instance_dialog import InstanceTask1BeginDialog, InstanceTaskFailDialog, InstanceTaskDialog1, \
    InstanceTask1EndDialog
from dialog.mengde_dialog import MengDeTask1BeginDialog, MengDeTask1EndDialog, MengDeTaskFailDialog, MengDePaimonDialog1
from dialog.none_dialog import NoneDialog
from dialog.windy_xiao import WindyXiaoBeginDialog, WindyXiaoEndDialog
from game import SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_HALF_WIDTH, FULL_WIDTH, SCREEN_HALF_HEIGHT, FULL_HEIGHT
from scene.task import BaseTask, TaskStatus


class WindyXiao(BaseTask):
    def __init__(self, main_character, font, xiao):
        self.cycle_times = 0
        self.score = 0
        self.font = font
        self.xiao = xiao
        self.main_character = main_character
        self.start_dialog = WindyXiaoBeginDialog(font)
        self.win_dialog = WindyXiaoEndDialog(font)
        self.fail_dialog = NoneDialog(font)
        self.first_dialog = NoneDialog(font)
        self.task_status = TaskStatus.before_dialog
        # print('self.task_status',self.task_status)
        self.current_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT)).convert()
        self.start_ticks = pygame.time.get_ticks()
        self.disappear_image = CyclePlay('resources/images/Texture2D/飓风特效.png',
                                         124, 82, True, 7)

        super(WindyXiao, self).__init__(self.start_dialog, self.win_dialog, self.fail_dialog, self.first_dialog,
                                        self.task_status)

    def do_self_task(self, key_down, key_list, view_x, view_y):
        self.main_character.rect = pygame.Rect(self.main_character.pos_x + 5, self.main_character.pos_y + 5, 20, 60)
        if self.cycle_times >= 21:
            self.task_status = TaskStatus.win_dialog

    def draw(self, surface, view_x, view_y, key_down, key_list):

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
        elif self.task_status == TaskStatus.do_task:
            if self.cycle_times < 21:
                current_image = self.disappear_image.get_image()
                surface.blit(current_image, (self.xiao.pos_x - view_x, self.xiao.pos_y - view_y))
                self.cycle_times += 1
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
