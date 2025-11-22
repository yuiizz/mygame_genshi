import random

import pygame

from actor.enemy import Enemy
from actor.kill import Kill
from dialog.instance_dialog import InstanceTask1BeginDialog, InstanceTaskFailDialog, InstanceTaskDialog1, \
    InstanceTask1EndDialog
from dialog.kill_xiao import XiaoTask1BeginDialog, XiaoTask1EndDialog, XiaoTaskFailDialog, XiaoDialog1
from dialog.mengde_dialog import MengDeTask1BeginDialog, MengDeTask1EndDialog, MengDeTaskFailDialog, MengDePaimonDialog1
from dialog.none_dialog import NoneDialog
from game import SCREEN_WIDTH, SCREEN_HEIGHT
from scene.task import BaseTask, TaskStatus


class NoneTask(BaseTask):
    def __init__(self, font):
        self.task_status = TaskStatus.start_dialog
        self.start_dialog = NoneDialog(font)
        self.win_dialog = NoneDialog(font)
        self.fail_dialog = NoneDialog(font)
        self.first_dialog = NoneDialog(font)

        super(NoneTask, self).__init__(self.start_dialog, self.win_dialog, self.fail_dialog, self.first_dialog,self.task_status)
