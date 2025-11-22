import pygame

from actor import WalkDir, DirWalkByAImage, EnemyWalkDir, EnemyDirWalkByAImage
from actor.main_character import MainCharacter


class Enemy(pygame.sprite.Sprite):
    hp = 90
    name = '野猪'
    pos_x = 100
    pos_y = 100
    image_width = 96
    image_height = 96
    current_status = "boy"
    boy_base_action = None
    army_base_action = None
    dir = WalkDir.down

    def __init__(self, x, y, image_path: str):
        super(Enemy, self).__init__()
        self.kill_base_action = EnemyDirWalkByAImage(image_path,
                                                     self.image_width, self.image_height, True)
        self.current_action = self.kill_base_action
        self.pos_x = x
        self.pos_y = y
        self.rect = pygame.Rect(self.pos_x + 15, self.pos_y, 50, 50)

    # 0 下 1 左  2 右 3 上
    def run(self, down_flag, key_list, obstacle_group: pygame.sprite.Group, move_x, move_y, main_character):
        off_x = 0
        off_y = 0
        # print("move_x:", move_x, "move_y:", move_y)
        # print("self_x:",self.pos_x,"self_y:",self.pos_y)
        if self.pos_x > move_x:
            self.dir = EnemyWalkDir.left
            if self.pos_x - move_x > 50:
                off_x -= 5

        else:
            self.dir = EnemyWalkDir.right
            if move_x - self.pos_x > 50:
                off_x += 5

        if self.pos_y > move_y:
            if self.pos_y - move_y > 5:
                off_y -= 5
        else:
            if move_y - self.pos_y > 5:
                off_y += 5
        temp_rect = self.rect
        self.rect = self.rect.move(off_x, off_y)

        # collidate_list_1 = pygame.sprite.spritecollide(self, obstacle_group, False)
        collidate_list_2 = pygame.sprite.collide_rect(self, main_character)
        #print(len(obstacle_group))
        if  collidate_list_2:
            self.rect = temp_rect
            # print("ture")
        else:
            self.pos_x += off_x
            self.pos_y += off_y
            # print("self.pos_y += off_y",self.pos_y + off_y)
            # print("加了")
        # 0 下 1 左  2 上 3 右
        # print("pos_x:",self.pos_x,"pos_y:",self.pos_y)
        # print('off_x:',off_x,"off_y:",off_y,len(collidate_list))

    def set_status(self, status: str):
        self.current_status = status
        if self.current_status == "boy":
            self.current_action = self.boy_base_action
        else:
            self.current_action = self.army_base_action

    def draw(self, surface: pygame.Surface, x: int, y: int):
        """
        加未处理窗口移动时
        """
        current_image = self.current_action.get_image(self.dir)
        surface.blit(current_image, (self.pos_x - x, self.pos_y - y))
        # pygame.draw.rect(surface, pygame.Color(255, 255, 0),
        #                  (self.pos_x - x + 15, self.pos_y - y + 10,
        #                   50, 50), 1)

    def set_pos(self, x, y):
        self.pos_x = x
        self.pos_y = y
        self.rect = pygame.Rect(self.pos_x + 15, self.pos_y + 60, 20, 10)

    def kill(self):
        super().kill()
