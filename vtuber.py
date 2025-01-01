"""
This program is a driver for PNG tubers.
    1. Idle (microphone input not detected)
    2. Blinking (idle)
    3. Talking (microphone input detected)
    4. Blinking while talking
"""

import pygame 
import sounddevice as sd
import numpy as np
import random as rng

def change_image_size(img):
    SCALE_FACTOR = 5
    display_h, display_w = img.get_height() // SCALE_FACTOR , img.get_width() // SCALE_FACTOR
    display_img = pygame.transform.scale(img, (display_w, display_h))
    return display_img

# Start the audio input stream
threshold = 0.0060      #0.0019 works well at home, 0.0029 works will in other location
volume_above_threshold = False
global volume

tuber_state = 2

def audio_callback(indata, frames, time, status):
    global volume_above_threshold
    global volume
    volume = np.sqrt(np.mean(indata**2)) # calculate volume (RMS)
    volume_above_threshold = volume > threshold 

sampling_rate = 44100
channels = 1
stream = sd.InputStream(callback=audio_callback, channels=1, samplerate=44100)
stream.start()

#init pgame
pygame.init()

# clock stuff
clock = pygame.time.Clock()

# load image
image_list = [["img/broc0.png", "img/broc1.png", "img/broc2.png", "img/broc3.png"],
              ["img/broc0fish.png", "img/broc1fish.png", "img/broc2fish.png", "img/broc3fish.png"]]
images = [[change_image_size(pygame.image.load(img)) for img in costume] for costume in image_list]
background_img = change_image_size(pygame.image.load("img/background.jpg"))

# vtuber state
costume = 1
vtuber_state = 2
eyes_open, eyes_closed, mouth_open, mouth_closed  = 2, ~2, 1, ~1
blink, blink_timer = False, 0
bounce, bounce_timer, bounce_trajectory =  False, 0, [-2,-2,-4,-4,-6,-6,-8,-8,-6,-6,-4,-4,-2,-2]

# create a display window
screen = pygame.display.set_mode(images[0][0].get_size()) # ,pygame.NOFRAME)
pygame.display.set_caption("BROCOLLI TV")

screen.blit(background_img,(0,0))
screen.blit(images[costume][vtuber_state], (0,0))
pygame.display.flip()

# Set up timer event for cycling through the images
CHANGE_IMAGE_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_IMAGE_EVENT, 2000)      # change every second

RAND_THRESH, RAND_MAX = 0xF8AF, 0xFFFF

# wait until window is closed
running = True
while running:
    random_number = rng.randrange(0, RAND_MAX)
    # print(random_number, rand_thresh - 1, random_number > rand_thresh )
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                costume = 0
                print(costume)
            if event.key == pygame.K_2:
                costume = 1
                print(costume)

    vtuber_state = (vtuber_state | mouth_open) if volume_above_threshold else (vtuber_state & mouth_closed)

    blink = random_number > RAND_THRESH - 1
    if blink:
        vtuber_state ^= eyes_open              # xor to toggle the mouth
        blink_timer = 0
        blink = False
    # update display
    blink_timer+=1
    if blink_timer == 5 and (vtuber_state & 1<<1) == 0:
        vtuber_state ^= eyes_open
        blink_timer = 0
        blink = False


    # when i speak i want to move the dude
    y_position = bounce_trajectory[bounce_timer] if (bounce_timer < (len(bounce_trajectory)-1) and volume_above_threshold) else 0
    bounce_timer+=1
    bounce_timer = 0 if bounce_timer >= len(bounce_trajectory) - 1 else bounce_timer
    
    screen.blit(background_img,(0,0))
    screen.blit(images[costume][vtuber_state],(0,y_position))

    pygame.display.flip()
    #cap the frame rate
    clock.tick(24)
pygame.quit()
