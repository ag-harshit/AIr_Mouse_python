# # # # # 



# # # # import numpy as np

# # # # class KalmanLite:
# # # #     """A simplified filter that adapts to movement speed."""
# # # #     def __init__(self, smoothing=0.5):
# # # #         self.prev_x, self.prev_y = None, None
# # # #         self.smoothing = smoothing
# # # #         self.deadzone = 2  # Ignore movements smaller than 2 pixels

# # # #     def apply(self, x, y):
# # # #         if self.prev_x is None:
# # # #             self.prev_x, self.prev_y = x, y
# # # #             return x, y

# # # #         # Calculate distance moved
# # # #         dist = np.hypot(x - self.prev_x, y - self.prev_y)
        
# # # #         # If movement is tiny, don't move at all (Zero Jitter)
# # # #         if dist < self.deadzone:
# # # #             return self.prev_x, self.prev_y

# # # #         # Dynamic smoothing: Move faster if the hand moves faster
# # # #         alpha = self.smoothing if dist < 10 else 0.8
        
# # # #         curr_x = (self.prev_x * (1 - alpha)) + (x * alpha)
# # # #         curr_y = (self.prev_y * (1 - alpha)) + (y * alpha)
        
# # # #         self.prev_x, self.prev_y = curr_x, curr_y
# # # #         return curr_x, curr_y









# # # import numpy as np

# # # class AdaptiveFilter:
# # #     def __init__(self, sensitivity=1.5):
# # #         self.prev_x, self.prev_y = 0, 0
# # #         self.sensitivity = sensitivity
# # #         self.buffer = []

# # #     def smooth(self, x, y):
# # #         # Calculate speed of hand movement
# # #         dist = np.hypot(x - self.prev_x, y - self.prev_y)
        
# # #         # DYNAMIC SMOOTHING: 
# # #         # Fast movement = low smoothing (responsive)
# # #         # Slow movement = high smoothing (stable)
# # #         alpha = 0.3 if dist > 15 else 0.8
        
# # #         curr_x = (self.prev_x * alpha) + (x * (1 - alpha))
# # #         curr_y = (self.prev_y * alpha) + (y * (1 - alpha))
        
# # #         self.prev_x, self.prev_y = curr_x, curr_y
# # #         return curr_x, curr_y








# # import math
# # import time

# # class OneEuroFilter:
# #     """
# #     The 1 Euro Filter: A state-of-the-art smoothing algorithm used in AR/VR.
# #     - mincutoff: Decreasing it makes slow movements smoother.
# #     - beta: Increasing it makes fast movements faster (less lag).
# #     """
# #     def __init__(self, mincutoff=0.8, beta=0.005, dcutoff=1.0, freq=30):
# #         self.freq = freq
# #         self.mincutoff = mincutoff
# #         self.beta = beta
# #         self.dcutoff = dcutoff
# #         self.x_prev = None
# #         self.dx_prev = 0.0
# #         self.t_prev = time.time()

# #     def smoothing_factor(self, t_e, cutoff):
# #         r = 2 * math.pi * cutoff * t_e
# #         return r / (r + 1)

# #     def exponential_smoothing(self, a, x, x_prev):
# #         return a * x + (1 - a) * x_prev

# #     def __call__(self, x, t=None):
# #         if t is None: t = time.time()
# #         if self.x_prev is None:
# #             self.x_prev, self.t_prev = x, t
# #             return x

# #         t_e = t - self.t_prev
# #         if t_e <= 0.0: t_e = 1.0 / self.freq

# #         # Calculate velocity
# #         dx = (x - self.x_prev) / t_e
# #         a_d = self.smoothing_factor(t_e, self.dcutoff)
# #         dx_hat = self.exponential_smoothing(a_d, dx, self.dx_prev)

# #         # Calculate dynamic cutoff based on speed
# #         cutoff = self.mincutoff + self.beta * abs(dx_hat)
# #         a = self.smoothing_factor(t_e, cutoff)
# #         x_hat = self.exponential_smoothing(a, x, self.x_prev)

# #         self.x_prev, self.dx_prev, self.t_prev = x_hat, dx_hat, t
# #         return x_hat










# import math
# import time
# import pyautogui

# class OneEuroFilter:
#     """The 1 Euro Filter for ultra-smooth, zero-lag cursor movement."""
#     def __init__(self, mincutoff=0.8, beta=0.005, dcutoff=1.0, freq=30):
#         self.freq = freq
#         self.mincutoff = mincutoff
#         self.beta = beta
#         self.dcutoff = dcutoff
#         self.x_prev = None
#         self.dx_prev = 0.0
#         self.t_prev = time.time()

#     def smoothing_factor(self, t_e, cutoff):
#         r = 2 * math.pi * cutoff * t_e
#         return r / (r + 1)

#     def exponential_smoothing(self, a, x, x_prev):
#         return a * x + (1 - a) * x_prev

