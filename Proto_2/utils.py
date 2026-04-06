# # # # import math
# # # # import time
# # # # import pyautogui # Kept ONLY for the keyboard shortcuts (Desktop Swiping)

# # # # class OneEuroFilter:
# # # #     def __init__(self, mincutoff=0.3, beta=0.01, dcutoff=1.0, freq=60):
# # # #         self.freq, self.mincutoff, self.beta, self.dcutoff = freq, mincutoff, beta, dcutoff
# # # #         self.x_prev, self.dx_prev, self.t_prev = None, 0.0, time.time()

# # # #     def __call__(self, x, t=None):
# # # #         if t is None: t = time.time()
# # # #         if self.x_prev is None:
# # # #             self.x_prev, self.t_prev = x, t
# # # #             return x

# # # #         t_e = max(t - self.t_prev, 1.0 / self.freq)
# # # #         dx = (x - self.x_prev) / t_e
# # # #         a_d = (2 * math.pi * self.dcutoff * t_e) / ((2 * math.pi * self.dcutoff * t_e) + 1)
# # # #         dx_hat = a_d * dx + (1 - a_d) * self.dx_prev

# # # #         cutoff = self.mincutoff + self.beta * abs(dx_hat)
# # # #         a = (2 * math.pi * cutoff * t_e) / ((2 * math.pi * cutoff * t_e) + 1)
# # # #         x_hat = a * x + (1 - a) * self.x_prev

# # # #         self.x_prev, self.dx_prev, self.t_prev = x_hat, dx_hat, t
# # # #         return x_hat

# # # # class SwipeDetector:
# # # #     def __init__(self, trigger_distance=150, cooldown=1.2):
# # # #         self.anchor_x = None
# # # #         self.trigger_distance = trigger_distance
# # # #         self.cooldown = cooldown
# # # #         self.last_fire_time = 0

# # # #     def process(self, current_x, is_active):
# # # #         if not is_active:
# # # #             self.anchor_x = None
# # # #             return "IDLE", 0.0

# # # #         if time.time() - self.last_fire_time < self.cooldown:
# # # #             return "COOLDOWN", 0.0

# # # #         if self.anchor_x is None:
# # # #             self.anchor_x = current_x
# # # #             return "ANCHORED", 0.0

# # # #         delta_x = current_x - self.anchor_x
# # # #         progress = min(abs(delta_x) / self.trigger_distance, 1.0)

# # # #         if delta_x > self.trigger_distance:
# # # #             pyautogui.hotkey('ctrl', 'left') # Triggers Mac Desktop Switch
# # # #             self.last_fire_time = time.time()
# # # #             self.anchor_x = None
# # # #             return "FIRED_RIGHT", 1.0
            
# # # #         elif delta_x < -self.trigger_distance:
# # # #             pyautogui.hotkey('ctrl', 'right')
# # # #             self.last_fire_time = time.time()
# # # #             self.anchor_x = None
# # # #             return "FIRED_LEFT", 1.0

# # # #         direction = "RIGHT >>>" if delta_x > 0 else "<<< LEFT"
# # # #         return f"SWIPING {direction}", progress






# # # import math
# # # import time
# # # import pyautogui

# # # class MarkVIIFilter:
# # #     def __init__(self, mincutoff=0.02, beta=0.001, dcutoff=1.0, freq=60):
# # #         self.freq = freq
# # #         self.mincutoff = mincutoff
# # #         self.beta = beta
# # #         self.dcutoff = dcutoff
# # #         self.x_prev = None
# # #         self.dx_prev = 0.0
# # #         self.t_prev = time.time()

# # #     def __call__(self, x, t=None):
# # #         if t is None: t = time.time()
# # #         if self.x_prev is None:
# # #             self.x_prev, self.t_prev = x, t
# # #             return x

# # #         t_e = max(t - self.t_prev, 1.0 / self.freq)
        
# # #         # Velocity calculation
# # #         dx = (x - self.x_prev) / t_e
# # #         a_d = (2 * math.pi * self.dcutoff * t_e) / ((2 * math.pi * self.dcutoff * t_e) + 1)
# # #         dx_hat = a_d * dx + (1 - a_d) * self.dx_prev

# # #         # Dynamic Cutoff (Lower = more stable, Higher = faster)
# # #         cutoff = self.mincutoff + self.beta * abs(dx_hat)
# # #         a = (2 * math.pi * cutoff * t_e) / ((2 * math.pi * cutoff * t_e) + 1)
        
