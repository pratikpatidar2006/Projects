import pygame
import random

def start_game_snake():
    pygame.init()

    width=600
    height=500
    screen=pygame.display.set_mode((width,height))
    pygame.display.set_caption("Snake Game")

    background=(20,20,30)
    green=(50,200,80)
    red=(220,60,60)
    white=(255,255,255)

    size=20
    snake=[(100,100),(80,100),(60,100)]
    direction="RIGHT"

    food=(random.randrange(0,width,size),random.randrange(40,height,size))
    score=0

    font=pygame.font.Font(None,30)
    big_font=pygame.font.Font(None,60)
    clock=pygame.time.Clock()

    running=True
    game_over=False

    while running:
        for event in pygame.event.get():

            if event.type==pygame.QUIT:
                running=False

            if event.type==pygame.KEYDOWN:

                if event.key==pygame.K_UP and direction!="DOWN":
                    direction="UP"

                elif event.key==pygame.K_DOWN and direction!="UP":
                    direction="DOWN"

                elif event.key==pygame.K_LEFT and direction!="RIGHT":
                    direction="LEFT"

                elif event.key==pygame.K_RIGHT and direction!="LEFT":
                    direction="RIGHT"

                elif event.key==pygame.K_SPACE and game_over:
                    snake=[(100,100),(80,100),(60,100)]
                    direction="RIGHT"
                    food=(random.randrange(0,width,size),
                          random.randrange(40,height,size))
                    score=0
                    game_over=False

        if game_over==False:

            head_x,head_y=snake[0]

            if direction=="UP":
                head_y-=size
            elif direction=="DOWN":
                head_y+=size
            elif direction=="LEFT":
                head_x-=size
            elif direction=="RIGHT":
                head_x+=size

            new_head=(head_x,head_y)
            snake.insert(0,new_head)

            if new_head==food:
                score+=1
                food=(random.randrange(0,width,size),
                      random.randrange(40,height,size))
            else:
                snake.pop()

            if head_x<0 or head_x>=width or head_y<40 or head_y>=height:
                game_over=True

            if new_head in snake[1:]:
                game_over=True

        screen.fill(background)

        score_text=font.render("Score: "+str(score),True,white)
        screen.blit(score_text,(10,10))

        pygame.draw.rect(screen,red,(food[0],food[1],size,size))

        for part in snake:
            pygame.draw.rect(screen,green,(part[0],part[1],size,size))

        if game_over:
            game_over_text=big_font.render("GAME OVER",True,red)
            restart_text=font.render("Press SPACE to restart",True,white)

            screen.blit(game_over_text,(width//2-120,height//2-50))
            screen.blit(restart_text,(width//2-120,height//2+20))

        pygame.display.update()
        clock.tick(10)

    pygame.quit()