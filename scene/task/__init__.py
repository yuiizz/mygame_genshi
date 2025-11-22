import enum

import pygame


class TaskStatus(enum.IntEnum):
    before_dialog = -1
    start_dialog = 0
    do_task = 1
    win_dialog = 2
    fail_dialog = 3
    win_over = 4
    fail_over = 5
    first_dialog = 10


class BaseTask:
    def __init__(self, start_dialog, win_dialog, fail_dialog,first_dialog,task_status):
        self.start_dialog = start_dialog
        self.win_dialog = win_dialog
        self.fail_dialog = fail_dialog
        self.first_dialog = first_dialog
        self.task_status = task_status
        self.start_dialog_on = True

    def do_task(self, key_down, key_list, view_x, view_y,mouse_flag):
        if key_down or mouse_flag[0] or mouse_flag[1]:
            if self.task_status == TaskStatus.first_dialog:
                self.first_dialog.next_text()
                # print('self.fail_dialog.current_id:',self.fail_dialog.current_id)
                if self.first_dialog.is_finished():
                    self.task_status = TaskStatus.before_dialog
            if self.task_status == TaskStatus.fail_dialog:
                self.fail_dialog.next_text()
                if self.fail_dialog.is_finished():
                    self.task_status = TaskStatus.fail_over
            if self.task_status == TaskStatus.start_dialog:
                self.start_dialog.next_text()
                if self.start_dialog.is_finished():
                    self.task_status = TaskStatus.do_task
            if self.task_status == TaskStatus.win_dialog:
                self.win_dialog.next_text()
                if self.win_dialog.is_finished():
                    self.task_status = TaskStatus.win_over
        if self.task_status == TaskStatus.do_task or self.task_status == TaskStatus.before_dialog:
            self.do_self_task(key_down, key_list, view_x, view_y)

    def do_self_task(self, key_down, key_list,view_x,view_y):
        """
        派生类重写
        :param current_surface:
        :param key_down:
        :param key_list:
        :return:
        """
        pass

    def get_status(self):
        return self.task_status

    def draw(self, surface, view_x, view_y,key_down,key_list):
        if self.task_status == TaskStatus.win_over or \
                self.task_status == TaskStatus.fail_over:
            return
        elif self.task_status == TaskStatus.start_dialog:
            # print("self.start_dialog.on:",self.start_dialog_on,)
            if self.start_dialog_on:
                self.start_dialog.draw(surface, view_x, view_y)
            # print(key_down, key_list[pygame.K_f])
            if key_down and key_list[pygame.K_f]:
                self.start_dialog.on = False
        elif self.task_status == TaskStatus.win_dialog:
            self.win_dialog.draw(surface, view_x, view_y)
        elif self.task_status == TaskStatus.fail_dialog:
            self.fail_dialog.draw(surface, view_x, view_y)
        self.draw_task(surface, view_x, view_y)

    def draw_task(self, surface, view_x, view_y):
        pass
