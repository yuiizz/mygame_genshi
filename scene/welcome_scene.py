import pygame

from game import SCREEN_WIDTH, SCREEN_HEIGHT
from scene import BaseScene, ScenePassStatus
from moviepy.editor import VideoFileClip

from scene.task.none_task import NoneTask


class WelcomeScene(BaseScene):
    def __init__(self, main_character, paimon):
        super(WelcomeScene, self).__init__(main_character,
                                           "resources/images/Texture2D/WelcomeScene.png")
        self.mouse_flag = False
        self.movie1_if_finished = False
        self.movie2_if_finished = False
        self.image_path = 'resources/movie/welcome/welcome'
        self.image_index = 0
        self.image_geshi = '.jpg'
        self.image_path_2 = 'resources/movie/welcome2/welcome'
        self.image_index_2 = 0
        self.fps = 24
        self.task_id = 0
        self.tasks = []
        self.font = pygame.font.Font("./resources/font/迷你简粗宋.TTF", 15)
        self.tasks.append(NoneTask(self.font))

    def draw_actor(self, key_down, key_list):
        pass


    def get_current_surface(self, key_down, key_list, mouse_flag):
        if self.image_index < 10:
            image_name_1 = self.image_path +'00'+ str(self.image_index) + self.image_geshi
        elif self.image_index < 100:
            image_name_1 = self.image_path + '0' + str(self.image_index) + self.image_geshi
        else:
            image_name_1 = self.image_path + str(self.image_index) + self.image_geshi
        if self.image_index_2 < 10:
            image_name_2 = self.image_path_2 + '00' + str(self.image_index_2) + self.image_geshi
        elif self.image_index_2 < 100:
            image_name_2 = self.image_path_2 + '0' + str(self.image_index_2) + self.image_geshi
        else:
            image_name_2 = self.image_path_2 + str(self.image_index_2) + self.image_geshi
        if self.image_index <= 251 and self.movie1_if_finished == False:
            image = pygame.image.load(image_name_1)
            scaled_image = pygame.transform.scale(image, (1280, 720))
            self.current_surface.blit(scaled_image, (self.current_surface.get_rect()))
            self.image_index += 1
        else:
            image_name = self.image_path + str(251) + self.image_geshi
            image = pygame.image.load(image_name)
            scaled_image = pygame.transform.scale(image, (1280, 720))
            self.current_surface.blit(scaled_image, (self.current_surface.get_rect()))
        if mouse_flag:
            self.mouse_flag = True
            if self.image_index > 251:
                self.movie1_if_finished = True
        if self.mouse_flag and self.movie1_if_finished == True:
            if self.image_index_2 <= 497:
                image_2 = pygame.image.load(image_name_2)
                scaled_image_2 = pygame.transform.scale(image_2, (1280, 720))
                self.current_surface.blit(scaled_image_2, (self.current_surface.get_rect()))
                self.image_index_2 += 1
        if self.image_index_2 > 497:
            self.pass_status = ScenePassStatus.over
        self.draw_actor(key_down, key_list)
        print(image_name_1)
        print(image_name_2)
        return self.current_surface

    def get_pass_status(self):
        if self.pass_status != ScenePassStatus.over:
            return self.pass_status, None
        else:
            return self.pass_status, "MengDe"
