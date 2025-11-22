import enum
import math

import pygame.image


class ActionByMulti:
    def __init__(self, path_expression: str, image_count: int, is_loop: bool):
        self.image_index = 0
        self.action_images = []
        self.image_count = image_count
        self.is_loop = is_loop

        for i in range(0, image_count):
            image_path = str.format(path_expression % (i + 1))
            self.action_images.append(pygame.image.load(image_path))

    def get_image(self) -> pygame.image:
        current_image = self.action_images[self.image_index]
        self.image_index += 1
        if self.image_index >= self.image_count:
            if self.is_loop:
                self.image_index = 0
            else:
                self.image_index = self.image_count - 1
        return current_image

    def is_end(self) -> bool:
        if self.is_loop:
            return False
        else:
            if self.image_index >= self.image_count - 1:
                return True
            else:
                return False


class WalkDir(enum.IntEnum):
    """
    行走方向的枚举
    """
    down = 4
    left = 5
    right = 6
    up = 7
    stand_down = 0
    stand_up = 2


class EnemyWalkDir(enum.IntEnum):
    """
    行走方向的枚举
    """
    stand = 0

    left = 1

    right = 2


class CyclePlay:
    def __init__(self, path_name: str, image_width: int, image_height: int, is_loop: bool, image_count):
        self.path_name = path_name
        self.image_index = 0
        self.image_count = image_count
        self.action_images = []
        self.image_width = image_width
        self.image_height = image_height
        self.is_loop = is_loop
        self.image = pygame.image.load(self.path_name)
        if self.image_width == 112:
            self.image = pygame.transform.scale(self.image, (1120, 200))
        for i in range(0, self.image_count):
            rect = (i * self.image_width, 0, self.image_width, self.image_height)
            sub_image = self.image.subsurface(rect)
            self.action_images.append(sub_image)

    def get_image(self) -> pygame.image:
        current_image = self.action_images[self.image_index]
        self.image_index += 1
        # print("self.image_count", self.image_count)
        if self.image_index >= self.image_count:
            if self.is_loop:
                self.image_index = 0
            else:
                self.image_index = self.image_count - 1
        return current_image


class FloorTilesPlay:
    def __init__(self, image_width: int, image_height: int, is_loop: bool, image_count):
        self.path_name = 'resources/images/Texture2D/floor_1.png'
        self.path_name_light = 'resources/images/Texture2D/floor_light_2.png'
        self.image_count = image_count
        self.action_images = []
        self.image_width = image_width
        self.image_height = image_height
        self.is_loop = is_loop
        self.image = pygame.image.load(self.path_name)
        scaled_image = pygame.transform.scale(self.image, (144, 144))
        self.action_images.append(scaled_image)
        self.image_light = pygame.image.load(self.path_name_light)
        scaled_image_light = pygame.transform.scale(self.image_light, (144, 144))
        self.action_images.append(scaled_image_light)

    def get_image(self, light) -> pygame.image:
        # print("self.image_index:",self.image_index)
        if light:
            current_image = self.action_images[1]
        else:
            current_image = self.action_images[0]
        return current_image


class CyclePlayButton:
    def __init__(self, path_name: str, image_width: int, image_height: int, is_loop: bool, image_count, image_index):
        self.path_name = path_name
        self.image_index = image_index
        self.image_count = image_count
        self.action_images = []
        self.image_width = image_width
        self.image_height = image_height
        self.is_loop = is_loop
        self.image = pygame.image.load(self.path_name)
        for i in range(0, self.image_count):
            rect = (i * self.image_width, 0, self.image_width, self.image_height)
            sub_image = self.image.subsurface(rect)
            self.action_images.append(sub_image)

    def get_image(self) -> pygame.image:
        # print("self.image_index:",self.image_index)
        current_image = self.action_images[self.image_index]
        return current_image


