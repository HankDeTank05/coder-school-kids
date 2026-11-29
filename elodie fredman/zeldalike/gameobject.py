import pygame
import mysprite
from copy import deepcopy

class GameObject:
    # needs a pygame.Surface to draw
    __image: mysprite.MySprite
    __pos: pygame.math.Vector2

    def __init__(self):
        # print('GameObject constructor')
        self.pos = pygame.math.Vector2(0,0)

    # image

    @property
    def image(self) -> mysprite.MySprite:
        return deepcopy(self.__image)

    @image.setter
    def image(self, new_img: mysprite.MySprite) -> None:
        self.__image = new_img

    # pos

    @property
    def pos(self) -> pygame.math.Vector2:
        return self.__pos

    @pos.setter
    def pos(self, new_pos: pygame.math.Vector2) -> None:
        self.__pos = new_pos

    # left

    @property
    def left(self) -> int:
        return self.__image.rect.left

    @left.setter
    def left(self, new_left: int) -> None:
        self.__image.rect.left = new_left

    # right

    @property
    def right(self) -> int:
        return self.__image.rect.right

    @right.setter
    def right(self, new_right: int) -> None:
        self.__image.rect.right = new_right

    # top

    @property
    def top(self) -> int:
        return self.__image.rect.top

    @top.setter
    def top(self, new_top: int) -> None:
        self.__image.rect.top = new_top

    # bottom

    @property
    def bottom(self) -> int:
        return self.__image.rect.bottom

    @bottom.setter
    def bottom(self, new_bottom: int) -> None:
        self.__image.rect.bottom = new_bottom

    # x

    @property
    def x(self) -> float:
        return self.pos.x

    @x.setter
    def x(self, new_x: float) -> None:
        self.pos.x = new_x

    # y

    @property
    def y(self) -> float:
        return self.pos.y

    @y.setter
    def y(self, new_y: float) -> None:
        self.pos.y = new_y

    # gameobject functions
    
    def update(self, frame_time: float):
        assert(False)

    def draw(self, screen: pygame.Surface):
        self.__image.draw(screen=screen, draw_pos=self.__pos)
