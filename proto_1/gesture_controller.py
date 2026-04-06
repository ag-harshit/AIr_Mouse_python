# # import pyautogui
# # import time
# # import numpy as np
# # from utils import apply_smoothing, calculate_distance

# # # Disable failsafe to prevent crashes when the cursor hits macOS screen corners
# # pyautogui.FAILSAFE = False

# # # State management variables
# # prev_x, prev_y = 0, 0
# # last_click_time = 0
# # CLICK_COOLDOWN = 0.5

# # def cursor_control(x, y, screen_w, screen_h, cam_w, cam_h, margin):
# #     """Maps camera coordinates to screen resolution and applies smoothing."""
# #     global prev_x, prev_y

# #     # Interpolate using the 'safe margin' so users don't have to push hands off-camera
# #     screen_x = np.interp(x, (margin, cam_w - margin), (0, screen_w))
# #     screen_y = np.interp(y, (margin, cam_h - margin), (0, screen_h))

# #     # Apply mathematical smoothing to eliminate jitter
# #     curr_x = apply_smoothing(prev_x, screen_x, smoothing_factor=5)
# #     curr_y = apply_smoothing(prev_y, screen_y, smoothing_factor=5)

# #     # Execute movement
# #     pyautogui.moveTo(curr_x, curr_y)

# #     # Update state
# #     prev_x, prev_y = curr_x, curr_y

# # def gesture_detection(lms_list, fingers, screen_w, screen_h, cam_w, cam_h, margin):
# #     """Parses finger states into actionable mouse commands."""
# #     global last_click_time

# #     if not lms_list or not fingers:
# #         return "Lost"

# #     x1, y1 = lms_list[8][1], lms_list[8][2]   # Index Tip
# #     x2, y2 = lms_list[12][1], lms_list[12][2] # Middle Tip

# #     # 1. All fingers down -> Pause (Fist)
# #     if fingers.count(1) == 0:
# #         return "Paused"

# #     # 2. Index AND Middle up -> Click
# #     elif fingers[1] == 1 and fingers[2] == 1:
# #         # Prevent accidental clicks by ensuring fingers are close together
# #         dist = calculate_distance((x1, y1), (x2, y2))
# #         if dist < 45:
# #             current_time = time.time()
# #             if current_time - last_click_time > CLICK_COOLDOWN:
# #                 pyautogui.click()
# #                 last_click_time = current_time
# #                 return "Left Click"
# #             return "Click Cooldown"
# #         else:
# #             return "Idle (Fingers Spread)"

# #     # 3. ONLY Index up -> Move
# #     elif fingers[1] == 1 and fingers[2] == 0:
# #         cursor_control(x1, y1, screen_w, screen_h, cam_w, cam_h, margin)
# #         return "Move"

# #     return "Tracking"





# # import pyautogui
# # import time
# # import numpy as np
# # from utils import SmoothFilter

# # pyautogui.FAILSAFE = False
# # # Lower pause means faster response (macOS default is 0.1)
# # pyautogui.PAUSE = 0 

# # # Settings
# # SENSITIVITY = 1.8  # Increase this to move the mouse faster with less hand effort
# # SMOOTHING = 0.65   # 0.0 to 1.0. Higher = smoother but more "floaty"
# # filter = SmoothFilter(smoothing=SMOOTHING)

# # last_click_time = 0

# # def cursor_control(x, y, cam_w, cam_h, screen_w, screen_h, margin):
# #     # 1. Map coordinates with a Margin (Box)
# #     # We use a smaller active area so you don't have to reach the camera edges
# #     x_mapped = np.interp(x, (margin, cam_w - margin), (0, screen_w))
# #     y_mapped = np.interp(y, (margin, cam_h - margin), (0, screen_h))

# #     # 2. Apply Sensitivity
# #     center_x, center_y = screen_w / 2, screen_h / 2
# #     x_final = center_x + (x_mapped - center_x) * SENSITIVITY
# #     y_final = center_y + (y_mapped - center_y) * SENSITIVITY

# #     # 3. Clip to screen bounds
# #     x_final = np.clip(x_final, 0, screen_w - 1)
# #     y_final = np.clip(y_final, 0, screen_h - 1)

# #     # 4. Filter Jitter
# #     sm_x, sm_y = filter.update(x_final, y_final)

# #     # 5. Fast Move
# #     pyautogui.moveTo(sm_x, sm_y, _pause=False)

# # def gesture_detection(lms_list, fingers, cam_w, cam_h, screen_w, screen_h, margin):
# #     global last_click_time
    
# #     if not lms_list: return "No Hand"

# #     # Coordinates
# #     idx_tip = (lms_list[8][1], lms_list[8][2])
# #     mid_tip = (lms_list[12][1], lms_list[12][2])

# #     # GESTURE: ONLY INDEX UP -> MOVE
# #     if fingers[1] == 1 and fingers[2] == 0:
# #         cursor_control(idx_tip[0], idx_tip[1], cam_w, cam_h, screen_w, screen_h, margin)
# #         return "Moving"

# #     # GESTURE: INDEX + MIDDLE TOGETHER -> CLICK
# #     elif fingers[1] == 1 and fingers[2] == 1:
# #         # Distance between index and middle
# #         dist = np.hypot(idx_tip[0] - mid_tip[0], idx_tip[1] - mid_tip[1])
        
