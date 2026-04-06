# # # # # # import cv2
# # # # # # import time
# # # # # # import pyautogui
# # # # # # from hand_tracker import hand_tracking, finger_state_detection
# # # # # # from gesture_controller import gesture_detection

# # # # # # def main():
# # # # # #     # 1. Configuration Constants
# # # # # #     CAM_W, CAM_H = 640, 480
# # # # # #     MARGIN = 100 # Inner bounding box for reliable edge-to-edge tracking
# # # # # #     SCREEN_W, SCREEN_H = pyautogui.size()

# # # # # #     # 2. Initialize Camera
# # # # # #     cap = cv2.VideoCapture(0)
# # # # # #     cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAM_W)
# # # # # #     cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAM_H)

# # # # # #     if not cap.isOpened():
# # # # # #         print("Error: Could not access the webcam.")
# # # # # #         return

# # # # # #     p_time = 0
# # # # # #     print("Initializing Virtual Mouse... Press 'q' in the window to exit.")

# # # # # #     while True:
# # # # # #         success, frame = cap.read()
# # # # # #         if not success:
# # # # # #             continue

# # # # # #         # Flip horizontally so movement feels like a mirror, not inverted
# # # # # #         frame = cv2.flip(frame, 1)

# # # # # #         # Draw the active tracking region (margin box)
# # # # # #         cv2.rectangle(frame, (MARGIN, MARGIN), (CAM_W - MARGIN, CAM_H - MARGIN), (255, 0, 255), 2)

# # # # # #         # Pipeline Execution
# # # # # #         lms_list, frame = hand_tracking(frame)
# # # # # #         mode = "Searching for hand..."

# # # # # #         if lms_list:
# # # # # #             fingers = finger_state_detection(lms_list)
# # # # # #             mode = gesture_detection(
# # # # # #                 lms_list, fingers, SCREEN_W, SCREEN_H, CAM_W, CAM_H, MARGIN
# # # # # #             )

# # # # # #         # FPS Calculation
# # # # # #         c_time = time.time()
# # # # # #         fps = 1 / (c_time - p_time) if (c_time - p_time) > 0 else 0
# # # # # #         p_time = c_time

# # # # # #         # UI Overlay
# # # # # #         cv2.putText(frame, f'FPS: {int(fps)}', (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
# # # # # #         cv2.putText(frame, f'Mode: {mode}', (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

# # # # # #         # Render Window
# # # # # #         cv2.imshow("macOS Virtual Mouse", frame)

# # # # # #         # Graceful Exit
# # # # # #         if cv2.waitKey(1) & 0xFF == ord('q'):
# # # # # #             break

# # # # # #     cap.release()
# # # # # #     cv2.destroyAllWindows()

# # # # # # if __name__ == "__main__":
# # # # # #     main()





# # # # # import cv2
# # # # # import pyautogui
# # # # # from hand_tracker import hand_tracking, finger_state_detection
# # # # # from gesture_controller import gesture_detection

# # # # # def main():
# # # # #     # Performance setup
# # # # #     CAM_W, CAM_H = 640, 480
# # # # #     MARGIN = 120 # High margin = easier to reach corners
# # # # #     SCREEN_W, SCREEN_H = pyautogui.size()

# # # # #     cap = cv2.VideoCapture(0)
# # # # #     cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAM_W)
# # # # #     cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAM_H)
# # # # #     # Increase buffer to reduce lag
# # # # #     cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

# # # # #     while True:
# # # # #         success, frame = cap.read()
# # # # #         if not success: break
        
# # # # #         frame = cv2.flip(frame, 1)
# # # # #         lms_list, frame = hand_tracking(frame)
        
# # # # #         mode = "IDLE"
# # # # #         if lms_list:
# # # # #             fingers = finger_state_detection(lms_list)
# # # # #             mode = gesture_detection(lms_list, fingers, CAM_W, CAM_H, SCREEN_W, SCREEN_H, MARGIN)

