import pygame
from pytmx import load_pygame

from actor.F_button import FButton
from actor.crush_wood import CrushWood, Wood
from actor.enemy import Enemy
from actor.fountain import Fountain
from actor.windy import Windy
from actor.xiao import Xiao
from game import SCREEN_HALF_WIDTH, FULL_WIDTH, SCREEN_HALF_HEIGHT, SCREEN_WIDTH, FULL_HEIGHT, SCREEN_HEIGHT
from scene import BaseScene, ScenePassStatus
from scene.task import TaskStatus
from scene.task.instance_zones import KillTask
from scene.task.kill_wood import KillWood
from scene.task.windy_xiao import WindyXiao



class MengDe2(BaseScene):
    def __init__(self, main_character, paimon):
        super(MengDe2, self).__init__(main_character, "resources/tmx/mengde.png")
        pygame.mixer.init()
        pygame.mixer.music.set_volume(0.1)
        music_file = 'resources/music/backgroud/陈致逸,HOYO-MiX - 同伴的力量 Tender Strength.mp3'
        pygame.mixer.music.load(music_file)
        pygame.mixer.music.play(-1)
        self.main_character = main_character
        self.paimon = paimon
        self.tiled_map_data = load_pygame("resources/tmx/mengde_fi.tmx")
        # print("w,h", self.tiled_map_data.width, self.tiled_map_data.height)
        self.obstacle_group = pygame.sprite.Group()
        self.fountain_group = pygame.sprite.Group()
        self.crush_wood_group = pygame.sprite.Group()
        self.wood_group = pygame.sprite.Group()
        self.init_actor()
        self.main_character.pos_x = 0
        self.main_character.pos_y = 0
        for foutain in self.fountain_group:
            self.main_character.pos_x = foutain.pos_x
            self.main_character.pos_y = foutain.pos_y + 200
        self.paimon.pos_x = self.main_character.pos_x + 100
        self.paimon.pos_y = self.main_character.pos_y + 100
        self.tp_x = self.main_character.pos_x + 60
        self.tp_y = self.main_character.pos_y + 20
        self.windy = Windy(self.main_character.pos_x + 50, self.main_character.pos_y - 150)
        # self.xiao.is_run = 0
        self.f_button = FButton(self.tp_x + 40, self.tp_y + 20, 0)
        self.font = pygame.font.Font("resources/font/迷你简粗宋.TTF", 20)
        self.tasks = []
        self.xiao = Xiao(self.windy.pos_x - 50, self.windy.pos_y - 50)
        self.xiao.is_run = 0
        # self.tasks.append(WindyXiao(self.mainCharacter,self.font,self.xiao))
        self.tasks.append(WindyXiao(self.main_character, self.font, self.xiao))
        self.task_id = 0
        self.Button_image_index = 0
        self.view_x, self.view_y = self.__boundary()
        self.fps = 24
        self.task_on = 0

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

    def init_actor(self):
        for group in self.tiled_map_data.objectgroups:
            if group.name == "喷泉":
                for obj in group:
                    fountain = Fountain(obj.x, obj.y)
                    self.fountain_group.add(fountain)
            elif group.name == "障碍物":
                for obj in group:
                    obs = pygame.sprite.Sprite()
                    obs.rect = pygame.Rect(obj.x, obj.y, obj.width, obj.height)
                    self.obstacle_group.add(obs)
            elif group.name == "木桩人":
                for obj in group:
                    crush_wood = CrushWood(obj.x, obj.y)
                    self.crush_wood_group.add(crush_wood)
            elif group.name == "木桩":
                for obj in group:
                    wood = Wood(obj.x, obj.y)
                    self.wood_group.add(wood)

    def draw_actor(self, key_down, key_list):
        self.view_x, self.view_y = self.__boundary()
        # print("1 view_x:", self.view_x, "view_y:", self.view_y)
        for fountain in self.fountain_group:
            fountain.draw(self.current_surface, self.view_x, self.view_y)

        for crush_wood in self.crush_wood_group:
            crush_wood.draw(self.current_surface, self.view_x, self.view_y)
        for wood in self.wood_group:
            wood.draw(self.current_surface, self.view_x, self.view_y)
        self.main_character.draw(self.current_surface, self.view_x, self.view_y, key_down, key_list,
                                 self.crush_wood_group)
        self.paimon.draw(self.current_surface, self.view_x, self.view_y, key_down, key_list)
        self.windy.draw(self.current_surface, self.view_x, self.view_y, key_down, key_list, self.main_character)
        self.xiao.draw(self.current_surface, self.view_x, self.view_y, key_down, key_list, self.main_character, 1)
        self.tasks[self.task_id].draw(self.current_surface, self.view_x, self.view_y, key_down, key_list)
        # pygame.draw.rect(self.current_surface, pygame.Color(255, 0, 0),
        #                  (self.tp_x - self.view_x, self.tp_y - self.view_y, 10, 10), 1)
        if ((self.main_character.pos_x - self.windy.pos_x) ** 2 + (self.main_character.pos_y - self.windy.pos_y) ** 2 < 10000
                and self.task_on == False):
            f_button = FButton(self.tp_x + 40, self.tp_y + 20, self.Button_image_index)
            # print("f_button.is_loop", f_button.is_loop)
            # print("image_index:",self.Button_image_index)
            if f_button.is_loop:
                f_button.draw(self.current_surface, self.view_x, self.view_y)
                self.Button_image_index += 1
                if self.Button_image_index >= 3:
                    self.Button_image_index = 0
            if key_down and key_list[pygame.K_f]:
                self.task_on = 1
                self.tasks[self.task_id].task_status = TaskStatus.start_dialog
            if self.tasks[0].task_status == TaskStatus.win_over:
                self.pass_status = ScenePassStatus.final_win
        #print(len(self.obstacle_group), len(self.prizes_group))
        for obj in self.obstacle_group:
            #print("yes")
            x, y, h, w = obj.rect
            # pygame.draw.rect(self.current_surface, pygame.Color(255, 0, 0), (x - self.view_x, y - self.view_y, h, w), 1)

    def run(self, down_flag, key_list, view_x, view_y,mouse_pos,mouse_flag):
        self.view_x, self.view_y = self.__boundary()
        print(self.main_character.pos_x, self.main_character.pos_y)
        # print("1 view_x:",self.view_x,"view_y:",self.view_y)
        # self.windy.run(down_flag, key_list, self.obstacle_group, self.mainCharacter)
        self.main_character.run(down_flag, key_list, self.obstacle_group,mouse_pos, mouse_flag,self.view_x, self.view_y)
        self.paimon.run(down_flag, key_list, self.obstacle_group, self.main_character)
        self.tasks[self.task_id].do_task(down_flag, key_list, self.view_x, self.view_y,mouse_flag)

        task_status = self.tasks[self.task_id].get_status()
        if task_status == TaskStatus.win_over:
            self.pass_status = ScenePassStatus.final_win

    def get_pass_status(self):
        if self.pass_status == ScenePassStatus.final_win:
            pygame.mixer.music.stop()
            return self.pass_status, "Black"
        elif self.pass_status == ScenePassStatus.final_fail:
            return self.pass_status, "FailScene"
        else:
            return self.pass_status, None