#     def __call__(self, x, t=None):
#         if t is None: t = time.time()
#         if self.x_prev is None:
#             self.x_prev, self.t_prev = x, t
#             return x

#         t_e = t - self.t_prev
#         if t_e <= 0.0: t_e = 1.0 / self.freq

#         dx = (x - self.x_prev) / t_e
#         a_d = self.smoothing_factor(t_e, self.dcutoff)
#         dx_hat = self.exponential_smoothing(a_d, dx, self.dx_prev)

#         cutoff = self.mincutoff + self.beta * abs(dx_hat)
#         a = self.smoothing_factor(t_e, cutoff)
#         x_hat = self.exponential_smoothing(a, x, self.x_prev)

#         self.x_prev, self.dx_prev, self.t_prev = x_hat, dx_hat, t
#         return x_hat

# class SwipeDetector:
#     """Detects 4-finger physical swipes to switch macOS desktops."""
#     def __init__(self, swipe_threshold=80, cooldown=1.2):
#         self.start_x = None
#         self.threshold = swipe_threshold
#         self.cooldown = cooldown
#         self.last_swipe_time = 0

#     def process_swipe(self, current_x, is_four_fingers):
#         # If not holding 4 fingers up, reset the swipe anchor
#         if not is_four_fingers:
#             self.start_x = None
#             return None

#         # Prevent double-swiping too fast
#         if time.time() - self.last_swipe_time < self.cooldown:
#             return "COOLDOWN"

#         # Anchor the starting position of the hand
#         if self.start_x is None:
#             self.start_x = current_x
#             return "ANCHORED"

#         # Calculate how far the hand has moved
#         dx = current_x - self.start_x

#         # Hand moved Right -> Pull Desktop from Left (macOS default behavior)
#         if dx > self.threshold:
#             pyautogui.hotkey('ctrl', 'left')
#             self.last_swipe_time = time.time()
#             self.start_x = None 
#             return "SWIPED RIGHT"
            
#         # Hand moved Left -> Pull Desktop from Right
#         elif dx < -self.threshold:
#             pyautogui.hotkey('ctrl', 'right')
#             self.last_swipe_time = time.time()
#             self.start_x = None
#             return "SWIPED LEFT"

#         return f"SWIPING... (Delta: {abs(int(dx))}/{self.threshold})"







import math
import time
import pyautogui

class OneEuroFilter:
    def __init__(self, mincutoff=0.4, beta=0.005, dcutoff=1.0, freq=30):
        self.freq, self.mincutoff, self.beta, self.dcutoff = freq, mincutoff, beta, dcutoff
        self.x_prev, self.dx_prev, self.t_prev = None, 0.0, time.time()

    def __call__(self, x, t=None):
        if t is None: t = time.time()
        if self.x_prev is None:
            self.x_prev, self.t_prev = x, t
            return x

        t_e = max(t - self.t_prev, 1.0 / self.freq)
        dx = (x - self.x_prev) / t_e
        a_d = (2 * math.pi * self.dcutoff * t_e) / ((2 * math.pi * self.dcutoff * t_e) + 1)
        dx_hat = a_d * dx + (1 - a_d) * self.dx_prev

        cutoff = self.mincutoff + self.beta * abs(dx_hat)
        a = (2 * math.pi * cutoff * t_e) / ((2 * math.pi * cutoff * t_e) + 1)
        x_hat = a * x + (1 - a) * self.x_prev

        self.x_prev, self.dx_prev, self.t_prev = x_hat, dx_hat, t
        return x_hat

class SwipeDetector:
    """Advanced swipe engine with visual progress tracking."""
    def __init__(self, trigger_distance=120, cooldown=1.5):
        self.anchor_x = None
        self.trigger_distance = trigger_distance
        self.cooldown = cooldown
        self.last_fire_time = 0

    def process(self, current_x, is_active):
        if not is_active:
            self.anchor_x = None
            return "IDLE", 0.0

        if time.time() - self.last_fire_time < self.cooldown:
            return "COOLDOWN", 0.0

        if self.anchor_x is None:
            self.anchor_x = current_x
            return "ANCHORED", 0.0

        # Calculate physical hand travel
        delta_x = current_x - self.anchor_x
        progress = min(abs(delta_x) / self.trigger_distance, 1.0)

        if delta_x > self.trigger_distance:
            pyautogui.hotkey('ctrl', 'left')
            self.last_fire_time = time.time()
            self.anchor_x = None
            return "FIRED_RIGHT", 1.0
            
        elif delta_x < -self.trigger_distance:
            pyautogui.hotkey('ctrl', 'right')
            self.last_fire_time = time.time()
            self.anchor_x = None
            return "FIRED_LEFT", 1.0

        direction = "RIGHT >>>" if delta_x > 0 else "<<< LEFT"
        return f"SWIPING {direction}", progress