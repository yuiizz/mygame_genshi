import random

import pygame

from actor.enemy import Enemy
from actor.floor_tiles import FloorTiles
from actor.kill import Kill
from dialog.mengde_dialog import MengDeTask1BeginDialog, MengDeTask1EndDialog, MengDeTaskFailDialog
from dialog.one_line_draw import OneTask1BeginDialog, OneDeTask1EndDialog, OneTaskFailDialog, OneDialog1
from game import SCREEN_WIDTH, SCREEN_HEIGHT
from scene.task import BaseTask, TaskStatus


class OneLineDraw(BaseTask):
    def __init__(self, main_character, enemy_group, font, floor_list):
        self.main_character = main_character
        self.enemy_group = enemy_group
        self.font = font
        self.start_dialog = OneTask1BeginDialog(font)
        self.win_dialog = OneDeTask1EndDialog(font)
        self.fail_dialog = OneTaskFailDialog(font)
        self.first_dialog = OneDialog1(font)
        self.task_status = TaskStatus.start_dialog
        self.current_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT)).convert()
        self.start_ticks = pygame.time.get_ticks()
        self.floor_list = floor_list
        self.light_num = 0
        self.x_loop = 4
        self.y_loop = 4
        self.sort = []
        self.num = 14
        super(OneLineDraw, self).__init__(self.start_dialog, self.win_dialog, self.fail_dialog, self.first_dialog,self.task_status)

    def do_self_task(self, key_down, key_list, view_x, view_y):
        cnt = 0
        for i in range(0, self.x_loop):
            for j in range(0, self.y_loop):
                if self.floor_list[i][j] == 'none':
                    continue
                self.floor_list[i][j].run(self.main_character)
                if self.floor_list[i][j].light:
                    cnt += 1
                    if len(self.sort) == 0:
                        self.sort.append(self.floor_list[i][j].num)
                    else:
                        is_in = False
                        for k in range(0, len(self.sort)):
                            if self.floor_list[i][j].num == self.sort[k]:
                                is_in = True
                        if not is_in:
                            self.sort.append(self.floor_list[i][j].num)
        self.light_num = cnt
        if self.light_num == self.num:
            if self.judge_task():
                print("success")
                self.task_status = TaskStatus.win_dialog
            else:
                print("fail")
                self.task_status = TaskStatus.fail_dialog
        print("len(self.sort)",len(self.sort))

    def judge_task(self):
        pass_task = True
        for i in range(0, self.num-1):
            if (self.sort[i + 1] == self.sort[i] - 1) or (self.sort[i + 1] == self.sort[i] + 1) \
                    or (self.sort[i + 1] == self.sort[i] + self.x_loop) or (self.sort[i + 1] == self.sort[i] - self.y_loop):
                pass
            else:
                pass_task = False
        return pass_task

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
                if self.first_dialog.is_finished():
                    self.task_status = TaskStatus.start_dialog
            elif self.task_status == TaskStatus.fail_dialog:
                print("self.task_status:",self.task_status)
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