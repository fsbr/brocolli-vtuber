"""
This program is a driver for PNG tubers.
It rotates between 4 states
    1. Idle (microphon input not detected)
    2. Blinking (idle)
    3. Talking (microphone input detected)
    4. Blinking while talking
"""

import pygame

#init pygame
pygame.init()

# clock stuff
clock = pygame.time.Clock()

def change_image_size(img):
    # scale image 
    h_img = img.get_height()
    w_img = img.get_width()

    # resize the image
    SCALE_FACTOR = 5
    display_h = h_img // SCALE_FACTOR
    display_w  = w_img // SCALE_FACTOR
    display_img = pygame.transform.scale(img, (display_w, display_h))
    return display_img

# load image
image_list = ["img/broc0.png", "img/broc1.png", "img/broc2.png", "img/broc3.png"]
images = [change_image_size(pygame.image.load(img)) for img in image_list]

background_img = change_image_size(pygame.image.load("img/background.jpg"))



# create a display window
screen = pygame.display.set_mode(images[0].get_size(),pygame.NOFRAME)

screen.blit(background_img,(0,0))
screen.blit(images[0], (0,0))
pygame.display.flip()

# Set up timer event for cycling through the images
CHANGE_IMAGE_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_IMAGE_EVENT,1000)      # change every second
current_image_idx = 0

# wait until window is closed
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == CHANGE_IMAGE_EVENT:
            current_image_idx = (current_image_idx + 1) % len(images) 
            # update display
            screen.blit(background_img,(0,0))
            screen.blit(images[current_image_idx],(0,0))

    pygame.display.flip()

    #cap the frame rate:w
    clock.tick(24)

pygame.quit()




