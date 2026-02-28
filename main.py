import numpy as np
import pygame as pg
import sys
import asyncio
import pygame.sndarray


pygame.init()
screen = pygame.display.set_mode((1425, 900))
pygame.display.set_caption("Finspector")

clock = pygame.time.Clock()
from pygame import mixer

mixer.init()
#mixer.music.load(".vscode/fish sprites/fish-collected.mp3")
#book = mixer.music.load(".vscode/food sprites/book-noise.mp3")
mixer.music.set_volume(1)


# Load image ONCE outside the loop
blank_img = pygame.image.load(".vscode/food sprites/blank-1.png.png")

bg_img = pygame.image.load(".vscode/food sprites/long-bg.png-1.png-1.png.png")
boat_img = pygame.image.load(".vscode/food sprites/Surface-boat-1.png.png")
book_img = pygame.image.load(".vscode/food sprites/Catalogue-1.png.png")
book_screen_img = pygame.image.load(".vscode/food sprites/Book-big-1.png.png")


#apple_img = pygame.image.load(".vscode/food sprites/apple.png")

arrow_img = pygame.image.load(".vscode/food sprites/arrow_left.png")

orange_img = pygame.image.load(".vscode/fish sprites/orange-fish.png-1.png.png")
orange_img2 = pygame.image.load(".vscode/fish sprites/orange-fish-2.png")
angel_img = pygame.image.load(".vscode/fish sprites/angel-fish-1.png.png")
angel_img2 = pygame.image.load(".vscode/fish sprites/angel-fish-2.png")

arrow_x = (700)
arrow_y = (600)

bg_img_y = (1)
bg_img_x = (1)

orange_y = (950)
orange_x = (1200)
angel_y = (750)
angel_x = (30)

wave_wall_y = (350)


f_pressing = False
big_book_visible = False

orangecollected = False
angelcollected = False

def draw_setting():
    global big_book_visible,f_pressing

    
    # 2. Draw everything
    
    #screen.blit(bg_img, (1,1))
   # screen.blit(boat_img, (120, 285))
    screen.blit(book_img, (1257, 36))
   # screen.blit(apple_img, (700, 400)) # Draw apple
    #1257,56

    
    key_pressed = pygame.key.get_pressed()
    if (key_pressed[pygame.K_f] and f_pressing == False): 
          big_book_visible = not(big_book_visible)
          f_pressing = True
          #mixer.music.play(book)

    elif not(key_pressed[pygame.K_f]):
        f_pressing = False

    if (big_book_visible == True):
        current_book_sprite = f".vscode/food sprites/Book-big-1.png.png"
        book_sprite = pygame.image.load(current_book_sprite)
        screen.blit(book_sprite, (1,1))
        if orangecollected == True:
           screen.blit(orange_img, (350,200))
        if angelcollected == True:
           screen.blit(angel_img,(280,350))
    elif (big_book_visible == False):
        current_book_sprite = f".vscode/food sprites/blank-1.png.png"
        book_sprite = pygame.image.load(current_book_sprite)
        screen.blit(book_sprite, (1,1))



  

e_pressing = False
camera = True

left = False
v = False
    
needtomoveright = True
needtomoverightA = True

current_sprite = ".vscode/food sprites/blank-1.png.png"

