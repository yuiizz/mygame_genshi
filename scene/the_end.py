import pygame

from game import SCREEN_WIDTH, SCREEN_HEIGHT
from scene import BaseScene, ScenePassStatus
from moviepy.editor import VideoFileClip

from scene.task.none_task import NoneTask


class TheEnd(BaseScene):
    def __init__(self, main_character, paimon):
        super(TheEnd, self).__init__(main_character,
                                     "resources/images/Texture2D/TheEnd.png")
        pygame.mixer.init()
        pygame.mixer.music.set_volume(1)
        music_file = 'resources/music/backgroud/HOYO-MiX - 华灯星聚 Myriad of Lights.mp3'
        pygame.mixer.music.load(music_file)
        pygame.mixer.music.play(-1)
        self.mouse_flag = False
        self.movie1_if_finished = False
        self.movie2_if_finished = False
        self.image_path = 'resources/movie/welcome/序列 0'
        self.image_index = 1000
        self.image_geshi = '.jpg'
        self.image_path_2 = 'resources/movie/welcome2/序列 0'
        self.image_index_2 = 10000
        self.fps = 120
        self.task_id = 0
        self.tasks = []
        self.scaled_background_image = pygame.transform.scale(self.backgroud_image, (1280, 720))
        self.font = pygame.font.Font("./resources/font/迷你简粗宋.TTF", 15)
        self.tasks.append(NoneTask(self.font))
        self.name = "TheEnd"

    def draw_actor(self, key_down, key_list):
        pass


    def get_current_surface(self, key_down, key_list, mouse_flag):
        self.current_surface.blit(self.scaled_background_image, (0, 0))
        if key_list[pygame.K_ESCAPE]:
            pygame.quit()
        return self.current_surface

    def get_pass_status(self):
        if self.pass_status != ScenePassStatus.over:
            return self.pass_status, None
        else:
            return self.pass_status, "MengDe"