# #         if dist < 40: # Fingers touching
# #             curr_t = time.time()
# #             if curr_t - last_click_time > 0.4:
# #                 pyautogui.click()
# #                 last_click_time = curr_t
# #                 return "Click!!"
# #         else:
# #             # If fingers are up but spread, still move the mouse (easier navigation)
# #             cursor_control(idx_tip[0], idx_tip[1], cam_w, cam_h, screen_w, screen_h, margin)
# #             return "Ready to Click"

# #     return "Idle"






# import pyautogui
# import time
# import numpy as np
# from utils import KalmanLite

# # Mac Performance Optimization
# pyautogui.FAILSAFE = False
# pyautogui.PAUSE = 0 
# filter = KalmanLite(smoothing=0.2) # Lower = steadier, Higher = faster

# # Control Variables
# SENSITIVITY = 2.2  # High sensitivity for full-screen reach
# last_click_time = 0

# def cursor_control(x, y, cam_w, cam_h, screen_w, screen_h, margin):
#     # Mapping hand coordinates to screen coordinates
#     # We use a very small margin (20px) to maximize the "Trackpad" area
#     x_mapped = np.interp(x, (margin, cam_w - margin), (0, screen_w))
#     y_mapped = np.interp(y, (margin, cam_h - margin), (0, screen_h))

#     # Apply Acceleration logic
#     # This allows the cursor to reach the far corners of the Mac screen
#     center_x, center_y = screen_w / 2, screen_h / 2
#     x_final = center_x + (x_mapped - center_x) * SENSITIVITY
#     y_final = center_y + (y_mapped - center_y) * SENSITIVITY

#     # Prevent the cursor from leaving the screen
#     x_final = np.clip(x_final, 0, screen_w - 5)
#     y_final = np.clip(y_final, 0, screen_h - 5)

#     # Smooth the final coordinate
#     sm_x, sm_y = filter.apply(x_final, y_final)

#     # Execute movement
#     pyautogui.moveTo(sm_x, sm_y, _pause=False)

# def gesture_detection(lms_list, fingers, cam_w, cam_h, screen_w, screen_h, margin):
#     global last_click_time
#     if not lms_list: return "No Hand"

#     idx_tip = (lms_list[8][1], lms_list[8][2])
#     mid_tip = (lms_list[12][1], lms_list[12][2])

#     # GESTURE: INDEX UP (Movement)
#     # We now allow movement even if the middle finger is slightly up 
#     # to make navigation feel more natural.
#     if fingers[1] == 1:
#         # Check for Click (Index and Middle close together)
#         dist = np.hypot(idx_tip[0] - mid_tip[0], idx_tip[1] - mid_tip[1])
        
#         if fingers[2] == 1 and dist < 35:
#             curr_t = time.time()
#             if curr_t - last_click_time > 0.5:
#                 pyautogui.click()
#                 last_click_time = curr_t
#                 return "CLICKED"
        
#         # Always move the cursor if the index is up
#         cursor_control(idx_tip[0], idx_tip[1], cam_w, cam_h, screen_w, screen_h, margin)
#         return "TRACKING"

#     return "PAUSED"










import pyautogui
import time
import numpy as np
from utils import AdaptiveFilter

pyautogui.PAUSE = 0
pyautogui.FAILSAFE = False
filter = AdaptiveFilter()

# State Management
click_counter = 0
is_clicked = False
COOLDOWN = 0.6
last_action_time = 0

def cursor_control(x, y, cam_w, cam_h, screen_w, screen_h):
    # Use 90% of camera as active area (User-friendly mapping)
    pad = 40 
    x_mapped = np.interp(x, (pad, cam_w - pad), (0, screen_w))
    y_mapped = np.interp(y, (pad, cam_h - pad), (0, screen_h))
    
    sm_x, sm_y = filter.smooth(x_mapped, y_mapped)
    pyautogui.moveTo(sm_x, sm_y, _pause=False)

def gesture_detection(lms_list, fingers, cam_w, cam_h, screen_w, screen_h):
    global click_counter, is_clicked, last_action_time
    
    if not lms_list: return "Searching..."

    idx_tip = lms_list[8]  # Index
    mid_tip = lms_list[12] # Middle
    thumb_tip = lms_list[4] # Thumb

    # 1. MOVEMENT (Standard pointing)
    # We move even if fingers are slightly apart to keep it fluid
    if fingers[1] == 1:
        cursor_control(idx_tip[1], idx_tip[2], cam_w, cam_h, screen_w, screen_h)
        
        # 2. CLICK LOGIC (The "Pinch" or "Double Finger" trigger)
        # Check distance between index and thumb OR index and middle
        dist = np.hypot(idx_tip[1] - mid_tip[1], idx_tip[2] - mid_tip[2])
        
        if fingers[2] == 1 and dist < 35:
            click_counter += 1
            # Require 3 consecutive frames of "pinching" to confirm click
            if click_counter > 3 and (time.time() - last_action_time) > COOLDOWN:
                pyautogui.click()
                last_action_time = time.time()
                click_counter = 0
                return "CLICKED"
        else:
            click_counter = 0 # Reset if fingers move apart
            
        return "MOVING"

    return "IDLE"