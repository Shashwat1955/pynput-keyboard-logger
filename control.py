#pynput
#Controlling your mouse
#Controlling your keyboard
#listening to the keyboard
#listening to the mouse 

from pynput.mouse import Controller
from pynput.keyboard import Controller

# (left to right, top to bottom)
# From top left of the screen you can imagine the top left to be (0,0)
def controlMouse():
    mouse= Controller()
    mouse.position=(700,700)

#controlMouse()

def controlKeyboard():
    keyboard = Controller()
    keyboard.type("I am sky")

controlKeyboard()