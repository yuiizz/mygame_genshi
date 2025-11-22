import pygame

from actor import WalkDir, DirWalkByAImage, EnemyWalkDir, EnemyDirWalkByAImage, KillImage


class Kill(pygame.sprite.Sprite):
    def __init__(self, x, y, dir,current_surface):
        super(Kill, self).__init__()
        self.image_width = 58
        self.image_height = 53
        self.image_count = 4
        self.num = 0
        self.pos_x = x
        self.pos_y = y
        self.dir = dir
        self.score = 0
        self.current_surface = current_surface
        off_x = 0
        off_y = 0
        if self.dir == WalkDir.up or self.dir == WalkDir.stand_up:
            off_x += 0
            off_y -= 30
        elif self.dir == WalkDir.down or self.dir == WalkDir.stand_down:
            off_x += 0
            off_y += 30
        elif self.dir == WalkDir.left:
            off_x -= 30
            off_y += 0
        elif self.dir == WalkDir.right:
            off_x += 50
            off_y += 0
        self.rect = pygame.Rect(self.pos_x+off_x, self.pos_y+off_y+20, 40, 40)

        #print(len(obstacle_group))
        # 0 下 1 左  2 上 3 右

    def set_status(self, status: str):
        pass

    def draw(self, surface: pygame.Surface, view_x: int, view_y: int):
        """
        加未处理窗口移动时
        """
        if self.num >= self.image_count - 1:
            return
        surface.blit(self.action_images[self.num], (self.pos_x - view_x, self.pos_y - view_y))
        # pygame.draw.rect(surface, pygame.Color(255, 0, 0),
        #                  (self.pos_x - view_x , self.pos_y - view_y ,
        #                   30, 30), 1)

    def set_pos(self, x, y):
        self.pos_x = x
        self.pos_y = y
        self.rect = pygame.Rect(self.pos_x + 15, self.pos_y + 60, 20, 10)