class DirWalkByAImage:
    """
    4个方向行走 下 左 右 上
    """
    image_count = 60
    image_col = 6
    image_width = 68
    image_height = 68.2
    walk_dir = WalkDir.stand_down

    def __init__(self, path_name: str, image_width: int, image_height: int, is_loop: bool):
        """
        初始化
        :param path_name:
        :param image_wide:
        :param image_height:
        :param is_loop:
        """
        self.path_name = path_name
        self.image_index = 0
        self.action_images = []
        self.image_wide = image_width
        self.image_height = image_height
        self.is_loop = is_loop
        self.image = pygame.transform.scale(pygame.image.load(self.path_name), (408, 682))
        for i in range(0, self.image_count):
            row = int(i / self.image_col)
            col = i % self.image_col
            if col == 0:
                dir = []
                self.action_images.append(dir)
            rect = (col * self.image_wide, row * self.image_height + 2, self.image_width, self.image_height)
            sub_image = self.image.subsurface(rect)
            dir.append(sub_image)

    def get_image(self) -> pygame.image:
        current_image = self.action_images[self.walk_dir][self.image_index]
        self.image_index += 1
        if self.image_index >= self.image_col:
            if self.is_loop:
                self.image_index = 0
            else:
                self.image_index = self.image_col - 1
        return current_image

    def mouse_get_image(self, cos_x, cos_y):
        # print(cos_x, cos_y, math.sqrt(2) / 2)
        # if cos_x > 0 > cos_y:
        #     if cos_x < math.sqrt(2) / 2:
        #         print("ok")
        #         self.walk_dir = WalkDir.up
        #     else:
        #         self.walk_dir = WalkDir.right
        # if cos_x < 0 and cos_y < 0:
        #     if cos_y < -math.sqrt(2) / 2:
        #         self.walk_dir = WalkDir.up
        #     else:
        #         self.walk_dir = WalkDir.left
        # if cos_x < 0 < cos_y:
        #     if cos_x < -math.sqrt(2) / 2:
        #         self.walk_dir = WalkDir.down
        #     else:
        #         self.walk_dir = WalkDir.left
        # else:
        #     if cos_x < math.sqrt(2) / 2:
        #         self.walk_dir = WalkDir.down
        #     else:
        #         self.walk_dir = WalkDir.right
        # print(self.walk_dir)
        current_image = self.action_images[self.walk_dir][self.image_index]
        self.image_index += 1
        if self.image_index >= self.image_col:
            if self.is_loop:
                self.image_index = 0
            else:
                self.image_index = self.image_col - 1
        return current_image

    def get_stand(self):
        return self.action_images[WalkDir.stand_down][0]

    def set_dir(self, dir):
        self.walk_dir = dir

    def is_end(self) -> bool:
        if self.is_loop:
            return False
        else:
            if self.image_index == self.image_col - 1:
                return True
            else:
                return False


class XiaoDirWalkByAImage:
    """
    4个方向行走 下 左 右 上
    """
    image_count = 60
    image_col = 6
    image_width = 68
    image_height = 68.2
    walk_dir = WalkDir.stand_down

    def __init__(self, path_name: str, image_width: int, image_height: int, is_loop: bool):
        """
        初始化
        :param path_name:
        :param image_wide:
        :param image_height:
        :param is_loop:
        """
        self.path_name = path_name
        self.image_index = 0
        self.action_images = []
        self.image_wide = image_width
        self.image_height = image_height
        self.is_loop = is_loop
        self.image = pygame.transform.scale(pygame.image.load(self.path_name), (412, 784))
        for i in range(0, self.image_count):
            row = int(i / self.image_col)
            col = i % self.image_col
            if col == 0:
                dir = []
                self.action_images.append(dir)
            rect = (col * self.image_wide, row * self.image_height + 2, self.image_width, self.image_height)
            sub_image = self.image.subsurface(rect)
            dir.append(sub_image)

    def get_image(self) -> pygame.image:
        current_image = self.action_images[self.walk_dir][self.image_index]
        self.image_index += 1
        if self.image_index >= self.image_col:
            if self.is_loop:
                self.image_index = 0
            else:
                self.image_index = self.image_col - 1
        return current_image

    def get_stand(self):
        return self.action_images[WalkDir.stand_down][0]

    def set_dir(self, dir):
        self.walk_dir = dir

    def is_end(self) -> bool:
        if self.is_loop:
            return False
        else:
            if self.image_index == self.image_col - 1:
                return True
            else:
                return False


class PaimonWalkByAImage:
    image_count = 4
    image_width = 14
    image_height = 27
    walk_dir = WalkDir.stand_down

    def __init__(self, path_name: str, image_width: int, image_height: int, is_loop: bool):
        """
        初始化
        :param path_name:
        :param image_wide:
        :param image_height:
        :param is_loop:
        """
        self.path_name = path_name
        self.image_index = 0
        self.action_images = []
        self.image_wide = image_width
        self.image_height = image_height
        self.is_loop = is_loop
        self.image = pygame.image.load(self.path_name)
        for i in range(0, self.image_count):
            rect = (i * self.image_wide, 0, self.image_width, self.image_height)
            sub_image = self.image.subsurface(rect)
            self.action_images.append(sub_image)

    def get_image(self, dir) -> pygame.image:
        current_image = self.action_images[dir]
        return current_image

    def set_dir(self, dir):
        self.walk_dir = dir

    def is_end(self) -> bool:
        if self.is_loop:
            return False
        else:
            if self.image_index == self.image_col - 1:
                return True
            else:
                return False


