import pygame
import sys
import random
from pygame.math import Vector2




pygame.display.set_caption("Snake Game")

def fail_screen(self):
    screen.fill((0,0,0))
    font = pygame.font.Font(None, 74)
    text = font.render("Game Over", True, (255, 0, 0))
    text_rect = text.get_rect(center=(cell_number * cell_size // 2, cell_number * cell_size // 2))
    screen.blit(text, text_rect)
    self.score_death()
    pygame.display.flip()
    pygame.time.wait(900)  
    pygame.quit()
    sys.exit()
    
    
    
    
class START_SCREEN:
    def __init__(self):
        self.start_draw_elements()
        
        

    def start_draw_elements(self):
        self.start_screen_display()
        self.play_button()

        
    def play_button(self):
        play_button_rect = pygame.Rect(400,400,80,20)
        pygame.draw.rect(screen, (255, 0, 0), play_button_rect)
        
        
        
    
    def start_screen_display(self):
        screen.blit(start_screen_image, (0, 0))

    
    
    
class EXPLOSION:

    def __init__(self, pos):

        self.pos = pos

        self.frame = 0

        self.frame_speed = 1.5

        self.finished = False


    def update(self):

        self.frame += self.frame_speed

        if self.frame >= len(explosion_frames):

            self.finished = True

            self.frame = len(explosion_frames) - 1


    def draw(self):

        image = explosion_frames[int(self.frame)]

        explosion_rect = pygame.Rect(
            int(self.pos.x * cell_size),
            int(self.pos.y * cell_size),
            cell_size,
            cell_size
        )

        screen.blit(image, explosion_rect)
    
    
    
    

class SNAKE:
    def __init__(self):
        self.body = [Vector2(7,10), Vector2(6,10), Vector2(5,10)]
        self.direction = Vector2(1,0)
        self.new_block = False
        
        self.head_up = pygame.image.load('Graphics/head_up.png').convert_alpha()
        self.head_down = pygame.image.load('Graphics/head_down.png').convert_alpha()
        self.head_left = pygame.image.load('Graphics/head_left.png').convert_alpha()
        self.head_right = pygame.image.load('Graphics/head_right.png').convert_alpha()
        self.tail_up = pygame.image.load('Graphics/tail_up.png').convert_alpha()
        self.tail_down = pygame.image.load('Graphics/tail_down.png').convert_alpha()
        self.tail_left = pygame.image.load('Graphics/tail_left.png').convert_alpha()
        self.tail_right = pygame.image.load('Graphics/tail_right.png').convert_alpha()
        self.body_vertical = pygame.image.load('Graphics/body_vertical.png').convert_alpha()
        self.body_horizontal = pygame.image.load('Graphics/body_horizontal.png').convert_alpha()
        self.body_tr = pygame.image.load('Graphics/body_topright.png').convert_alpha()
        self.body_tl = pygame.image.load('Graphics/body_topleft.png').convert_alpha()
        self.body_br = pygame.image.load('Graphics/body_bottomright.png').convert_alpha()
        self.body_bl = pygame.image.load('Graphics/body_bottomleft.png').convert_alpha()
        
        
    def draw_snake(self):
        self.update_head_graphics()
        self.update_tail_graphics()
        
        
        for index,block in enumerate(self.body):
            x_pos = int(block.x * cell_size)
            y_pos = int(block.y * cell_size)
            block_rect = pygame.Rect(x_pos,y_pos,cell_size,cell_size)
            
            if index == 0:
                screen.blit(self.head,block_rect)
            elif index == len(self.body) - 1:
                screen.blit(self.tail,block_rect)
            else:
                previous_block = self.body[index + 1] - block
                next_block = self.body[index - 1] - block
                if previous_block.x == next_block.x:
                    screen.blit(self.body_vertical,block_rect)
                elif previous_block.y == next_block.y:
                    screen.blit(self.body_horizontal,block_rect)
                else:
                    if previous_block.x == -1 and next_block.y == -1 or previous_block.y == -1 and next_block.x == -1:
                        screen.blit(self.body_tl,block_rect)
                    elif previous_block.x == -1 and next_block.y == 1 or previous_block.y == 1 and next_block.x == -1:
                        screen.blit(self.body_bl,block_rect)
                    elif previous_block.x == 1 and next_block.y == -1 or previous_block.y == -1 and next_block.x == 1:
                        screen.blit(self.body_tr,block_rect)
                    elif previous_block.x == 1 and next_block.y == 1 or previous_block.y == 1 and next_block.x == 1:
                        screen.blit(self.body_br,block_rect)
               
            
    def update_head_graphics(self):
        head_relation = self.body[1] - self.body[0]
        if head_relation == Vector2(1,0): self.head = self.head_left
        elif head_relation == Vector2(-1,0): self.head = self.head_right
        elif head_relation == Vector2(0,1): self.head = self.head_up
        elif head_relation == Vector2(0,-1): self.head = self.head_down  
    
    def update_tail_graphics(self):
        tail_relation = self.body[-2] - self.body[-1]
        if tail_relation == Vector2(1,0): self.tail = self.tail_left
        elif tail_relation == Vector2(-1,0): self.tail = self.tail_right
        elif tail_relation == Vector2(0,1): self.tail = self.tail_up
        elif tail_relation == Vector2(0,-1): self.tail = self.tail_down   
            
            
            
    
    def move_snake(self):
        if self.new_block == True:
            body_copy = self.body[:]
            body_copy.insert(0,body_copy[0] + self.direction)
            self.body = body_copy[:]
            self.new_block = False
        else:
            body_copy = self.body[:-1]
            body_copy.insert(0,body_copy[0] + self.direction)
            self.body = body_copy[:]
            
    
    def add_block(self):
        self.new_block = True

        

class MAIN:
    def __init__(self):
        self.snake = SNAKE()
        self.fruit = FRUIT()
        self.bomb1 = BOMB1()
        self.bomb2 = BOMB2()
        self.bomb3 = BOMB3()
        self.bomb4 = BOMB4()
        self.bomb5 = BOMB5()

        self.explosions = []


    def update(self):
        self.snake.move_snake()
        self.check_collision()
        self.check_fail()
        self.bomb_collision()
        self.lives_check()
        self.bomb_pineapple()
        self.bomb_bomb()
        for explosion in self.explosions:
            explosion.update()

        self.explosions = [
            explosion
            for explosion in self.explosions
            if not explosion.finished
        ]


    def draw_elements(self):
        self.draw_grass()
        self.fruit.draw_fruit()

        self.bomb1.draw_bomb1()
        self.bomb2.draw_bomb2()
        self.bomb3.draw_bomb3()
        self.bomb4.draw_bomb4()
        self.bomb5.draw_bomb5()
        self.snake.draw_snake()

        for explosion in self.explosions:
            explosion.draw()

        self.draw_score()
        self.draw_lives()


    def check_collision(self):
        if self.fruit.pos == self.snake.body[0]:
            for x in range(1):
                sound_munch.play()
                self.fruit.randomize()
                self.snake.add_block()

                global score
                score += 1

                self.bomb1.randomize()
                self.bomb2.randomize()
                self.bomb3.randomize()
                self.bomb4.randomize()
                self.bomb5.randomize()


    def check_fail(self):
        if not 0 <= self.snake.body[0].x < cell_number or not 0 <= self.snake.body[0].y < cell_number:
            global lives
            fail_screen(self)

        for block in self.snake.body[1:]:
            if block == self.snake.body[0]:
                lives = lives - 1


    def draw_score(self):
        font = pygame.font.Font(None, 35)

        text = font.render(str(score), True, (0, 0, 0))
        text_rect = text.get_rect(center=(100, 20))
        screen.blit(text, text_rect)

        font = pygame.font.Font(None, 35)

        text = font.render("Score:", True, (0, 0, 0))
        text_rect = text.get_rect(center=(50, 20))
        screen.blit(text, text_rect)
        
    def draw_grass(self):
        for row in range(cell_number):
            for col in range(cell_number):
                grass_rect = pygame.Rect(
                    col * cell_size,
                    row * cell_size,
                    cell_size,
                    cell_size
                )
                if (row + col) % 2 == 0:
                    screen.blit(light_grass, grass_rect)
                else:
                    screen.blit(dark_grass, grass_rect)
        
    def score_death(self):
        font = pygame.font.Font(None, 35)

        text = font.render(str(score), True, (255, 0, 0))
        text_rect = text.get_rect(center=(425, 450))
        screen.blit(text, text_rect)

        font = pygame.font.Font(None, 35)

        text = font.render("Score:", True, (255, 0, 0))
        text_rect = text.get_rect(center=(375, 450))
        screen.blit(text, text_rect)


    def bomb_pineapple(self):

        if self.fruit.pos == self.bomb1.pos:
            self.bomb1.randomize()

        if self.fruit.pos == self.bomb2.pos:
            self.bomb2.randomize()

        if self.fruit.pos == self.bomb3.pos:
            self.bomb3.randomize()

        if self.fruit.pos == self.bomb4.pos:
            self.bomb4.randomize()

        if self.fruit.pos == self.bomb5.pos:
            self.bomb5.randomize()

    def bomb_collision(self):
        global sound_bomb
        global lives

        if self.bomb1.pos == self.snake.body[0]:

            self.explosions.append(
                EXPLOSION(self.bomb1.pos)
            )
            sound_bomb.play()
            self.bomb1.randomize()

            lives = lives - 1


        if self.bomb2.pos == self.snake.body[0]:

            self.explosions.append(
                EXPLOSION(self.bomb2.pos)
            )
            sound_bomb.play()
            self.bomb2.randomize()

            lives = lives - 1


        if self.bomb3.pos == self.snake.body[0]:

            self.explosions.append(
                EXPLOSION(self.bomb3.pos)
            )
            sound_bomb.play()
            self.bomb3.randomize()

            lives = lives - 1


        if self.bomb4.pos == self.snake.body[0]:

            self.explosions.append(
                EXPLOSION(self.bomb4.pos)
            )
            sound_bomb.play()
            self.bomb4.randomize()

            lives = lives - 1


        if self.bomb5.pos == self.snake.body[0]:

            self.explosions.append(
                EXPLOSION(self.bomb5.pos)
            )
            sound_bomb.play()

            self.bomb5.randomize()

            lives = lives - 1
            

    def lives_check(self):

        global lives
        global heart1_dissapear
        global heart2_dissapear
        global heart3_dissapear

        if lives == 0:
            fail_screen(self)

        if lives == 2:
            heart1_dissapear = True

        if lives == 1:
            heart2_dissapear = True

        if lives == 0:
            heart3_dissapear = True


    def draw_lives(self):

        global heart1_dissapear
        global heart2_dissapear
        global heart3_dissapear

        if heart1_dissapear == False:
            heart_rect = heart1.get_rect(center=(775, 15))
            screen.blit(heart1, heart_rect)

        if heart2_dissapear == False:
            heart_rect = heart2.get_rect(center=(750, 15))
            screen.blit(heart2, heart_rect)

        if heart3_dissapear == False:
            heart_rect = heart3.get_rect(center=(725, 15))
            screen.blit(heart3, heart_rect)
    
    def bomb_bomb(self):

        if self.bomb1.pos == self.bomb2.pos:
            self.bomb2.randomize()

        if self.bomb1.pos == self.bomb3.pos:
            self.bomb3.randomize()

        if self.bomb1.pos == self.bomb4.pos:
            self.bomb4.randomize()

        if self.bomb1.pos == self.bomb5.pos:
            self.bomb5.randomize()

        if self.bomb2.pos == self.bomb3.pos:
            self.bomb3.randomize()

        if self.bomb2.pos == self.bomb4.pos:
            self.bomb4.randomize()

        if self.bomb2.pos == self.bomb5.pos:
            self.bomb5.randomize()

        if self.bomb3.pos == self.bomb4.pos:
            self.bomb4.randomize()

        if self.bomb3.pos == self.bomb5.pos:
            self.bomb5.randomize()

        if self.bomb4.pos == self.bomb5.pos:
            self.bomb5.randomize()
            
    
class FRUIT:
    def __init__(self):
        self.randomize()
        
    def draw_fruit(self):
        fruit_rect = pygame.Rect(int(self.pos.x * cell_size), int(self.pos.y * cell_size), cell_size, cell_size)
        screen.blit(pineapple,fruit_rect)
        
        #pygame.draw.rect(screen,(126,166,114),fruit_rect)
    
    def randomize(self):
        self.x = random.randint(0,cell_number - 1)
        self.y = random.randint(0,cell_number - 1)
        self.pos = pygame.math.Vector2(self.x, self.y)

class BOMB1:
    def __init__(self):
        self.randomize()
    
    def draw_bomb1(self):
        bomb_rect = pygame.Rect(int(self.pos.x * cell_size), int(self.pos.y * cell_size), cell_size, cell_size)
        screen.blit(bomb1,bomb_rect)
    
    def randomize(self):
        self.x = random.randint(0,cell_number - 1)
        self.y = random.randint(0,cell_number - 1)
        self.pos = pygame.math.Vector2(self.x, self.y)


class BOMB2:
    def __init__(self):
        self.randomize()
    
    def draw_bomb2(self):
        bomb_rect = pygame.Rect(int(self.pos.x * cell_size), int(self.pos.y * cell_size), cell_size, cell_size)
        screen.blit(bomb2,bomb_rect)
    
    def randomize(self):
        self.x = random.randint(0,cell_number - 1)
        self.y = random.randint(0,cell_number - 1)
        self.pos = pygame.math.Vector2(self.x, self.y)
        

class BOMB3:
    def __init__(self):
        self.randomize()
    
    def draw_bomb3(self):
        bomb_rect = pygame.Rect(int(self.pos.x * cell_size), int(self.pos.y * cell_size), cell_size, cell_size)
        screen.blit(bomb3,bomb_rect)
    
    def randomize(self):
        self.x = random.randint(0,cell_number - 1)
        self.y = random.randint(0,cell_number - 1)
        self.pos = pygame.math.Vector2(self.x, self.y)



class BOMB4:
    def __init__(self):
        self.randomize()
    
    def draw_bomb4(self):
        bomb_rect = pygame.Rect(int(self.pos.x * cell_size), int(self.pos.y * cell_size), cell_size, cell_size)
        screen.blit(bomb4,bomb_rect)
    
    def randomize(self):
        self.x = random.randint(0,cell_number - 1)
        self.y = random.randint(0,cell_number - 1)
        self.pos = pygame.math.Vector2(self.x, self.y)



class BOMB5:
    def __init__(self):
        self.randomize()
    
    def draw_bomb5(self):
        bomb_rect = pygame.Rect(int(self.pos.x * cell_size), int(self.pos.y * cell_size), cell_size, cell_size)
        screen.blit(bomb5,bomb_rect)
    
    def randomize(self):
        self.x = random.randint(0,cell_number - 1)
        self.y = random.randint(0,cell_number - 1)
        self.pos = pygame.math.Vector2(self.x, self.y)
        

pygame.init()

cell_size = 40
cell_number = 20
screen = pygame.display.set_mode((cell_number * cell_size , cell_number * cell_size))
clock = pygame.time.Clock()
score = 0
lives  = 3

pygame.mixer.init()
sound_bomb = pygame.mixer.Sound('Sound/Explosion_sound.mp3')
game_music = pygame.mixer.Sound('Sound/Game_music1.mp3')
sound_munch = pygame.mixer.Sound('Sound/sound_crunch.wav')

game_music.play(-1)
sound_bomb.set_volume(1.0)
game_music.set_volume(0.2)
sound_munch.set_volume(1.0)




heart1_dissapear = False
heart2_dissapear = False
heart3_dissapear = False



blackheart = pygame.image.load('Graphics/black.png').convert_alpha()
sprite_sheet = pygame.image.load('Graphics/Explosion.png').convert_alpha()
pineapple = pygame.image.load('Graphics/pineapple.png').convert_alpha()
bomb1 = pygame.image.load('Graphics/Bomb2.png').convert_alpha()
bomb2 = pygame.image.load('Graphics/Bomb2.png').convert_alpha()
bomb3 = pygame.image.load('Graphics/Bomb2.png').convert_alpha()
bomb3 = pygame.image.load('Graphics/Bomb2.png').convert_alpha()
bomb4 = pygame.image.load('Graphics/Bomb2.png').convert_alpha()
bomb5 = pygame.image.load('Graphics/Bomb2.png').convert_alpha()
heart1 = pygame.image.load('Graphics/Heart1.png').convert_alpha()
heart2 = pygame.image.load('Graphics/Heart1.png').convert_alpha()
heart3 = pygame.image.load('Graphics/Heart1.png').convert_alpha()
explosion1 = pygame.image.load('Graphics/explosion_1.png').convert_alpha()
explosion2 = pygame.image.load('Graphics/explosion_2.png').convert_alpha()
explosion3 = pygame.image.load('Graphics/explosion_3.png').convert_alpha()
explosion4 = pygame.image.load('Graphics/explosion_4.png').convert_alpha()
explosion5 = pygame.image.load('Graphics/explosion_5.png').convert_alpha()
explosion6 = pygame.image.load('Graphics/explosion_6.png').convert_alpha()
explosion7 = pygame.image.load('Graphics/explosion_7.png').convert_alpha()
explosion8 = pygame.image.load('Graphics/explosion_8.png').convert_alpha()
explosion9 = pygame.image.load('Graphics/explosion_9.png').convert_alpha()
dark_grass = pygame.image.load('Graphics/Dark_grass.png').convert_alpha()
light_grass = pygame.image.load('Graphics/Light_grass.png').convert_alpha()
crater = pygame.image.load('Graphics/Crater_tile.png').convert_alpha()
start_screen_image = pygame.image.load('Graphics/Start_screen.png').convert_alpha()


explosion_frames = [
    explosion1,
    explosion2,
    explosion3,
    explosion4,
    explosion5,
    explosion6,
    explosion7,
    explosion8,
    explosion9
]

SCREEN_UPDATE = pygame.USEREVENT
pygame.time.set_timer(SCREEN_UPDATE,150)

main_game = MAIN()
running = False
startscreen_running = True
start_screen = START_SCREEN()


while startscreen_running == True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                running = True
                startscreen_running = False

            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
                
                
    screen.blit(start_screen_image, (0, 0))
    pygame.display.update()
    clock.tick(60)


while running ==True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == SCREEN_UPDATE:
           main_game.update()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                main_game.snake.direction = Vector2(0,-1)
            if event.key == pygame.K_s: 
                main_game.snake.direction = Vector2(0,1)
            if event.key == pygame.K_d:
                main_game.snake.direction = Vector2(1,0)
            if event.key == pygame.K_a:
                main_game.snake.direction = Vector2(-1,0)
            if event.key == pygame.K_UP:
                main_game.snake.direction = Vector2(0,-1)
            if event.key == pygame.K_DOWN: 
                main_game.snake.direction = Vector2(0,1)
            if event.key == pygame.K_RIGHT:
                main_game.snake.direction = Vector2(1,0)
            if event.key == pygame.K_LEFT:
                main_game.snake.direction = Vector2(-1,0)
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
        
    
    
    screen.fill((175,215,70))
    main_game.draw_elements()
    pygame.display.update()
    clock.tick(60)
    
    


    
    
    pygame.display.update()
    clock.tick(60)