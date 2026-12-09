import random
import pygame
from common import *

# SNAKE STUFF
segments=22
seg_size = 48 # size of the square

speed=6
seg_list=[]
mouth_rect=None

moves=[]

colors=[]
head_color = SNAKE_HEAD_COLOR
tail_color = SNAKE_TAIL_COLOR
for i in range(segments):
    seg_list.append(pygame.Rect(0,0,seg_size,seg_size))
    moves.append(pygame.math.Vector2(0,0))
    colors.append(head_color.lerp(tail_color, i/segments))

def update_snake() -> None:
    # move the snake
    keys=pygame.key.get_pressed()
    new_move=pygame.math.Vector2(0,0)
    if keys[pygame.K_UP]:
        new_move.y-=speed
    if keys[pygame.K_DOWN]:
        new_move.y+=speed
    if keys[pygame.K_LEFT]:
        new_move.x-=speed
    if keys[pygame.K_RIGHT]:
        new_move.x+=speed

    if new_move.length_squared()>0:
        new_move.normalize_ip()
        moves.insert(0,new_move)
        old_move=moves.pop()

        # player[0].move_ip(move.x,move.y) 
        for i in range(len(seg_list)):
            move=moves[i]*speed
            segment=seg_list[i]
            segment.move_ip(move.x,move.y)

            if segment.left<0:
                segment.left=0
            if segment.top<0:
                segment.top=0
            if segment.bottom>=HEIGHT:
                segment.bottom=HEIGHT-1
            if segment.right>=WIDTH:
                segment.right=WIDTH-1

        # check for collision with food    

def draw_snake() -> None:
    global mouth_rect
    # draw the segments
    for i in range(len(seg_list)-1, -1, -1):
        # pygame.draw.rect(screen, colors[i], player[i])
        pygame.draw.circle(screen, colors[i],seg_list[i].center,seg_list[i].width/2)

    # draw the face
    face_center = pygame.math.Vector2(seg_list[0].center)
    pygame.draw.circle(screen, SNAKE_FACE_COLOR, face_center+pygame.math.Vector2(12,-12),5)
    pygame.draw.circle(screen, SNAKE_FACE_COLOR, face_center+pygame.math.Vector2(-12,-12),5)
    mouth_rect=pygame.draw.arc(screen, SNAKE_FACE_COLOR, seg_list[0].scale_by(0.65),225*(3.14/180),315*(3.14/180),width=2)




class Segment:
    _pos: pygame.math.Vector2
    _color: pygame.Color
    _r:int

    def __init__(self, start_paws, color,radius):
        self._pos=start_paws
        self._color=color
        self._r=radius

    @property
    def pos(self):
        return self._pos

    @property
    def r(self):
        return self._r

    @property
    def rect(self):
        rr = pygame.math.Vector2(self.r,self.r)
        return pygame.Rect(self.pos - rr,
                           rr*2)

    def move(self, movement: pygame.math.Vector2, stay_onscreen):
        self._pos += movement
        if stay_onscreen==True:
            # the somewhere code 
            # make sure it stays onscreen
            if self.pos.y<self._r: 
                self.pos.y=self._r
            elif self.pos.y>=HEIGHT-self._r:
                self.pos.y=HEIGHT-self._r-1
            if self.pos.x<self._r: 
                self.pos.x=self._r
            elif self.pos.x>=WIDTH-self._r:
                self.pos.x=WIDTH-self._r-1

    def draw(self,screen,radius):
        pygame.draw.circle(screen,self._color,self._pos,self._r)