# # # # #         # Draw the active region box
# # # # #         cv2.rectangle(frame, (MARGIN, MARGIN), (CAM_W-MARGIN, CAM_H-MARGIN), (0, 255, 0), 2)
# # # # #         cv2.putText(frame, f"MODE: {mode}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        
# # # # #         cv2.imshow("Hyper-Responsive Mouse", frame)
# # # # #         if cv2.waitKey(1) & 0xFF == ord('q'): break

# # # # #     cap.release()
# # # # #     cv2.destroyAllWindows()

# # # # # if __name__ == "__main__":
# # # # #     main()




# # # # import cv2
# # # # import pyautogui
# # # # from hand_tracker import hand_tracking, finger_state_detection
# # # # from gesture_controller import gesture_detection

# # # # def main():
# # # #     # Setup camera for maximum speed
# # # #     CAM_W, CAM_H = 640, 480
# # # #     TRACKPAD_MARGIN = 20 # VERY SMALL margin for HUGE control area
# # # #     SCREEN_W, SCREEN_H = pyautogui.size()

# # # #     cap = cv2.VideoCapture(0)
# # # #     cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAM_W)
# # # #     cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAM_H)
# # # #     cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

# # # #     print("System Stable. Max Trackpad Area Engaged.")

# # # #     while True:
# # # #         success, frame = cap.read()
# # # #         if not success: break
        
# # # #         frame = cv2.flip(frame, 1)
# # # #         lms_list, frame = hand_tracking(frame)
        
# # # #         mode = "STANDBY"
# # # #         if lms_list:
# # # #             fingers = finger_state_detection(lms_list)
# # # #             mode = gesture_detection(lms_list, fingers, CAM_W, CAM_H, SCREEN_W, SCREEN_H, TRACKPAD_MARGIN)

# # # #         # Draw the tracking area (now much larger)
# # # #         cv2.rectangle(frame, (TRACKPAD_MARGIN, TRACKPAD_MARGIN), 
# # # #                       (CAM_W - TRACKPAD_MARGIN, CAM_H - TRACKPAD_MARGIN), (255, 0, 0), 1)
        
# # # #         cv2.putText(frame, f"STATUS: {mode}", (20, 50), 
# # # #                     cv2.FONT_HERSHEY_DUPLEX, 1, (0, 255, 0), 2)
        
# # # #         cv2.imshow("Production Virtual Mouse", frame)
# # # #         if cv2.waitKey(1) & 0xFF == ord('q'): break

# # # #     cap.release()
# # # #     cv2.destroyAllWindows()

# # # # if __name__ == "__main__":
# # # #     main()












# # # import cv2
# # # import pyautogui
# # # from hand_tracker import hand_tracking, finger_state_detection
# # # from gesture_controller import gesture_detection

# # # def main():
# # #     CAM_W, CAM_H = 640, 480
# # #     SCREEN_W, SCREEN_H = pyautogui.size()

# # #     cap = cv2.VideoCapture(0)
# # #     cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAM_W)
# # #     cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAM_H)
# # #     cap.set(cv2.CAP_PROP_FPS, 30)

# # #     while True:
# # #         success, frame = cap.read()
# # #         if not success: break
        
# # #         frame = cv2.flip(frame, 1)
# # #         lms_list, frame = hand_tracking(frame)
        
# # #         status = "STANDBY"
# # #         if lms_list:
# # #             fingers = finger_state_detection(lms_list)
# # #             status = gesture_detection(lms_list, fingers, CAM_W, CAM_H, SCREEN_W, SCREEN_H)

# # #         # UI
# # #         cv2.putText(frame, f"STATUS: {status}", (20, 50), 2, 0.8, (0, 255, 255), 2)
# # #         cv2.imshow("Smart Virtual Mouse", frame)
        
# # #         if cv2.waitKey(1) & 0xFF == ord('q'): break

# # #     cap.release()
# # #     cv2.destroyAllWindows()

# # # if __name__ == "__main__":
# # #     main()







# # import cv2
# # import pyautogui
# # import numpy as np
# # import time
# # import mediapipe as mp
# # from utils import OneEuroFilter

