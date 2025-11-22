import pygame

from game import SCREEN_WIDTH, SCREEN_HEIGHT
from scene import BaseScene, ScenePassStatus
from moviepy.editor import VideoFileClip

from scene.task.none_task import NoneTask
from utils.text_render import bilt_text


class Black(BaseScene):
    def __init__(self, main_character, paimon):
        super(Black, self).__init__(main_character,
                                    "resources/images/Texture2D/WelcomeScene.png")
        self.mouse_flag = False
        self.movie1_if_finished = False
        self.movie2_if_finished = False
        self.image_path = 'resources/movie/welcome/序列 0'
        self.image_index = 1000
        self.image_geshi = '.jpg'
        self.image_path_2 = 'resources/movie/welcome2/序列 0'
        self.image_index_2 = 10000
        self.time = pygame.time.get_ticks()
        self.fps = 24
        self.task_id = 0
        self.tasks = []
        self.font = pygame.font.Font("./resources/font/迷你简粗宋.TTF", 50)
        self.tasks.append(NoneTask(self.font))
        self.text_list = []
        self.text_list.append('感谢游玩!')
        self.text_list_1 = []
        self.text_list_1.append('(ESC退出或欣赏一会音乐)')
        self.text_list_2 = []
        self.text_list_2.append('made by Yui')

    def draw_actor(self, key_down, key_list):
        pass


    def get_current_surface(self, key_down, key_list, mouse_flag):
        bilt_text(self.current_surface,self.text_list_2[0],450,400,self.font,255,255,255)
        bilt_text(self.current_surface, self.text_list[0], 500, 300, self.font, 255, 255, 255)
        bilt_text(self.current_surface, self.text_list_1[0], 350, 350, self.font, 255, 255, 255)
        self.draw_actor(key_down, key_list)
        if pygame.time.get_ticks() - self.time > 3000:
            self.pass_status = ScenePassStatus.over
        if key_list[pygame.K_ESCAPE]:
            pygame.quit()
        return self.current_surface

    def get_pass_status(self):
        if self.pass_status != ScenePassStatus.over:
            return self.pass_status, None
        else:
            return self.pass_status, "TheEnd"