# # #         # Predictive Step: Offset the lag by adding a fraction of the velocity
# # #         prediction_factor = 0.15 # Adjust this to "feel" the lag disappear
# # #         x_hat = a * x + (1 - a) * self.x_prev
# # #         x_predicted = x_hat + (dx_hat * prediction_factor * t_e)

# # #         self.x_prev, self.dx_prev, self.t_prev = x_hat, dx_hat, t
# # #         return x_predicted

# # # class SwipeDetector:
# # #     def __init__(self, trigger_distance=140, cooldown=1.2):
# # #         self.anchor_x = None
# # #         self.trigger_distance = trigger_distance
# # #         self.cooldown = cooldown
# # #         self.last_fire_time = 0

# # #     def process(self, current_x, is_active):
# # #         if not is_active:
# # #             self.anchor_x = None
# # #             return "IDLE", 0.0
# # #         if time.time() - self.last_fire_time < self.cooldown:
# # #             return "LOCKED", 0.0
# # #         if self.anchor_x is None:
# # #             self.anchor_x = current_x
# # #             return "READY", 0.0

# # #         delta_x = current_x - self.anchor_x
# # #         progress = min(abs(delta_x) / self.trigger_distance, 1.0)

# # #         if delta_x > self.trigger_distance:
# # #             pyautogui.hotkey('ctrl', 'left')
# # #             self.last_fire_time = time.time()
# # #             self.anchor_x = None
# # #             return "SUCCESS", 1.0
# # #         elif delta_x < -self.trigger_distance:
# # #             pyautogui.hotkey('ctrl', 'right')
# # #             self.last_fire_time = time.time()
# # #             self.anchor_x = None
# # #             return "SUCCESS", 1.0

# # #         return "SWIPING", progress










# # import math
# # import time
# # import pyautogui
# # import cv2
# # import numpy as np

# # class OneEuroFilter:
# #     def __init__(self, mincutoff=0.005, beta=0.01, dcutoff=1.0, freq=60):
# #         self.freq, self.mincutoff, self.beta, self.dcutoff = freq, mincutoff, beta, dcutoff
# #         self.x_prev, self.dx_prev, self.t_prev = None, 0.0, time.time()

# #     def __call__(self, x, t=None):
# #         if t is None: t = time.time()
# #         if self.x_prev is None:
# #             self.x_prev, self.t_prev = x, t
# #             return x
# #         t_e = max(t - self.t_prev, 1.0 / self.freq)
# #         dx = (x - self.x_prev) / t_e
# #         a_d = (2 * math.pi * self.dcutoff * t_e) / ((2 * math.pi * self.dcutoff * t_e) + 1)
# #         dx_hat = a_d * dx + (1 - a_d) * self.dx_prev
# #         cutoff = self.mincutoff + self.beta * abs(dx_hat)
# #         a = (2 * math.pi * cutoff * t_e) / ((2 * math.pi * cutoff * t_e) + 1)
# #         x_hat = a * x + (1 - a) * self.x_prev
# #         self.x_prev, self.dx_prev, self.t_prev = x_hat, dx_hat, t
# #         return x_hat

# # class CyberHUD:
# #     """Renders a futuristic, Stark-tech style interface."""
# #     def __init__(self):
# #         self.C_CYAN = (255, 200, 0)
# #         self.C_ORANGE = (0, 140, 255)
# #         self.C_RED = (0, 0, 255)
# #         self.C_BG = (20, 15, 10)
# #         self.angle = 0

# #     def draw(self, frame, state, x, y, tension):
# #         self.angle += 2 # Rotate elements
        
# #         # Darken Background for Holographic Pop
# #         overlay = frame.copy()
# #         cv2.rectangle(overlay, (0, 0), (frame.shape[1], frame.shape[0]), self.C_BG, -1)
# #         frame = cv2.addWeighted(overlay, 0.6, frame, 0.4, 0)

# #         # Draw Grid
# #         for i in range(0, frame.shape[1], 80):
# #             cv2.line(frame, (i, 0), (i, frame.shape[0]), (40, 40, 40), 1)
# #         for i in range(0, frame.shape[0], 80):
# #             cv2.line(frame, (0, i), (frame.shape[1], i), (40, 40, 40), 1)

# #         # Draw Target Reticle at Palm Center
# #         if state != "SEARCHING":
# #             color = self.C_RED if state == "CLICK" else self.C_ORANGE if state == "TENSION" else self.C_CYAN
            