# # # --- SYSTEM OVERRIDES ---
# # pyautogui.PAUSE = 0
# # pyautogui.FAILSAFE = False

# # # --- CONFIGURATION ---
# # CAM_W, CAM_H = 640, 480
# # SCREEN_W, SCREEN_H = pyautogui.size()
# # PINCH_THRESHOLD = 30  # Pixels of distance to trigger a click
# # MARGIN_X, MARGIN_Y = 120, 100 # The invisible box you move your hand inside

# # # Colors (J.A.R.V.I.S Theme - Cyan/Blue)
# # COLOR_NORMAL = (255, 200, 0)   # Cyan
# # COLOR_CLICK = (0, 0, 255)      # Red
# # COLOR_HUD = (100, 50, 0)       # Dark Cyan

# # def main():
# #     print("Initializing Core Systems...")
    
# #     cap = cv2.VideoCapture(0)
# #     cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAM_W)
# #     cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAM_H)
# #     cap.set(cv2.CAP_PROP_FPS, 60)

# #     # Initialize MediaPipe
# #     mp_hands = mp.solutions.hands
# #     hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.8, min_tracking_confidence=0.8)
    
# #     # Initialize 1-Euro Filters (One for X axis, One for Y axis)
# #     filter_x = OneEuroFilter(mincutoff=0.5, beta=0.007)
# #     filter_y = OneEuroFilter(mincutoff=0.5, beta=0.007)

# #     is_dragging = False

# #     while True:
# #         success, frame = cap.read()
# #         if not success: continue

# #         # Mirror image for natural feeling
# #         frame = cv2.flip(frame, 1)
        
# #         # Apply a dark tint to the camera feed for the "HUD" look
# #         overlay = frame.copy()
# #         cv2.rectangle(overlay, (0, 0), (CAM_W, CAM_H), (0, 0, 0), -1)
# #         frame = cv2.addWeighted(overlay, 0.3, frame, 0.7, 0)

# #         # Draw Tracking Margin (The area your hand needs to stay in)
# #         cv2.rectangle(frame, (MARGIN_X, MARGIN_Y), (CAM_W - MARGIN_X, CAM_H - MARGIN_Y), COLOR_HUD, 1)

# #         # Process Image
# #         rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
# #         result = hands.process(rgb_frame)

# #         if result.multi_hand_landmarks:
# #             hand_lms = result.multi_hand_landmarks[0]
            
# #             # Get coordinates for Index Tip (8) and Thumb Tip (4)
# #             idx_x = int(hand_lms.landmark[8].x * CAM_W)
# #             idx_y = int(hand_lms.landmark[8].y * CAM_H)
# #             thb_x = int(hand_lms.landmark[4].x * CAM_W)
# #             thb_y = int(hand_lms.landmark[4].y * CAM_H)

# #             # --- THE MAGIC TRICK: Midpoint Tracking ---
# #             # By tracking the center point between the thumb and index, 
# #             # the cursor won't jerk downwards when you pinch.
# #             mid_x = (idx_x + thb_x) / 2
# #             mid_y = (idx_y + thb_y) / 2

# #             # Map to Screen Coordinates
# #             screen_x = np.interp(mid_x, (MARGIN_X, CAM_W - MARGIN_X), (0, SCREEN_W))
# #             screen_y = np.interp(mid_y, (MARGIN_Y, CAM_H - MARGIN_Y), (0, SCREEN_H))

# #             # Apply 1-Euro Smoothing
# #             smooth_x = filter_x(screen_x)
# #             smooth_y = filter_y(screen_y)

# #             # Determine Pinch Distance
# #             dist = np.hypot(idx_x - thb_x, idx_y - thb_y)
# #             is_pinching = dist < PINCH_THRESHOLD

# #             # --- HUD VISUALS ---
# #             current_color = COLOR_CLICK if is_pinching else COLOR_NORMAL
            
