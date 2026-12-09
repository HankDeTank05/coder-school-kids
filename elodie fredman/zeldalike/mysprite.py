import pygame
from common import *
from convenience import load_sprite
from copy import deepcopy

class MySprite(pygame.sprite.Sprite):
    _draw_offset: pygame.math.Vector2
    _hitbox: pygame.Rect | None
    _hurtbox: pygame.Rect | None


    def __init__(self, path,
                 offset: pygame.math.Vector2 = pygame.math.Vector2(0,0),
                 hitbox: pygame.Rect | None = None,
                 hurtbox: pygame.Rect | None = None,
                 flip_h: bool = False,
                 flip_v: bool = False):
        super().__init__()
        self.image = pygame.transform.flip(surface=load_sprite(path=path), flip_x=flip_h, flip_y=flip_v)
        self.rect = self.image.get_rect()

        self._draw_offset = offset

        self.rect.topleft = pygame.math.Vector2(0,0)

        self._hitbox = hitbox
        self._hurtbox = hurtbox

    def draw(self, screen: pygame.Surface, draw_pos: pygame.math.Vector2) -> None:
        # draws the sprite
        screen.blit(self.image, draw_pos + self._draw_offset)

        # draws the hitbox
        if self._hitbox is not None:
            pygame.draw.rect(screen, COLOR_RED, self._hitbox, width = 1)

        # draws the hurtbox
        if self._hurtbox is not None:
            pygame.draw.rect(screen, COLOR_BLUE, self._hurtbox, width = 1)

        # draws the corner position before applying offset
        pygame.draw.circle(screen, 'gray', self.rect.topleft - self._draw_offset, 5)

    # TODO: remove the following three functions when safe

    def move_to(self, to_pos: pygame.math.Vector2) -> None:
        old_pos = deepcopy(self.rect.topleft)
        self.rect.topleft = to_pos + self._draw_offset
        delta = pygame.math.Vector2(self.rect.topleft) - pygame.math.Vector2(old_pos)

        if self._hitbox is not None:
            self._hitbox.move_ip(delta)

        if self._hurtbox is not None:
            self._hurtbox.move_ip(delta)

    def set_x(self, new_x: float) -> None:
        pass

    def set_y(self, new_y: float) -> None:
        pass

