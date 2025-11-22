import pygame

from actor.main_character import MainCharacter
from actor.paimon import Paimon
from game import SCREEN_WIDTH, SCREEN_HEIGHT, GAME_TITLE, SCREEN_HALF_WIDTH, SCREEN_HALF_HEIGHT, FULL_WIDTH, FULL_HEIGHT
from scene import ScenePassStatus
from scene.black import Black
from scene.instance_zones import InstanceZones
from scene.mengde import MengDe
from scene.mengde2 import MengDe2
from scene.outside import OutSide
from scene.outside_1 import OutSide_1
from scene.outside_2 import OutSide_2
from scene.task import TaskStatus
from scene.the_end import TheEnd
from scene.win_scene import WinScene
from scene.welcome_scene import WelcomeScene


class GenshinGame:
    def __init__(self):
        pygame.init()
        # 获取游戏时钟
        self.clock = pygame.time.Clock()
        # 创建游戏的窗口 640 * 236 根据要显示图片的大小设置
        self.surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)
        pygame.display.set_caption(GAME_TITLE)
        self.main_character = MainCharacter(0, 0)
        self.paimon = Paimon(0, 0, self.main_character)
        self.current_scene = WelcomeScene(self.main_character, self.paimon)

    def run(self):
        while True:
            # 游戏循环
            down_flag = False
            mouse_flag = False
            for event in pygame.event.get():
                # 关闭事件，进行退出处理
                if event.type == pygame.QUIT:
                    exit()
                elif event.type == pygame.KEYDOWN:
                    down_flag = True
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_flag = True
            key_list = pygame.key.get_pressed()
            mouse_pos = pygame.mouse.get_pos()
            mouse_buttons = pygame.mouse.get_pressed(num_buttons=3)
            #1.获取场景的视窗图像
            # print("maincharacter:",self.mainChracter.pos_x,self.mainChracter.pos_y)
            view_x, view_y = self.boundry()
            self.current_scene.run(down_flag, key_list, view_x, view_y,mouse_pos,mouse_buttons)
            current_surface = self.current_scene.get_current_surface(down_flag, key_list, mouse_flag)
            #2.绘制窗口
            self.surface.blit(current_surface, (0, 0))
            #3.场景的运动
            # self.current_scene.draw_actor()
            # print(self.mainCharacter.pos_x,self.mainCharacter.pos_y)

            pass_status, next_staus_name = self.current_scene.get_pass_status()
            # print(self.current_scene.task_id)
            if self.current_scene.tasks[self.current_scene.task_id].task_status == TaskStatus.fail_over:
                id = self.current_scene.task_id
                name = self.current_scene.name
                self.main_character = MainCharacter(0, 0)
                self.current_scene = globals()[name](self.main_character, self.paimon)
                self.current_scene.current_id = id
            if pass_status != ScenePassStatus.normal:
                if next_staus_name is not None:
                    next_scene = globals()[next_staus_name](self.main_character, self.paimon)
                    self.current_scene = next_scene
                else:
                    break
            # print(self.current_scene.fps)
            self.clock.tick(self.current_scene.fps)
            # 调用flip方法更新显示,也可以使用update方法
            pygame.display.flip()

    def boundry(self):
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
        return view_x,view_y