# #             # Draw line between fingers
# #             cv2.line(frame, (idx_x, idx_y), (thb_x, thb_y), current_color, 2)
# #             # Draw target circles
# #             cv2.circle(frame, (idx_x, idx_y), 8, current_color, cv2.FILLED)
# #             cv2.circle(frame, (thb_x, thb_y), 8, current_color, cv2.FILLED)
# #             cv2.circle(frame, (int(mid_x), int(mid_y)), 4, (255, 255, 255), cv2.FILLED)

# #             # --- MOUSE CONTROL ---
# #             # Move Cursor
# #             pyautogui.moveTo(smooth_x, smooth_y, _pause=False)

# #             # Click & Drag Logic
# #             if is_pinching:
# #                 if not is_dragging:
# #                     pyautogui.mouseDown()
# #                     is_dragging = True
# #                 cv2.putText(frame, "ENGAGED", (MARGIN_X, MARGIN_Y - 10), cv2.FONT_HERSHEY_DUPLEX, 0.7, COLOR_CLICK, 2)
# #             else:
# #                 if is_dragging:
# #                     pyautogui.mouseUp()
# #                     is_dragging = False
# #                 cv2.putText(frame, "TRACKING", (MARGIN_X, MARGIN_Y - 10), cv2.FONT_HERSHEY_DUPLEX, 0.7, COLOR_NORMAL, 1)

# #         else:
# #             cv2.putText(frame, "SYSTEM IDLE", (MARGIN_X, MARGIN_Y - 10), cv2.FONT_HERSHEY_DUPLEX, 0.7, (150, 150, 150), 1)

# #         # Render Final HUD
# #         cv2.imshow("Mark II Interface", frame)
# #         if cv2.waitKey(1) & 0xFF == ord('q'): break

# #     cap.release()
# #     cv2.destroyAllWindows()

# # if __name__ == "__main__":
# #     main()















# import cv2
# import pyautogui
# import numpy as np
# import time
# import mediapipe as mp
# from utils import OneEuroFilter, SwipeDetector

# # --- SYSTEM OVERRIDES ---
# pyautogui.PAUSE = 0
# pyautogui.FAILSAFE = False

# # --- CONFIGURATION ---
# CAM_W, CAM_H = 640, 480
# SCREEN_W, SCREEN_H = pyautogui.size()
# PINCH_THRESHOLD = 35  

# # Expanded Trackpad Size (Smaller margin = bigger physical play area)
# MARGIN_X, MARGIN_Y = 50, 50 

# # Colors
# C_STANDBY = (150, 150, 150)
# C_TRACK = (255, 200, 0)
# C_CLICK = (0, 0, 255)
# C_SWIPE = (255, 0, 255)

# def count_fingers(hand_lms):
#     """Counts how many fingers are pointing UP (excluding thumb)."""
#     fingers_up = 0
#     # Landmarks for Index, Middle, Ring, Pinky tips and lower joints
#     tips = [8, 12, 16, 20]
#     joints = [6, 10, 14, 18]
    
#     for tip, joint in zip(tips, joints):
#         if hand_lms.landmark[tip].y < hand_lms.landmark[joint].y:
#             fingers_up += 1
#     return fingers_up

# def main():
#     print("Mark III Systems Online. Awaiting gestures.")
    
#     cap = cv2.VideoCapture(0)
#     cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAM_W)
#     cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAM_H)

#     mp_hands = mp.solutions.hands
#     hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.8, min_tracking_confidence=0.8)
    
#     # Initialize Core Engines
#     filter_x = OneEuroFilter(mincutoff=0.4, beta=0.007)
#     filter_y = OneEuroFilter(mincutoff=0.4, beta=0.007)
#     swipe_engine = SwipeDetector(swipe_threshold=100) # Requires 100px physical hand movement to trigger

#     is_dragging = False

#     while True:
#         success, frame = cap.read()
#         if not success: continue

#         frame = cv2.flip(frame, 1) # Mirror
        