class Snake:
    _speed: int
    _seg_size: int
    _seg_list: list[Segment]
    _color_list: list[pygame.Color]
    _next_color_i: int
    _color_i_delta: int
    _move_list: list[pygame.math.Vector2]
    # _hitbox: pygame.Rect | None
    _head_color: pygame.Color
    _tail_color: pygame.Color
    _face_color: pygame.Color

    def __init__(self, start_x, start_y, head_color, tail_color, face_color, speed, starting_length = 20):
        self._speed=speed
        self._seg_size=48
        self._seg_list=[]
        self._color_list = []
        self._next_color_i = 0
        self._color_i_delta = 1
        self._head_color=head_color
        self._tail_color=tail_color
        self._face_color=face_color
        for i in range(starting_length):
            # add the color to the list
            self._color_list.append(self._head_color.lerp(self._tail_color, i/starting_length))
            # create the segment with the newly created color
            new_seg=Segment(pygame.math.Vector2(start_x, start_y), self._color_list[self._next_color_i],self._seg_size // 2)
            # add the segment to the segment list
            self._seg_list.append(new_seg)
            # increment the next color index
            self._next_color_i += 1
        self._move_list=[]
        # self._hitbox = None

    @property
    def size(self):
        return len(self._seg_list)

    @property
    def hitbox(self):
        if len(self._seg_list)>0:
            return self._seg_list[0].rect
        else:
            return None

    @property
    def hurtboxes(self):
        h_boxes=[]
        for seg in self._seg_list:
            h_boxes.append(seg.rect)
        return h_boxes

    @property
    def head(self):
        return self._seg_list[0]

    @property
    def tail(self):
        return self._seg_list[-1]

    @property
    def head_color(self):
        return self._head_color

    def draw (self,screen):
        # drawing the segments
        for i in range(len(self._seg_list)-1,-1,-1):
            seg=self._seg_list[i]
            seg.draw(screen,self._seg_size)

        # drawing the face that henry ruined
        face_center = self._seg_list[0].pos
        face_rect = pygame.Rect(face_center.x - self._seg_size // 2, face_center.y - self._seg_size // 2, self._seg_size, self._seg_size)
        pygame.draw.circle(screen, self._face_color, face_center+pygame.math.Vector2(12,-12),5)
        pygame.draw.circle(screen, self._face_color, face_center+pygame.math.Vector2(-12,-12),5)
        # self._hitbox=pygame.draw.arc(screen, self._face_color, face_rect.scale_by(0.65), 225*(3.14/180), 315*(3.14/180), width=2)
        pygame.draw.arc(screen, self._face_color, face_rect.scale_by(0.65), 225*(3.14/180), 315*(3.14/180), width=2)
        text_surf=TEXT_FONT.render(str(len(self._seg_list)), False, 'black')
        text_rect=text_surf.get_rect()
        text_rect.midbottom=face_rect.midtop
        screen.blit(text_surf,text_rect)

    def add_seg(self, seg_count = 1):
        for seg_num in range(seg_count):
            if self._next_color_i >= len(self._color_list) or self._next_color_i < 0:
                self._color_i_delta *= -1
                self._next_color_i += 2 * self._color_i_delta
            tail_pos = self._seg_list[-1].pos
            if len(self._move_list) > 0:
                last_move = self._move_list[-1]
            else:
                last_move = pygame.math.Vector2(0, 0)
            new_seg=Segment(tail_pos + -last_move * self._speed, self._color_list[self._next_color_i], self._seg_size // 2)
            self._seg_list.append(new_seg)
            self._move_list.append(pygame.math.Vector2(0, 0))
            self._next_color_i += self._color_i_delta

    def remove_segs(self, seg_index):
        assert(0 <= seg_index < len(self._seg_list))
        removed_segs = self._seg_list[seg_index:]
        self._seg_list = self._seg_list[:seg_index]
        self._move_list = self._move_list[:seg_index]
        food_spots = []
        for seg in removed_segs:
            food_spots.append(seg.pos)
        return food_spots


class SnakePlayer(Snake):
    _controls: dict[str, int]

    def __init__(self, start_x, start_y, head_color, tail_color, face_color, up_ctrl, down_ctrl, left_ctrl, right_ctrl, starting_length = 20):
        super().__init__(start_x=start_x, start_y=start_y,
                         head_color=head_color, tail_color=tail_color, face_color=face_color,
                         speed=PLAYER_SNAKE_SPEED,
                         starting_length=starting_length)
        self._controls = {
            'up': up_ctrl,
            'down': down_ctrl,
            'left': left_ctrl,
            'right': right_ctrl
        }

    def update(self, keys):
        new_move=pygame.math.Vector2(0,0)
        if keys[self._controls['up']]:
            new_move.y-=speed
        if keys[self._controls['down']]:
            new_move.y+=speed
        if keys[self._controls['left']]:
            new_move.x-=speed
        if keys[self._controls['right']]:
            new_move.x+=speed

        if new_move.length_squared()>0:
            new_move.normalize_ip()

            self._move_list.insert(0, new_move)
            if len(self._move_list) > len(self._seg_list):
                self._move_list.pop()
            
            for i in range(len(self._move_list)):
                self._seg_list[i].move(self._move_list[i]*self._speed, stay_onscreen=True)

class SnakeCpu(Snake):
    _move_dir: pygame.math.Vector2

    def __init__(self):
        side=random.randint(0, 3)
        if side==0: # left side
            start_x=0
            start_y=random.randint(0,HEIGHT-1)
            self._move_dir=pygame.math.Vector2(1,0)
        elif side==1: # right side
            start_x=WIDTH-1
            start_y=random.randint(0,HEIGHT-1)
            self._move_dir=pygame.math.Vector2(-1,0)
        elif side==2: # bottom edge
            start_x=random.randint(0,WIDTH-1)
            start_y=HEIGHT-1
            self._move_dir=pygame.math.Vector2(0,-1)
        elif side==3: # top edge
            start_x=random.randint(0,WIDTH-1)
            start_y=0
            self._move_dir=pygame.math.Vector2(0,1)
        rando_head_color=pygame.Color(random.randint(0,255),random.randint(0,255),random.randint(0,255))
        rando_tail_color=pygame.Color(random.randint(0,255),random.randint(0,255),random.randint(0,255))
        rando_face_color=pygame.Color(random.randint(0,255),random.randint(0,255),random.randint(0,255))
        super().__init__(start_x=start_x, start_y=start_y,
                         head_color=rando_head_color, tail_color=rando_tail_color, face_color=rando_face_color,
                         speed=CPU_SNAKE_SPEED,
                         starting_length=CPU_SNAKE_STARTING_LENGTH)

    def update(self):
        assert(self._move_dir.length_squared()>0)

        self._move_list.insert(0,self._move_dir)
        if len(self._move_list) > len(self._seg_list):
            self._move_list.pop()
            
        for i in range(len(self._move_list)):
            self._seg_list[i].move(self._move_list[i]*self._speed, stay_onscreen=False)

        

def seg_collide(seg1, seg2):
    dist = seg2.pos - seg1.pos
    if dist.length() < seg1.r + seg2.r:
        return True
    else: 
        return False