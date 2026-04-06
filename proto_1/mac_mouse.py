import Quartz
import time

def move_mouse_native(x, y):
    """Bypasses PyAutoGUI for zero-latency Mac cursor movement."""
    move_event = Quartz.CGEventCreateMouseEvent(
        None, Quartz.kCGEventMouseMoved, (x, y), Quartz.kCGMouseButtonLeft
    )
    Quartz.CGEventPost(Quartz.kCGHIDEventTap, move_event)

def click_mouse_native(x, y):
    """Executes a hardware-level Left Click Down/Up instantly."""
    # Mouse Down
    down_event = Quartz.CGEventCreateMouseEvent(
        None, Quartz.kCGEventLeftMouseDown, (x, y), Quartz.kCGMouseButtonLeft
    )
    Quartz.CGEventPost(Quartz.kCGHIDEventTap, down_event)
    
    # Micro-pause to let macOS register the down press
    time.sleep(0.01)
    
    # Mouse Up
    up_event = Quartz.CGEventCreateMouseEvent(
        None, Quartz.kCGEventLeftMouseUp, (x, y), Quartz.kCGMouseButtonLeft
    )
    Quartz.CGEventPost(Quartz.kCGHIDEventTap, up_event)
    
def drag_mouse_native(x, y):
    """Executes a drag event (moving while clicked)."""
    drag_event = Quartz.CGEventCreateMouseEvent(
        None, Quartz.kCGEventLeftMouseDragged, (x, y), Quartz.kCGMouseButtonLeft
    )
    Quartz.CGEventPost(Quartz.kCGHIDEventTap, drag_event)