# #             # Outer rotating ring
# #             cv2.ellipse(frame, (int(x), int(y)), (30, 30), self.angle, 0, 270, color, 1)
# #             cv2.ellipse(frame, (int(x), int(y)), (20, 20), -self.angle, 0, 270, color, 2)
            
# #             # Crosshairs
# #             cv2.line(frame, (int(x)-40, int(y)), (int(x)+40, int(y)), color, 1)
# #             cv2.line(frame, (int(x), int(y)-40), (int(x), int(y)+40), color, 1)

# #             # Telemetry Data
# #             cv2.putText(frame, f"SYS: {state}", (int(x) + 40, int(y) - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
# #             cv2.putText(frame, f"TNS: {tension:.2f}", (int(x) + 40, int(y) + 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)

# #         # Global HUD Info
# #         cv2.putText(frame, "MARK IX - KINETIC CORE", (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, self.C_CYAN, 1)
# #         return frame







# import math
# import time
# import cv2
# import numpy as np

# class OneEuroFilter:
#     def __init__(self, mincutoff=0.005, beta=0.01, dcutoff=1.0, freq=60):
#         self.freq, self.mincutoff, self.beta, self.dcutoff = freq, mincutoff, beta, dcutoff
#         self.x_prev, self.dx_prev, self.t_prev = None, 0.0, time.time()

#     def __call__(self, x, t=None):
#         if t is None: t = time.time()
#         if self.x_prev is None:
#             self.x_prev, self.t_prev = x, t
#             return x
#         t_e = max(t - self.t_prev, 1.0 / self.freq)
#         dx = (x - self.x_prev) / t_e
#         a_d = (2 * math.pi * self.dcutoff * t_e) / ((2 * math.pi * self.dcutoff * t_e) + 1)
#         dx_hat = a_d * dx + (1 - a_d) * self.dx_prev
#         cutoff = self.mincutoff + self.beta * abs(dx_hat)
#         a = (2 * math.pi * cutoff * t_e) / ((2 * math.pi * cutoff * t_e) + 1)
#         x_hat = a * x + (1 - a) * self.x_prev
#         self.x_prev, self.dx_prev, self.t_prev = x_hat, dx_hat, t
#         return x_hat

# class CyberHUD:
#     """Renders a futuristic, Stark-tech style holographic interface."""
#     def __init__(self):
#         self.C_CYAN = (255, 200, 0)
#         self.C_ORANGE = (0, 140, 255)
#         self.C_RED = (0, 0, 255)
#         self.C_BG_TINT = (20, 15, 10)
#         self.C_GRID = (40, 40, 40)
#         self.angle = 0
#         self.data_color = (200, 200, 200)

#     def draw(self, frame, state, x, y, tension):
#         # 1. Darken Background with Cyber Tint for Holographic Pop
#         overlay = frame.copy()
#         cv2.rectangle(overlay, (0, 0), (frame.shape[1], frame.shape[0]), self.C_BG_TINT, -1)
#         frame = cv2.addWeighted(overlay, 0.6, frame, 0.4, 0)

#         # 2. Draw Faint Fusturistic Grid
#         for i in range(0, frame.shape[1], 80):
#             cv2.line(frame, (i, 0), (i, frame.shape[0]), self.C_GRID, 1)
#         for i in range(0, frame.shape[0], 80):
#             cv2.line(frame, (0, i), (frame.shape[1], i), self.C_GRID, 1)

#         # 3. Draw Reticle & Animations at Palm Center
#         if state != "SEARCHING":
#             self.angle += 3 # Rotate inner rings
            
#             color = self.C_RED if state == "CLICK" else self.C_ORANGE if state == "TENSION" else self.C_CYAN
            
#             # Inner rotating pattern segment
#             cv2.ellipse(frame, (int(x), int(y)), (30, 30), self.angle, 0, 270, color, 1)
#             cv2.ellipse(frame, (int(x), int(y)), (20, 20), -self.angle, 0, 270, color, 2)
            
#             # Fixed outer ring segment & dashes
#             for i in range(0, 360, 30):
#                 rad = math.radians(i + self.angle)
#                 cx, cy = x + 38 * math.cos(rad), y + 38 * math.sin(rad)
#                 cv2.circle(frame, (int(cx), int(cy)), 1, color, -1)
            