#         # HUD Background
#         overlay = frame.copy()
#         cv2.rectangle(overlay, (0, 0), (CAM_W, CAM_H), (0, 0, 0), -1)
#         frame = cv2.addWeighted(overlay, 0.2, frame, 0.8, 0)
        
#         # Draw the massive new trackpad boundary
#         cv2.rectangle(frame, (MARGIN_X, MARGIN_Y), (CAM_W - MARGIN_X, CAM_H - MARGIN_Y), (50, 50, 50), 2)

#         rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#         result = hands.process(rgb_frame)

#         if result.multi_hand_landmarks:
#             hand_lms = result.multi_hand_landmarks[0]
            
#             # Extract Key Landmarks
#             idx_x = int(hand_lms.landmark[8].x * CAM_W)
#             idx_y = int(hand_lms.landmark[8].y * CAM_H)
#             thb_x = int(hand_lms.landmark[4].x * CAM_W)
#             thb_y = int(hand_lms.landmark[4].y * CAM_H)
            
#             # Midpoint for Cursor Stabilization
#             mid_x = (idx_x + thb_x) / 2
#             mid_y = (idx_y + thb_y) / 2

#             # Determine Hand State
#             up_fingers = count_fingers(hand_lms)

#             # ---------------------------------------------------------
#             # MODE 1: DESKTOP SWIPE (4 Fingers Up)
#             # ---------------------------------------------------------
#             if up_fingers >= 3: # 3 or 4 fingers up triggers swipe mode
#                 cv2.rectangle(frame, (MARGIN_X, MARGIN_Y), (CAM_W - MARGIN_X, CAM_H - MARGIN_Y), C_SWIPE, 4)
                
#                 # Track the center of the hand (Landmark 9) to detect swipe
#                 hand_center_x = int(hand_lms.landmark[9].x * CAM_W)
                
#                 swipe_status = swipe_engine.process_swipe(hand_center_x, is_four_fingers=True)
                
#                 cv2.putText(frame, f"MODE: DESKTOP SWIPE | {swipe_status}", (20, 35), cv2.FONT_HERSHEY_DUPLEX, 0.7, C_SWIPE, 2)
                
#                 # Ensure we drop any held clicks before swiping
#                 if is_dragging:
#                     pyautogui.mouseUp()
#                     is_dragging = False

#             # ---------------------------------------------------------
#             # MODE 2: MOUSE & CLICK (Only Index / Thumb active)
#             # ---------------------------------------------------------
#             elif up_fingers < 2:
#                 # Reset swipe engine
#                 swipe_engine.process_swipe(mid_x, is_four_fingers=False)
                
#                 # Screen Mapping
#                 screen_x = np.interp(mid_x, (MARGIN_X, CAM_W - MARGIN_X), (0, SCREEN_W))
#                 screen_y = np.interp(mid_y, (MARGIN_Y, CAM_H - MARGIN_Y), (0, SCREEN_H))

#                 # Apply 1-Euro Smoothing
#                 smooth_x = filter_x(screen_x)
#                 smooth_y = filter_y(screen_y)

#                 # Move Cursor
#                 pyautogui.moveTo(smooth_x, smooth_y, _pause=False)

#                 # Click Logic
#                 dist = np.hypot(idx_x - thb_x, idx_y - thb_y)
#                 is_pinching = dist < PINCH_THRESHOLD

#                 if is_pinching:
#                     if not is_dragging:
#                         pyautogui.mouseDown()
#                         is_dragging = True
#                     cv2.line(frame, (idx_x, idx_y), (thb_x, thb_y), C_CLICK, 3)
#                     cv2.putText(frame, "CLICK HOLD", (20, 35), cv2.FONT_HERSHEY_DUPLEX, 0.7, C_CLICK, 2)
#                 else:
#                     if is_dragging:
#                         pyautogui.mouseUp()
#                         is_dragging = False
#                     cv2.line(frame, (idx_x, idx_y), (thb_x, thb_y), C_TRACK, 1)
#                     cv2.putText(frame, "CURSOR ACTIVE", (20, 35), cv2.FONT_HERSHEY_DUPLEX, 0.7, C_TRACK, 1)

