import os
import pygame
from copy import deepcopy
from common import *
from gamemath import tiles_to_pixels
from convenience import load_sprite
from sprite_data import load_my_sprite
from mysprite import MySprite
from gameobject import GameObject

class Player(GameObject):
    _sprites: dict[str, list[MySprite]]
    _anim_frame: int
    _anim_frame_time: float
    _anim_name: str
    _speed: int
    _current_screen: pygame.math.Vector2

    def __init__(self):
        super().__init__()
        # self.rect = pygame.Rect(
        #     pygame.math.Vector2(0,0), # this is in px, not tiles
        #     pygame.math.Vector2(TILE_WIDTH_PX, TILE_HEIGHT_PX)
        # )
        self._sprites = {
            'walk up': [
                load_my_sprite('walk up 0'),
                load_my_sprite('walk up 1')
            ],
            'walk down': [
                load_my_sprite('walk down 0'),
                load_my_sprite('walk down 1')
            ],
            'walk left': [
                load_my_sprite('walk left 0'),
                load_my_sprite('walk left 1')
            ],
            'walk right': [
                load_my_sprite('walk right 0'),
                load_my_sprite('walk right 1')
            ],
            'sword up': [
                load_my_sprite('sword up 0'),
                load_my_sprite('sword up 1'), 
                load_my_sprite('sword up 2'),
                load_my_sprite('sword up 3')
                ],
            'sword down': [
                load_my_sprite('sword down 0'),
                load_my_sprite('sword down 1'), 
                load_my_sprite('sword down 2'),
                load_my_sprite('sword down 3')
            ],
            'sword left': [
                load_my_sprite('sword left 0'),
                load_my_sprite('sword left 1'), 
                load_my_sprite('sword left 2'),
                load_my_sprite('sword left 3')
            ],
            'sword right': [
                load_my_sprite('sword right 0'),
                load_my_sprite('sword right 1'), 
                load_my_sprite('sword right 2'),
                load_my_sprite('sword right 3')
            ]
        }
        self._anim_frame = 0
        self._anim_frame_time = 0
        self._anim_name = 'walk down'
        self.image = self._sprites[self._anim_name][self._anim_frame]
        self._speed = PLAYER_SPEED 
        self._current_screen = pygame.math.Vector2(0,0)
    
    # gameobject functions

    def update(self, frame_time: float, keys):
        # note: delta means change
        pos_delta = pygame.math.Vector2(0,0)
        
        # used to detect anim change
        prev_anim_name = deepcopy(self._anim_name)

        #calculate movement
        if keys[pygame.K_UP]:
            pos_delta.y -= 1
            self._anim_name = 'walk up'
        if keys[pygame.K_DOWN]:
            pos_delta.y += 1
            self._anim_name = 'walk down'       
        if keys[pygame.K_LEFT]:
            pos_delta.x -= 1
            self._anim_name = 'walk left'
        if keys[pygame.K_RIGHT]:
            pos_delta.x += 1
            self._anim_name = 'walk right'

        if prev_anim_name != self._anim_name: # if the anim has changed...
            self._anim_frame = 0              # restart the animation at the first frame...
            self._anim_frame_time = 0         # and reset the frame timer.

        if pos_delta.length_squared() > 0:                                  # if player is moving...
            self._anim_frame_time += frame_time                             # ...advance frame timer.
            if self._anim_frame_time >= PLAYER_ANIM_MAX_FRAME_TIME:         # if it is time to switch to the next frame...
                self._anim_frame += 1                                       # ...make it the next frame...
                self._anim_frame_time -= PLAYER_ANIM_MAX_FRAME_TIME         # ...and decrease the timer by the maximum frame time.
                if self._anim_frame >= len(self._sprites[self._anim_name]): # if frame number is too large...
                    self._anim_frame = 0                                    # ... reset the animation to the first frame.
        
        self.image = self._sprites[self._anim_name][self._anim_frame]

        # fix diagonal movement
        if pos_delta.x != 0 and pos_delta.y != 0:
            pos_delta = pos_delta.normalize()
        
        # move player
        # self.rect.move_ip(pos_delta * self._speed * frame_time)
        self.pos += pos_delta * self._speed * frame_time

        # stay on screen
        if self.left < SCREEN_RECT.left:
            self.left = SCREEN_RECT.left
        elif self.right > SCREEN_RECT.right:
            self.right = SCREEN_RECT.right
        
        if self.top < SCREEN_RECT.top:
            self.top = SCREEN_RECT.top
        elif self.bottom > SCREEN_RECT.bottom:
            self.bottom = SCREEN_RECT.bottom
                    
    def draw(self, screen: pygame.Surface):
        # pygame.draw.rect(screen, (0,255,0), self.rect, width=1) # makes rectangle around player
        screen.blit(self.__image, ) # puts sprite on screen
    

    # accessors

    def get_current_screen(self) -> pygame.math.Vector2:
        return self._current_screen

    # mutators

    def spawn_at_tile(self, tile_pos: pygame.math.Vector2):
        # self.__image.move_to(tiles_to_pixels(tile_pos=tile_pos))
        px_pos = tiles_to_pixels(tile_pos=tile_pos)
        self.pos = px_pos

    def screen_trans_left(self) -> None:
        self._current_screen.x -= 1
        self.rect.x = SCREEN_WIDTH - TILE_WIDTH_PX - SCREEN_TRANS_BOX_SIZE

    def screen_trans_right(self) -> None:
        self._current_screen.x += 1
        self.rect.x = 0 + SCREEN_TRANS_BOX_SIZE

    def screen_trans_up(self)-> None:
        self._current_screen.y -= 1
        self.rect.y = SCREEN_HEIGHT - TILE_HEIGHT_PX - SCREEN_TRANS_BOX_SIZE
  
    def screen_trans_down(self) -> None:
        self._current_screen.y += 1
        self.rect.y = 0 + SCREEN_TRANS_BOX_SIZE

    def set_current_screen(self, current_screen: pygame.math.Vector2) -> None:
        self._current_screen = current_screen