#             # Static Crosshairs
#             cv2.line(frame, (int(x)-40, int(y)), (int(x)+40, int(y)), color, 1)
#             cv2.line(frame, (int(x), int(y)-40), (int(x), int(y)+40), color, 1)

#             # Telemetry Data readouts
#             cv2.putText(frame, f"MODE: {state}", (int(x) + 40, int(y) - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
#             cv2.putText(frame, f"TENSION: {tension:.2f}", (int(x) + 40, int(y) + 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)

#         # Global HUD elements
#         cv2.putText(frame, "MARK VII - Holographic CORE", (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, self.C_CYAN, 1)
#         return frame







# mark 9.1 patch 
import math
import time
import cv2
import numpy as np

class OneEuroFilter:
    def __init__(self, mincutoff=0.002, beta=0.005, dcutoff=1.0, freq=60):
        # mincutoff lowered to 0.002 for extreme base stability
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

class CyberHUD:
    """Renders a MASSIVE, futuristic holographic interface."""
    def __init__(self):
        self.C_CYAN = (255, 200, 0)
        self.C_ORANGE = (0, 140, 255)
        self.C_RED = (0, 0, 255)
        self.C_CLUTCH = (150, 150, 150)
        self.C_BG_TINT = (15, 10, 5)
        self.angle = 0

    def draw(self, frame, state, x, y, tension):
        # 1. Holographic Background Tint
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (frame.shape[1], frame.shape[0]), self.C_BG_TINT, -1)
        frame = cv2.addWeighted(overlay, 0.7, frame, 0.3, 0)

        # 2. Tech Grid
        for i in range(0, frame.shape[1], 100):
            cv2.line(frame, (i, 0), (i, frame.shape[0]), (30, 30, 30), 1)
        for i in range(0, frame.shape[0], 100):
            cv2.line(frame, (0, i), (frame.shape[1], i), (30, 30, 30), 1)

        # 3. MASSIVE Targeting Reticle
        if state != "SEARCHING":
            self.angle += 4 # Faster rotation for visual flair
            
            # Determine color based on state
            if state == "CLICK": color = self.C_RED
            elif state == "TENSION": color = self.C_ORANGE
            elif state == "CLUTCH (LIFTED)": color = self.C_CLUTCH
            else: color = self.C_CYAN
            
            cx, cy = int(x), int(y)

            # --- INNER RING (Thick, reversed) ---
            cv2.ellipse(frame, (cx, cy), (35, 35), -self.angle, 0, 270, color, 3)
            
            # --- MIDDLE RING (Dashed, rotating forward) ---
            cv2.ellipse(frame, (cx, cy), (55, 55), self.angle, 0, 300, color, 1)
            
            # --- OUTER RADAR RING (Massive boundary) ---
            for i in range(0, 360, 20):
                rad = math.radians(i + (self.angle * 0.5))
                px, py = cx + 80 * math.cos(rad), cy + 80 * math.sin(rad)
                cv2.circle(frame, (int(px), int(py)), 2, color, -1)
            
            # --- EXTENDED CROSSHAIRS ---
            cv2.line(frame, (cx - 100, cy), (cx - 40, cy), color, 1)
            cv2.line(frame, (cx + 40, cy), (cx + 100, cy), color, 1)
            cv2.line(frame, (cx, cy - 100), (cx, cy - 40), color, 1)
            cv2.line(frame, (cx, cy + 40), (cx, cy + 100), color, 1)

            # --- CORNER BRACKETS ---
            s = 40 # Size of brackets
            cv2.line(frame, (cx - s, cy - s), (cx - s + 15, cy - s), color, 2)
            cv2.line(frame, (cx - s, cy - s), (cx - s, cy - s + 15), color, 2)
            cv2.line(frame, (cx + s, cy + s), (cx + s - 15, cy + s), color, 2)
            cv2.line(frame, (cx + s, cy + s), (cx + s, cy + s - 15), color, 2)

            # --- READOUTS ---
            cv2.putText(frame, f"MODE: {state}", (cx + 60, cy - 30), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
            cv2.putText(frame, f"TENSION: {tension:.2f}", (cx + 60, cy + 30), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
            cv2.putText(frame, "TARGET LOCKED", (cx - 100, cy - 60), cv2.FONT_HERSHEY_SIMPLEX, 0.4, color, 1)

        cv2.putText(frame, "JARVIS MARK IX.1 - HIGH STABILITY", (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, self.C_CYAN, 2)
        return frame