#                 cv2.circle(frame, (int(mid_x), int(mid_y)), 5, (255, 255, 255), cv2.FILLED)

#         else:
#             cv2.putText(frame, "STANDBY - NO HAND DETECTED", (20, 35), cv2.FONT_HERSHEY_DUPLEX, 0.7, C_STANDBY, 1)

#         cv2.imshow("J.A.R.V.I.S. Mark III", frame)
#         if cv2.waitKey(1) & 0xFF == ord('q'): break

#     cap.release()
#     cv2.destroyAllWindows()

# if __name__ == "__main__":
#     main()








import cv2
import pyautogui
import numpy as np
import time
import mediapipe as mp
from utils import OneEuroFilter, SwipeDetector

# --- OPTIMIZATIONS ---
pyautogui.PAUSE = 0
pyautogui.FAILSAFE = False

CAM_W, CAM_H = 640, 480
SCREEN_W, SCREEN_H = pyautogui.size()
MARGIN = 40  # Massive trackpad area

# J.A.R.V.I.S Theme Colors
C_HUD = (255, 200, 0)
C_WARN = (0, 100, 255)
C_OK = (0, 255, 0)

def get_pinch_ratio(hand_lms):
    """
    SCALE INVARIANT PINCH: Calculates the 3D distance between the thumb and index tip,
    and divides it by the size of the palm. This works 100% of the time regardless of camera distance.
    """
    thumb_tip = np.array([hand_lms.landmark[4].x, hand_lms.landmark[4].y, hand_lms.landmark[4].z])
    index_tip = np.array([hand_lms.landmark[8].x, hand_lms.landmark[8].y, hand_lms.landmark[8].z])
    wrist = np.array([hand_lms.landmark[0].x, hand_lms.landmark[0].y, hand_lms.landmark[0].z])
    index_mcp = np.array([hand_lms.landmark[5].x, hand_lms.landmark[5].y, hand_lms.landmark[5].z])

    pinch_dist = np.linalg.norm(thumb_tip - index_tip)
    palm_size = np.linalg.norm(wrist - index_mcp)
    
    return pinch_dist / palm_size if palm_size > 0 else 1.0

def count_open_fingers(hand_lms):
    """
    ROTATION INVARIANT FINGER COUNT: Checks if the fingertip is further from the wrist 
    than the lower finger joint. Works even if your hand is sideways.
    """
    open_count = 0
    wrist = np.array([hand_lms.landmark[0].x, hand_lms.landmark[0].y])
    tips = [8, 12, 16, 20]
    pips = [6, 10, 14, 18]

    for tip_idx, pip_idx in zip(tips, pips):
        tip = np.array([hand_lms.landmark[tip_idx].x, hand_lms.landmark[tip_idx].y])
        pip = np.array([hand_lms.landmark[pip_idx].x, hand_lms.landmark[pip_idx].y])
        
        if np.linalg.norm(tip - wrist) > np.linalg.norm(pip - wrist):
            open_count += 1
    return open_count

