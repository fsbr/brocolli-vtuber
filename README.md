Putting 

```Python
screen = pygame.display.set_mode(display_img.get_size())
screen.blit(display_img, (0,0))
pygame.display.flip()
```
In the game loop means that it re opens the screen all the time.  

OPEN = 1, CLOSED = 0
EYES FIRST, MOUTH SECOND

(E,M) = 0,0
(E,M) = 0,1
(E,M) = 1,0
(E,M) = 1,1
0b11

Okay so we implement our own mouse dragging if we want to be able to move the tuber around.  

Do we want transparency? 

when i press space bar it has to make the vtuber spin up and zoom in and out and stuff. 

Why can't i think about the logic of this. I want it to work like this
``` Python
>>> vtuber_state = 0b00
>>> vtuber_state |=1
>>> vtuber_state |=2
>>> vtuber_state
3
>>> vtuber_state &= (~2)
>>> vtuber_state
1

```
# GIMP 
modifying the image: Basic strategy is to put each asset onto its own layer, and then scale asset, or apply changes based on the layer.  For the vtuber specifically, I just made assets visible depending on if i wanted the eyes open or mouth open or whatever.  

# Improvements
Hype button, so I can look excited. 
Global button inputs, so I don't need to be focused on the window in order to runt he code. 