def update_arrow():
    """Control monkey's movement and image, and detect collisions with platforms and banana"""
    #Globals allow us to edit variable that exist outside of this function
    global needtomoverightA, needtomoveleftA, arrow_x, arrow_y, current_sprite, arrow_img, bg_img_y, bg_img_x, e_pressing,camera,left, v, wave_wall_y,orange_x, orange_y, orange_img,needtomoveright,needtomoveleft,orangecollected,angel_y,angel_img,angelcollected, angel_x


    player_rect = arrow_img.get_rect()
    player_rect.x = arrow_x
    player_rect.y = arrow_y
    wave = pygame.Rect(180, wave_wall_y, 1425, 1)

    orange_rect = orange_img.get_rect()
    orange_rect.x = orange_x
    orange_rect.y = orange_y
    angel_rect = angel_img.get_rect()
    angel_rect.x = angel_x
    angel_rect.y = angel_y
    

    key_pressed = pygame.key.get_pressed()
    if (key_pressed[pygame.K_e] and e_pressing == False): 
          camera = not(camera)
          e_pressing = True
          
    elif not(key_pressed[pygame.K_e]):
        e_pressing = False


    if camera == True and left == True and v == False:
        current_sprite = f".vscode/diver sprites/diver_HL_camera-1.png.png"
        arrow_img = pygame.image.load(current_sprite)
        screen.blit(arrow_img, (arrow_x, arrow_y))
    elif camera == False and left == True and v == False:
        current_sprite = f".vscode/diver sprites/diver_HL_grabber-1.png.png"
        arrow_img = pygame.image.load(current_sprite)
        screen.blit(arrow_img, (arrow_x, arrow_y))
    elif camera == True and left == False and v == False:
        current_sprite = f".vscode/diver sprites/diver_HR_camera-1.png.png"
        arrow_img = pygame.image.load(current_sprite)
        screen.blit(arrow_img, (arrow_x, arrow_y))
    elif camera == False and left == False and v == False:
        current_sprite = f".vscode/diver sprites/diver_HR_grabber-1.png.png"
        arrow_img = pygame.image.load(current_sprite)
        screen.blit(arrow_img, (arrow_x, arrow_y))
    elif camera == False and v == True:
        current_sprite = f".vscode/diver sprites/diver_VL_grabber-1.png.png"
        arrow_img = pygame.image.load(current_sprite)
        screen.blit(arrow_img, (arrow_x, arrow_y))
    elif camera == True and v == True:
        current_sprite = f".vscode/diver sprites/diver_VR_camera-1.png.png"
        arrow_img = pygame.image.load(current_sprite)
        screen.blit(arrow_img, (arrow_x, arrow_y))

    if (camera == True):
    
   #Here's how you detect keystrokes:
     key_pressed = pygame.key.get_pressed()
     if key_pressed[pygame.K_a] and big_book_visible == False:
        current_sprite = f".vscode/diver sprites/diver_HL_camera-1.png.png"
        left = True
        v = False
        arrow_x -= 5
        arrow_img = pygame.image.load(current_sprite)
        screen.blit(bg_img, (bg_img_x, bg_img_y))
        screen.blit(arrow_img, (arrow_x, arrow_y))
     elif key_pressed[pygame.K_d] and big_book_visible == False:
        current_sprite = f".vscode/diver sprites/diver_HR_camera-1.png.png"
        left = False
        v = False
        arrow_x += 5
        arrow_img = pygame.image.load(current_sprite)
        screen.blit(bg_img, (bg_img_x, bg_img_y))
        screen.blit(arrow_img, (arrow_x, arrow_y))
     elif key_pressed[pygame.K_w] and big_book_visible == False:
        v = True
        current_sprite = f".vscode/diver sprites/diver_VR_camera-1.png.png"
        if key_pressed[pygame.K_w] and big_book_visible == False and arrow_y < 150:
         current_sprite = f".vscode/diver sprites/diver_VR_camera-1.png.png"
        # boat_img_y -=5
         bg_img_y += 5
         wave_wall_y +=5
         orange_y +=5
         angel_y +=5
         pygame.draw.rect(screen, (255, 0, 0), wave)
         screen.blit(bg_img, (bg_img_x, bg_img_y))
         screen.blit(arrow_img, (arrow_x, arrow_y))
        elif (not (player_rect.colliderect(wave))):
         arrow_y -= 5
         screen.blit(bg_img, (bg_img_x, bg_img_y))
         current_sprite = f".vscode/diver sprites/diver_VR_camera-1.png.png"
         arrow_img = pygame.image.load(current_sprite)
         screen.blit(arrow_img, (arrow_x, arrow_y))
    
     elif key_pressed[pygame.K_s] and big_book_visible == False:
        v = False
        if key_pressed[pygame.K_s] and big_book_visible == False and arrow_y > 650:
        # boat_img_y -=5
         bg_img_y -= 5
         wave_wall_y -=5
         orange_y -=5
         angel_y -=5
         wave = pygame.Rect(180, wave_wall_y, 1425, 1)
         pygame.draw.rect(screen, (255, 0, 0), wave)
         screen.blit(bg_img, (bg_img_x, bg_img_y))
         screen.blit(arrow_img, (arrow_x, arrow_y))
        else:
         arrow_y += 5
         screen.blit(bg_img, (bg_img_x, bg_img_y))
         arrow_img = pygame.image.load(current_sprite)
         screen.blit(arrow_img, (arrow_x, arrow_y))
    
     elif big_book_visible == False:
        arrow_img = pygame.image.load(current_sprite)
        screen.blit(bg_img, (bg_img_x, bg_img_y))
        screen.blit(arrow_img, (arrow_x, arrow_y))
        
     

    


    elif (camera == False):

     
   #Here's how you detect keystrokes:
     key_pressed = pygame.key.get_pressed()
     if key_pressed[pygame.K_a] and big_book_visible == False:
        current_sprite = f".vscode/diver sprites/diver_HL_grabber-1.png.png"
        left = True
        v = False
        arrow_x -= 5
        arrow_img = pygame.image.load(current_sprite)
        screen.blit(bg_img, (bg_img_x, bg_img_y))
        screen.blit(arrow_img, (arrow_x, arrow_y))
     elif key_pressed[pygame.K_d] and big_book_visible == False:
        current_sprite = f".vscode/diver sprites/diver_HR_grabber-1.png.png"
        left = False
        v = False
        arrow_x += 5
        arrow_img = pygame.image.load(current_sprite)
        screen.blit(bg_img, (bg_img_x, bg_img_y))
        screen.blit(arrow_img, (arrow_x, arrow_y))
     elif key_pressed[pygame.K_w] and big_book_visible == False:
        v = True
        #current_sprite = f".vscode/diver sprites/diver_VR_camera-1.png.png"
        if key_pressed[pygame.K_w] and big_book_visible == False and arrow_y < 150:
         current_sprite = f".vscode/diver sprites/diver_VL_grabber-1.png.png"
        # boat_img_y -=5
         bg_img_y += 5
         wave_wall_y +=5
         orange_y +=5
         angel_y +=5
         wave = pygame.Rect(180, wave_wall_y, 1425, 1)
         pygame.draw.rect(screen, (255, 0, 0), wave)
         screen.blit(bg_img, (bg_img_x, bg_img_y))
         screen.blit(arrow_img, (arrow_x, arrow_y))
        elif (not (player_rect.colliderect(wave))):
         current_sprite = f".vscode/diver sprites/diver_VL_grabber-1.png.png"
         arrow_y -= 5
         screen.blit(bg_img, (bg_img_x, bg_img_y))
         arrow_img = pygame.image.load(current_sprite)
         screen.blit(arrow_img, (arrow_x, arrow_y))
    
     elif key_pressed[pygame.K_s] and big_book_visible == False:
        v = False
        #current_sprite = f".vscode/diver sprites/diver_VR_camera-1.png.png"
        if key_pressed[pygame.K_s] and big_book_visible == False and arrow_y > 650:
        # boat_img_y -=5
         bg_img_y -= 5
         wave_wall_y -=5
         orange_y -=5
         angel_y -=5
         wave = pygame.Rect(180, wave_wall_y, 1425, 1)
         pygame.draw.rect(screen, (255, 0, 0), wave)
         screen.blit(bg_img, (bg_img_x, bg_img_y))
         screen.blit(arrow_img, (arrow_x, arrow_y))
        else:
         arrow_y += 5
         screen.blit(bg_img, (bg_img_x, bg_img_y))
         arrow_img = pygame.image.load(current_sprite)
         screen.blit(arrow_img, (arrow_x, arrow_y))
    
     elif big_book_visible == False:
        arrow_img = pygame.image.load(current_sprite)
        screen.blit(bg_img, (bg_img_x, bg_img_y))
        screen.blit(arrow_img, (arrow_x, arrow_y))

    if needtomoveright == True:
        if orange_x < 1300:
         orange_x +=10
         screen.blit(orange_img,(orange_x,orange_y))
        elif orange_x > 1298:
          orange_x -=10 
          needtomoveleft = True
          needtomoveright = False
          screen.blit(orange_img,(orange_x,orange_y))
    elif needtomoveleft == True:
        if orange_x > 1000:
           orange_x -=10
           screen.blit(orange_img2,(orange_x,orange_y))
        elif orange_x < 1050:
          orange_x +=10 
          needtomoveleft = False
          needtomoveright = True
          screen.blit(orange_img2,(orange_x,orange_y))



    if needtomoverightA == True:
        if angel_x < 400:
         angel_x +=2
         screen.blit(angel_img,(angel_x,angel_y))
        elif orange_x > 390:
          angel_x -=2 
          needtomoveleftA = True
          needtomoverightA = False
          screen.blit(angel_img,(angel_x,angel_y))
    elif needtomoveleftA == True:
        if angel_x > 30:
           angel_x -=2
           screen.blit(angel_img2,(angel_x,angel_y))
        elif angel_x < 40:
          angel_x +=2 
          needtomoveleftA = False
          needtomoverightA = True
          screen.blit(angel_img2,(angel_x,angel_y))


    if (player_rect.colliderect(orange_rect) and camera == True and not orangecollected):
       orangecollected = True
      # mixer.music.play()
    elif (player_rect.colliderect(angel_rect) and camera == True and not angelcollected):
       angelcollected = True
       #mixer.music.play()
       

           

    
             



async def main():
    def game_loop():
        """This function runs our main game loop, yippie!"""
        global frames

        running = True
        clock = pygame.time.Clock()
        while running:
            clock.tick(30)
        #Here is an instance of event handling, checking if the user wants to exit
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    pygame.quit()
                    sys.exit()
            screen.fill((50, 150, 200)) # Fill background
        
            update_arrow()
            draw_setting()  #Drawing floor, platforms, and banana
        #def draw diver sprite 

        # Now that we've made our changes to the frame, let's update the screen to reflect those changes:
        #pygame.display.update()
            pygame.display.flip()
            asyncio.sleep(0)
        #clock.tick(20)  #This functions helps us cap the FPS (Frames per Second)
        
    asyncio.run(main())
    game_loop()

