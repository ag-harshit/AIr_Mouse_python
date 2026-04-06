# import Quartz

# def move(x, y):
#     """Zero-latency hardware cursor movement."""
#     event = Quartz.CGEventCreateMouseEvent(None, Quartz.kCGEventMouseMoved, (int(x), int(y)), Quartz.kCGMouseButtonLeft)
#     Quartz.CGEventPost(Quartz.kCGHIDEventTap, event)

# def down(x, y):
#     """Hardware-level Left Click Down."""
#     event = Quartz.CGEventCreateMouseEvent(None, Quartz.kCGEventLeftMouseDown, (int(x), int(y)), Quartz.kCGMouseButtonLeft)
#     Quartz.CGEventPost(Quartz.kCGHIDEventTap, event)

# def up(x, y):
#     """Hardware-level Left Click Up."""
#     event = Quartz.CGEventCreateMouseEvent(None, Quartz.kCGEventLeftMouseUp, (int(x), int(y)), Quartz.kCGMouseButtonLeft)
#     Quartz.CGEventPost(Quartz.kCGHIDEventTap, event)

# def drag(x, y):
#     """Hardware-level Dragging (moving while pinched)."""
#     event = Quartz.CGEventCreateMouseEvent(None, Quartz.kCGEventLeftMouseDragged, (int(x), int(y)), Quartz.kCGMouseButtonLeft)
#     Quartz.CGEventPost(Quartz.kCGHIDEventTap, event)





# via   pynut 

from pynput.mouse import Controller, Button

mouse = Controller()

def move(x, y):
    mouse.position = (int(x), int(y))

def down(x, y):
    mouse.position = (int(x), int(y))
    mouse.press(Button.left)

def up(x, y):
    mouse.position = (int(x), int(y))
    mouse.release(Button.left)

def drag(x, y):
    mouse.position = (int(x), int(y))
    # pynput handles dragging automatically if the button is held down
