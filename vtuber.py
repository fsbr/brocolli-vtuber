"""
This program is a driver for PNG tubers.
It rotates between 4 states
    1. Idle (microphone input not detected)
    2. Blinking (idle)
    3. Talking (microphone input detected)
    4. Blinking while talking
"""

import pygame 
import sounddevice as sd
import numpy as np

def change_image_size(img):
    SCALE_FACTOR = 5
    display_h, display_w = img.get_height() // SCALE_FACTOR , img.get_width() // SCALE_FACTOR
    display_img = pygame.transform.scale(img, (display_w, display_h))
    return display_img

# Start the audio input stream
threshold = 0.0019
volume_above_threshold = False
global volume

GREEN = (0,255, 0)
RED = (255, 0, 0)
tuber_state = 2

def audio_callback(indata, frames, time, status):
    global volume_above_threshold
    global volume
    # calculate volume (RMS)
    volume = np.sqrt(np.mean(indata**2))
    # is the volume above the threshold
    volume_above_threshold = volume > threshold 
    # print("volume ", volume)

sampling_rate = 44100
channels = 1
stream = sd.InputStream(callback=audio_callback, channels=1, samplerate=44100)
stream.start()

#init pgame
pygame.init()

# clock stuff
clock = pygame.time.Clock()

# load image
image_list = ["img/broc0.png", "img/broc1.png", "img/broc2.png", "img/broc3.png"]
images = [change_image_size(pygame.image.load(img)) for img in image_list]
background_img = change_image_size(pygame.image.load("img/background.jpg"))

# vtuber state
vtuber_state = 2
eyes_open, eyes_closed, mouth_open, mouth_closed  = 2, ~2, 1, ~1
blink_timer = 0

# create a display window
screen = pygame.display.set_mode(images[0].get_size()) # ,pygame.NOFRAME)
pygame.display.set_caption("VTUBER BROCOLLI")

screen.blit(background_img,(0,0))
screen.blit(images[0], (0,0))
pygame.display.flip()

# Set up timer event for cycling through the images
CHANGE_IMAGE_EVENT = pygame.USEREVENT + 1
SPEAKING_IMAGE_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_IMAGE_EVENT,2000)      # change every second
current_image_idx = 0

# wait until window is closed
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == CHANGE_IMAGE_EVENT:
            #current_image_idx = (current_image_idx + 1) % len(images) 
            vtuber_state ^= eyes_open              # xor to toggle the mouth
            # print("vtuber_state: ", vtuber_state)
            # print("change image event")
            blink_timer = 0

    # print("VOLUME", volume)
    if volume_above_threshold:
        pygame.draw.circle(screen, RED, (0,0), 50)
        vtuber_state |= mouth_open
    else:
        pygame.draw.circle(screen, GREEN, (0,0,), 50)
        vtuber_state &= mouth_closed

    # update display
    blink_timer+=1
    if blink_timer == 5 and (vtuber_state & 1<<1 == 0):
        vtuber_state ^= eyes_open
        blink_timer = 0
    screen.blit(background_img,(0,0))
    screen.blit(images[vtuber_state],(0,0))

    pygame.display.flip()
    #cap the frame rate
    clock.tick(24)
pygame.quit()
