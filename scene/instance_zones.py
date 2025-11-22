import pygame
from pytmx import load_pygame

from actor.enemy import Enemy
from actor.xiao import Xiao
from game import SCREEN_HALF_WIDTH, SCREEN_HALF_HEIGHT, FULL_WIDTH, SCREEN_WIDTH, FULL_HEIGHT, SCREEN_HEIGHT
from scene import BaseScene, ScenePassStatus
from scene.task import TaskStatus
from scene.task.instance_zones import KillTask
from scene.task.kill_xiao import KillXiao


class InstanceZones(BaseScene):
    def __init__(self, main_character, paimon):
        super(InstanceZones, self).__init__(main_character, "resources/tmx/zonemap.png")
        self.main_character = main_character
        self.xiao = Xiao(1280 / 2, 720 / 2)
        self.paimon = paimon
        self.paimon.pos_x = self.main_character.pos_x + 100
        self.paimon.pos_y = self.main_character.pos_y + 100
        self.main_character.pos_x = 1280 / 2
        self.main_character.pos_y = 720 / 2
        self.tiled_map_data = load_pygame("resources/tmx/zonemap.tmx")
        self.obstacle_group = pygame.sprite.Group()
        self.japanese_group = pygame.sprite.Group()
        self.enemy_group = pygame.sprite.Group()
        self.init_actor()
        self.font = pygame.font.Font("./resources/font/迷你简粗宋.TTF", 20)
        self.tasks = []
        self.tasks.append(KillTask(self.main_character, self.enemy_group, self.font))
        self.tasks.append(KillXiao(self.main_character, self.xiao, self.font))
        self.task_id = 0
        self.view_x, self.view_y = 0, 0
        self.fps = 24
        self.name = 'InstanceZones'
        pygame.mixer.init()
        pygame.mixer.music.set_volume(0.1)
        music_file = 'resources/music/backgroud/陈致逸,HOYO-MiX - 鲜衣游侠 Gallant Challenge.mp3'
        pygame.mixer.music.load(music_file)
        pygame.mixer.music.play(-1)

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
            if group.name == "野猪":
                for obj in group:
                    enemy = Enemy(obj.x, obj.y, "resources/images/Texture2D/boar_left_0.png")
                    self.enemy_group.add(enemy)
            elif group.name == "障碍物":
                for obj in group:
                    obs = pygame.sprite.Sprite()
                    obs.rect = pygame.Rect(obj.x, obj.y, obj.width, obj.height)
                    self.obstacle_group.add(obs)

    def draw_actor(self, key_down, key_list):
        self.view_x, self.view_y = 0, 0
        if self.task_id == 1:
            self.xiao.draw(self.current_surface, self.view_x, self.view_y, key_down, key_list,
                           self.main_character, self.tasks[self.task_id].task_status)
        self.main_character.draw(self.current_surface, self.view_x, self.view_y, key_down, key_list,
                                 crush_wood_group=None)
        self.paimon.draw(self.current_surface,self.view_x,self.view_y,key_down,key_list)
        if self.task_id == 1:
            self.xiao.draw_hit(self.current_surface,self.view_x,self.view_y,self.tasks[self.task_id].task_status)
        self.tasks[self.task_id].draw(self.current_surface, self.view_x, self.view_y, key_down, key_list)
        if self.task_id == 0:
            for enemy in self.enemy_group:
                enemy.draw(self.current_surface, self.view_x, self.view_y)


        #print(len(self.obstacle_group), len(self.prizes_group))
        for obj in self.obstacle_group:
            #print("yes")
            x, y, h, w = obj.rect
            # pygame.draw.rect(self.current_surface, pygame.Color(255, 0, 0), (x - self.view_x, y - self.view_y, h, w), 1)

    def run(self, down_flag, key_list, view_x, view_y,mouse_pos,mouse_flag):
        self.view_x, self.view_y = 0, 0
        view_x = 0
        view_y = 0
        self.main_character.run(down_flag, key_list, self.obstacle_group,mouse_pos,mouse_flag,self.view_x,self.view_y)
        self.paimon.run(down_flag, key_list, self.obstacle_group, self.main_character)
        if self.task_id == 0:
            for enemy in self.enemy_group:
                if self.tasks[self.task_id].task_status != TaskStatus.first_dialog:
                    enemy.run(down_flag, key_list, self.obstacle_group, self.main_character.pos_x,
                              self.main_character.pos_y,
                              self.main_character)
        if self.task_id == 1 and self.tasks[self.task_id].task_status != TaskStatus.start_dialog:
            self.xiao.run(down_flag, key_list, self.obstacle_group, self.main_character)
            print(self.xiao.hp)
        self.tasks[self.task_id].do_task(down_flag, key_list, view_x, view_y,mouse_flag)

        task_status = self.tasks[self.task_id].get_status()
        if task_status == TaskStatus.win_over and self.task_id < len(self.tasks):
            self.task_id += 1
            if self.task_id >= len(self.tasks):
                self.task_id -= 1
                self.pass_status = ScenePassStatus.final_win
        # print("task_status=", task_status)

    def get_pass_status(self):
        if self.pass_status == ScenePassStatus.final_win:
            return self.pass_status, "OutSide"
        elif self.pass_status == ScenePassStatus.final_fail:
            return self.pass_status, "FailScene"
        else:
            return self.pass_status, None