class KillImage:
    """
    4个方向行走 下 左 右 上
    """
    image_count = 4
    image_width = 53.5
    image_height = 53.5
    walk_dir = EnemyWalkDir.left

    def __init__(self, path_name: str, image_wide: int, image_height: int, is_loop: bool):
        """
        初始化
        :param path_name:
        :param image_wide:
        :param image_height:
        :param is_loop:
        """
        self.path_name = 'resources/images/Texture2D/武器剑_down.png'
        self.image_index = 0
        self.action_images = []
        self.down_action_images = []
        self.left_action_images = []
        self.up_action_images = []
        self.right_action_images = []
        self.is_loop = is_loop
        self.image = pygame.image.load(self.path_name)

        for i in range(0, self.image_count):
            rect = (i * self.image_width + 1, 0, self.image_width, self.image_height)
            sub_image = self.image.subsurface(rect)
            self.down_action_images.append(sub_image)

        self.path_name = 'resources/images/Texture2D/武器剑_left.png'
        self.image = pygame.image.load(self.path_name)
        for i in range(0, self.image_count):
            rect = (0, i * image_height + 4, self.image_width, self.image_height)
            sub_image = self.image.subsurface(rect)
            self.left_action_images.append(sub_image)

        self.path_name = 'resources/images/Texture2D/武器剑_up.png'
        self.image = pygame.image.load(self.path_name)
        for i in range(0, self.image_count):
            rect = (i * self.image_width + 3, 0, self.image_width, self.image_height)
            sub_image = self.image.subsurface(rect)
            self.up_action_images.append(sub_image)

        self.path_name = 'resources/images/Texture2D/武器剑_right.png'
        self.image = pygame.image.load(self.path_name)
        for i in range(0, self.image_count):
            rect = (0, i * image_height + 7, self.image_width, self.image_height)
            sub_image = self.image.subsurface(rect)
            self.right_action_images.append(sub_image)

        self.action_images.append(self.down_action_images)
        self.action_images.append(self.left_action_images)
        self.action_images.append(self.up_action_images)
        self.action_images.append(self.right_action_images)

    def get_image(self, dir):
        dir_index = 0
        if dir == WalkDir.down:
            dir_index = 0
        elif dir == WalkDir.left:
            dir_index = 1
        elif dir == WalkDir.up:
            dir_index = 2
        else:
            dir_index = 3
        current_images = self.action_images
        self.image_index += 1
        if self.image_index >= 4:
            if self.is_loop:
                self.image_index = 0
            else:
                self.image_index = 0
        return current_images


class EnemyDirWalkByAImage:
    """
    4个方向行走 下 左 右 上
    """
    image_count = 6
    image_width = 96
    image_height = 96
    walk_dir = EnemyWalkDir.left

    def __init__(self, path_name: str, image_wide: int, image_height: int, is_loop: bool):
        """
        初始化
        :param path_name:
        :param image_wide:
        :param image_height:
        :param is_loop:
        """
        self.path_name = 'resources/images/Texture2D/boar_left_0.png'
        self.image_index = 0
        self.action_images = []
        self.left_action_images = []
        self.right_action_images = []
        self.image_wide = image_wide
        self.image_height = image_height
        self.is_loop = is_loop
        self.path_names = []
        for i in range(0, self.image_count):
            path = 'resources/images/Texture2D/boar_left_' + str(i) + '.png'
            # print(path, str(i))
            image = pygame.image.load(path)
            self.left_action_images.append(image)

        for i in range(0, self.image_count):
            path = 'resources/images/Texture2D/boar_right_' + str(i) + '.png'
            # print(path)
            image = pygame.image.load(path)
            self.path_names.append(path)
            self.right_action_images.append(image)
        self.action_images.append(self.left_action_images)
        self.action_images.append(self.right_action_images)
        # for i in range(0, 12):
        #     print(self.path_names[i])

    def get_image(self, dir) -> pygame.image:
        if dir == EnemyWalkDir.left:
            current_image = self.action_images[0][self.image_index]
        else:
            current_image = self.action_images[1][self.image_index]
        # print(self.image_index + addIndex)
        self.image_index += 1
        if self.image_index >= 5:
            if self.is_loop:
                self.image_index = 0
            else:
                self.image_index = 0
        return current_image

    def set_dir(self, dir):
        self.walk_dir = dir

    # def is_end(self) -> bool:
    #     if self.is_loop:
    #         return False
    #     else:
    #         if self.image_index == self.image_col - 1:
    #             return True
    #         else:
    #             return False


class ShootDir(enum.IntEnum):
    not_shoot = 0
    left_down = 1
    right_down = 2
    left_up = 3
    right_up = 4
    up = 5
    down = 6
