import pygame
from pytmx import load_pygame

from actor.crush_wood import CrushWood, Wood
from actor.enemy import Enemy
from actor.floor_tiles import FloorTiles
from actor.fountain import Fountain
from dialog.none_dialog import NoneDialog
from dialog.one_line_draw import OneWinDialog
from game import SCREEN_HALF_WIDTH, FULL_WIDTH, SCREEN_HALF_HEIGHT, SCREEN_WIDTH, FULL_HEIGHT, SCREEN_HEIGHT
from scene import BaseScene, ScenePassStatus
from scene.task import TaskStatus
from scene.task.instance_zones import KillTask
from scene.task.kill_wood import KillWood
from scene.task.one_line_draw import OneLineDraw


class OutSide_2(BaseScene):
    def __init__(self, main_character, paimon):
        super(OutSide_2, self).__init__(main_character, "resources/tmx/zonemap.png")
        self.main_character = main_character
        self.main_character.pos_x = 0
        self.main_character.pos_y = 0
        self.paimon = paimon
        self.paimon.pos_x = self.main_character.pos_x + 100
        self.paimon.pos_y = self.main_character.pos_y + 100
        # print("w,h", self.tiled_map_data.width, self.tiled_map_data.height)
        self.wood_group = pygame.sprite.Group()
        self.obstacle_group = pygame.sprite.Group()
        self.sky_lyre_image = pygame.image.load("resources/images/Texture2D/天空之琴.png")
        self.sky_lyre_scaled_image = pygame.transform.scale(self.sky_lyre_image, (55, 86))
        self.floor_list = []
        self.init_actor()
        self.font = pygame.font.Font("./resources/font/迷你简粗宋.TTF", 20)
        self.tasks = []
        task_1 = OneLineDraw(self.main_character, self.wood_group, self.font, self.floor_list)
        task_1.start_dialog = NoneDialog(self.font)
        task_1.win_dialog = OneWinDialog(self.font)
        task_1.fail_dialog = NoneDialog(self.font)
        task_1.num = 20
        task_1.x_loop, task_1.y_loop = 5, 5
        self.tasks.append(task_1)
        self.task_id = 0
        self.view_x, self.view_y = 0, 0
        self.fps = 24
        self.name = 'OutSide_2'
        pygame.mixer.init()
        pygame.mixer.music.set_volume(0.1)
        music_file = 'resources/music/backgroud/陈致逸,HOYO-MiX - 璃月 Liyue.mp3'
        pygame.mixer.music.load(music_file)
        pygame.mixer.music.play(-1)

    def init_actor(self):
        for i in range(0, 5):
            floor_list = []
            for j in range(0, 5):
                if i == 0 and j == 0:
                    floor_list.append("none")
                elif i == 1 and j == 4:
                    floor_list.append("none")
                elif i == 4 and j == 0:
                    floor_list.append("none")
                elif i == 4 and j == 3:
                    floor_list.append("none")
                elif i == 4 and j == 4:
                    floor_list.append("none")
                else:
                    floor = FloorTiles(280 + j * 144, i * 144)
                    floor.num = (i * 5) + (j + 1)
                    floor_list.append(floor)
            self.floor_list.append(floor_list)

    def draw_actor(self, key_down, key_list):
        self.view_x, self.view_y = 0, 0
        # print("1 view_x:", self.view_x, "view_y:", self.view_y)
        for i in range(0, 5):
            for j in range(0, 5):
                if self.floor_list[i][j] == 'none':
                    continue
                self.floor_list[i][j].draw(self.current_surface, self.view_x, self.view_y)

        self.current_surface.blit(self.sky_lyre_scaled_image, (280 + 144 + 40+144*4, 288 + 20-144*2))
        self.main_character.draw(self.current_surface, self.view_x, self.view_y, key_down, key_list,
                                 crush_wood_group=None)
        self.paimon.draw(self.current_surface, self.view_x, self.view_y, key_down, key_list)
        self.paimon.draw(self.current_surface, self.view_x, self.view_y, key_down, key_list)
        self.tasks[self.task_id].draw(self.current_surface, self.view_x, self.view_y, key_down, key_list)
        # pygame.draw.rect(self.current_surface, pygame.Color(255, 0, 0)
        #                  , (self.mainCharacter.pos_x + 30, self.mainCharacter.pos_y + 50
        #                     , 2, 2), )
        for i in range(0, 5):
            for j in range(0, 5):
                if self.floor_list[i][j] == 'none':
                    continue
                # pygame.draw.rect(self.current_surface, pygame.Color(255, 0, 0),
                #                  (self.floor_list[i][j].pos_x, self.floor_list[i][j].pos_y, 144, 144), 1)

    def run(self, down_flag, key_list, view_x, view_y,mouse_pos,mouse_flag):
        self.view_x, self.view_y = 0, 0
        # print("1 view_x:",self.view_x,"view_y:",self.view_y)
        self.main_character.run(down_flag, key_list, self.obstacle_group,mouse_pos,mouse_flag,self.view_x,self.view_y)
        self.paimon.run(down_flag, key_list, self.obstacle_group, self.main_character)
        #self.tie_tou.run(down_flag,key_list)
        # self.jian_jun.run(down_flag,key_list)
        self.tasks[self.task_id].do_task(down_flag, key_list, self.view_x, self.view_y,mouse_flag)

        task_status = self.tasks[self.task_id].get_status()
        if task_status == TaskStatus.win_over:
            self.task_id += 1
            if self.task_id >= len(self.tasks):
                self.task_id -= 1
            self.pass_status = ScenePassStatus.final_win
        # print("task_status=", task_status)

    def get_pass_status(self):
        if self.pass_status == ScenePassStatus.final_win:
            return self.pass_status, "MengDe2"
        elif self.pass_status == ScenePassStatus.final_fail:
            return self.pass_status, "FailScene"
        else:
            return self.pass_status, None