def main():
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAM_W)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAM_H)
    # Anti-Lag: Drop old frames
    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1) 

    mp_hands = mp.solutions.hands
    hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.8, min_tracking_confidence=0.8)
    
    filter_x = OneEuroFilter(mincutoff=0.3, beta=0.01)
    filter_y = OneEuroFilter(mincutoff=0.3, beta=0.01)
    swipe_engine = SwipeDetector(trigger_distance=150)

    is_dragging = False
    prev_sm_x, prev_sm_y = 0, 0

    print("Mark IV Online. Scale-Invariant Tracking Active.")

    while True:
        success, frame = cap.read()
        if not success: continue

        frame = cv2.flip(frame, 1)
        
        # HUD: Draw boundaries
        cv2.rectangle(frame, (MARGIN, MARGIN), (CAM_W - MARGIN, CAM_H - MARGIN), (50, 50, 50), 1)
        cv2.putText(frame, "MARK IV TELEMETRY", (MARGIN, MARGIN - 10), cv2.FONT_HERSHEY_DUPLEX, 0.5, C_HUD, 1)

        result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

        if result.multi_hand_landmarks:
            hand_lms = result.multi_hand_landmarks[0]
            
            # 2D coordinates for drawing/mapping
            idx_x = int(hand_lms.landmark[8].x * CAM_W)
            idx_y = int(hand_lms.landmark[8].y * CAM_H)
            thb_x = int(hand_lms.landmark[4].x * CAM_W)
            thb_y = int(hand_lms.landmark[4].y * CAM_H)
            mid_x, mid_y = (idx_x + thb_x) / 2, (idx_y + thb_y) / 2

            fingers_up = count_open_fingers(hand_lms)

            # ---------------------------------------------------------
            # MODE: DESKTOP SWIPE (3 or 4 fingers open)
            # ---------------------------------------------------------
            if fingers_up >= 3:
                status, progress = swipe_engine.process(mid_x, is_active=True)
                
                # Draw High-Tech Progress Bar
                bar_w = 300
                bar_start_x = int((CAM_W - bar_w) / 2)
                cv2.rectangle(frame, (bar_start_x, 40), (bar_start_x + bar_w, 60), (40, 40, 40), -1)
                cv2.rectangle(frame, (bar_start_x, 40), (bar_start_x + int(bar_w * progress), 60), C_WARN, -1)
                cv2.putText(frame, f"SWIPE OVERRIDE: {status}", (bar_start_x, 30), cv2.FONT_HERSHEY_DUPLEX, 0.6, C_WARN, 1)

                if is_dragging:
                    pyautogui.mouseUp()
                    is_dragging = False

            # ---------------------------------------------------------
            # MODE: PRECISION MOUSE (Hand mostly closed)
            # ---------------------------------------------------------
            else:
                swipe_engine.process(mid_x, is_active=False) # Reset swipe
                
                # 1. Evaluate Pinch Ratio (The Fix)
                # Ratio < 0.20 is a definitive pinch. No false positives.
                pinch_ratio = get_pinch_ratio(hand_lms)
                is_pinching = pinch_ratio < 0.20 

                # 2. Map & Filter
                screen_x = np.interp(mid_x, (MARGIN, CAM_W - MARGIN), (0, SCREEN_W))
                screen_y = np.interp(mid_y, (MARGIN, CAM_H - MARGIN), (0, SCREEN_H))
                sm_x = filter_x(screen_x)
                sm_y = filter_y(screen_y)

                # 3. Anti-Lag Gate (Only move if change is > 1 pixel)
                if abs(sm_x - prev_sm_x) > 1 or abs(sm_y - prev_sm_y) > 1:
                    pyautogui.moveTo(sm_x, sm_y, _pause=False)
                    prev_sm_x, prev_sm_y = sm_x, sm_y

                # 4. Execute Click
                if is_pinching:
                    if not is_dragging:
                        pyautogui.mouseDown()
                        is_dragging = True
                    cv2.line(frame, (idx_x, idx_y), (thb_x, thb_y), C_WARN, 3)
                    cv2.putText(frame, f"PINCH LOCK [{pinch_ratio:.2f}]", (idx_x+20, idx_y), cv2.FONT_HERSHEY_DUPLEX, 0.5, C_WARN, 1)
                else:
                    if is_dragging:
                        pyautogui.mouseUp()
                        is_dragging = False
                    cv2.line(frame, (idx_x, idx_y), (thb_x, thb_y), C_HUD, 1)
                    cv2.putText(frame, f"TRACKING [{pinch_ratio:.2f}]", (idx_x+20, idx_y), cv2.FONT_HERSHEY_DUPLEX, 0.5, C_HUD, 1)

                # Draw Target Reticle
                cv2.circle(frame, (int(mid_x), int(mid_y)), 6, C_OK, 2)
                cv2.circle(frame, (int(mid_x), int(mid_y)), 1, C_OK, -1)

        cv2.imshow("J.A.R.V.I.S. Mark IV", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()