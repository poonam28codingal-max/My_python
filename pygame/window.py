import pygame

#Initialize the required Modules
pygame.init()

#Set up the display window
screen=pygame.display.set_mode((400,500))

#creating a loop to run the until the user decides to quit
done=False

while not done:
    #clear the event queue
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            
    #display the window
    pygame.display.flip()