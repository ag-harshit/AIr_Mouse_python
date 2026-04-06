# # # # # # # # # import cv2
# # # # # # # # # import numpy as np
# # # # # # # # # import mediapipe as mp
# # # # # # # # # import pyautogui
# # # # # # # # # import mac_mouse  # The new Hardware Driver
# # # # # # # # # from utils import OneEuroFilter, SwipeDetector

# # # # # # # # # # --- CONFIGURATION ---
# # # # # # # # # CAM_W, CAM_H = 640, 480
# # # # # # # # # SCREEN_W, SCREEN_H = pyautogui.size()
# # # # # # # # # MARGIN = 40  # Massive active trackpad area

# # # # # # # # # C_HUD = (255, 200, 0)
# # # # # # # # # C_WARN = (0, 100, 255)
# # # # # # # # # C_OK = (0, 255, 0)

# # # # # # # # # def get_pinch_ratio(hand_lms):
# # # # # # # # #     """Calculates 3D scale-invariant pinch."""
# # # # # # # # #     thumb = np.array([hand_lms.landmark[4].x, hand_lms.landmark[4].y, hand_lms.landmark[4].z])
# # # # # # # # #     index = np.array([hand_lms.landmark[8].x, hand_lms.landmark[8].y, hand_lms.landmark[8].z])
# # # # # # # # #     wrist = np.array([hand_lms.landmark[0].x, hand_lms.landmark[0].y, hand_lms.landmark[0].z])
# # # # # # # # #     mcp = np.array([hand_lms.landmark[5].x, hand_lms.landmark[5].y, hand_lms.landmark[5].z])

# # # # # # # # #     pinch_dist = np.linalg.norm(thumb - index)
# # # # # # # # #     palm_size = np.linalg.norm(wrist - mcp)
# # # # # # # # #     return pinch_dist / palm_size if palm_size > 0 else 1.0

# # # # # # # # # def count_open_fingers(hand_lms):
# # # # # # # # #     """Rotation-invariant finger counting."""
# # # # # # # # #     open_count = 0
# # # # # # # # #     wrist = np.array([hand_lms.landmark[0].x, hand_lms.landmark[0].y])
# # # # # # # # #     tips, pips = [8, 12, 16, 20], [6, 10, 14, 18]

# # # # # # # # #     for t, p in zip(tips, pips):
# # # # # # # # #         tip = np.array([hand_lms.landmark[t].x, hand_lms.landmark[t].y])
# # # # # # # # #         pip = np.array([hand_lms.landmark[p].x, hand_lms.landmark[p].y])
# # # # # # # # #         if np.linalg.norm(tip - wrist) > np.linalg.norm(pip - wrist):
# # # # # # # # #             open_count += 1
# # # # # # # # #     return open_count

# # # # # # # # # def main():
# # # # # # # # #     cap = cv2.VideoCapture(0)
# # # # # # # # #     cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAM_W)
# # # # # # # # #     cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAM_H)
# # # # # # # # #     cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

# # # # # # # # #     hands = mp.solutions.hands.Hands(max_num_hands=1, min_detection_confidence=0.8, min_tracking_confidence=0.8)
    
# # # # # # # # #     filter_x = OneEuroFilter(mincutoff=0.1, beta=0.03) # Tuned for Quartz speed
# # # # # # # # #     filter_y = OneEuroFilter(mincutoff=0.1, beta=0.03)
# # # # # # # # #     swipe_engine = SwipeDetector(trigger_distance=150)

# # # # # # # # #     is_dragging = False
# # # # # # # # #     prev_sm_x, prev_sm_y = 0, 0

# # # # # # # # #     print("MARK V ONLINE. CORE-GRAPHICS ENGINE ENGAGED.")

# # # # # # # # #     while True:
# # # # # # # # #         success, frame = cap.read()
# # # # # # # # #         if not success: continue

# # # # # # # # #         frame = cv2.flip(frame, 1)
# # # # # # # # #         cv2.rectangle(frame, (MARGIN, MARGIN), (CAM_W - MARGIN, CAM_H - MARGIN), (50, 50, 50), 1)

# # # # # # # # #         result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

# # # # # # # # #         if result.multi_hand_landmarks:
# # # # # # # # #             hand_lms = result.multi_hand_landmarks[0]
            
# # # # # # # # #             idx_x = int(hand_lms.landmark[8].x * CAM_W)
# # # # # # # # #             idx_y = int(hand_lms.landmark[8].y * CAM_H)
# # # # # # # # #             thb_x = int(hand_lms.landmark[4].x * CAM_W)
# # # # # # # # #             thb_y = int(hand_lms.landmark[4].y * CAM_H)
# # # # # # # # #             mid_x, mid_y = (idx_x + thb_x) / 2, (idx_y + thb_y) / 2

# # # # # # # # #             fingers_up = count_open_fingers(hand_lms)

# # # # # # # # #             # MODE: DESKTOP SWIPE
# # # # # # # # #             if fingers_up >= 3:
# # # # # # # # #                 status, progress = swipe_engine.process(mid_x, is_active=True)
                
# # # # # # # # #                 bar_w, bar_start_x = 300, int((CAM_W - 300) / 2)
# # # # # # # # #                 cv2.rectangle(frame, (bar_start_x, 40), (bar_start_x + bar_w, 60), (40, 40, 40), -1)
# # # # # # # # #                 cv2.rectangle(frame, (bar_start_x, 40), (bar_start_x + int(bar_w * progress), 60), C_WARN, -1)
# # # # # # # # #                 cv2.putText(frame, f"SWIPE OVERRIDE: {status}", (bar_start_x, 30), cv2.FONT_HERSHEY_DUPLEX, 0.6, C_WARN, 1)

# # # # # # # # #                 if is_dragging:
# # # # # # # # #                     mac_mouse.up(prev_sm_x, prev_sm_y)
# # # # # # # # #                     is_dragging = False

# # # # # # # # #             # MODE: QUARTZ PRECISION MOUSE
# # # # # # # # #             else:
# # # # # # # # #                 swipe_engine.process(mid_x, is_active=False)
                
# # # # # # # # #                 pinch_ratio = get_pinch_ratio(hand_lms)
# # # # # # # # #                 is_pinching = pinch_ratio < 0.18 # Highly accurate trigger
                
# # # # # # # # #                 screen_x = np.interp(mid_x, (MARGIN, CAM_W - MARGIN), (0, SCREEN_W))
# # # # # # # # #                 screen_y = np.interp(mid_y, (MARGIN, CAM_H - MARGIN), (0, SCREEN_H))
# # # # # # # # #                 sm_x = filter_x(screen_x)
# # # # # # # # #                 sm_y = filter_y(screen_y)

# # # # # # # # #                 # Send commands directly to Mac Hardware API
# # # # # # # # #                 if is_pinching:
# # # # # # # # #                     if not is_dragging:
# # # # # # # # #                         mac_mouse.down(sm_x, sm_y)
# # # # # # # # #                         is_dragging = True
# # # # # # # # #                     else:
# # # # # # # # #                         mac_mouse.drag(sm_x, sm_y)
                        
# # # # # # # # #                     cv2.putText(frame, f"PINCH LOCK [{pinch_ratio:.2f}]", (idx_x+20, idx_y), cv2.FONT_HERSHEY_DUPLEX, 0.5, C_WARN, 1)
# # # # # # # # #                 else:
# # # # # # # # #                     if is_dragging:
# # # # # # # # #                         mac_mouse.up(sm_x, sm_y)
# # # # # # # # #                         is_dragging = False
# # # # # # # # #                     else:
# # # # # # # # #                         mac_mouse.move(sm_x, sm_y)
                        
# # # # # # # # #                     cv2.putText(frame, f"TRACKING [{pinch_ratio:.2f}]", (idx_x+20, idx_y), cv2.FONT_HERSHEY_DUPLEX, 0.5, C_HUD, 1)

# # # # # # # # #                 prev_sm_x, prev_sm_y = sm_x, sm_y
# # # # # # # # #                 cv2.circle(frame, (int(mid_x), int(mid_y)), 6, C_OK, 2)
# # # # # # # # #                 cv2.circle(frame, (int(mid_x), int(mid_y)), 1, C_OK, -1)

# # # # # # # # #         cv2.imshow("Mark V (Hardware Level)", frame)
# # # # # # # # #         if cv2.waitKey(1) & 0xFF == ord('q'): break

# # # # # # # # #     cap.release()
# # # # # # # # #     cv2.destroyAllWindows()

# # # # # # # # # if __name__ == "__main__":
# # # # # # # # #     main()










# # # # # # # # import cv2
# # # # # # # # import numpy as np
# # # # # # # # import mediapipe as mp
# # # # # # # # import pyautogui
# # # # # # # # import mac_mouse  
# # # # # # # # from utils import OneEuroFilter, SwipeDetector

# # # # # # # # # --- CONFIGURATION ---
# # # # # # # # CAM_W, CAM_H = 640, 480
# # # # # # # # SCREEN_W, SCREEN_H = pyautogui.size()
# # # # # # # # MARGIN = 50  

# # # # # # # # # Colors
# # # # # # # # C_HUD = (255, 200, 0)
# # # # # # # # C_WARN = (0, 100, 255)
# # # # # # # # C_OK = (0, 255, 0)

# # # # # # # # def get_pinch_ratio_2d(hand_lms):
# # # # # # # #     """
# # # # # # # #     STABILITY FIX 1: Pure 2D Math. 
# # # # # # # #     We drop the Z-axis entirely. This uses pure pixel distance 
# # # # # # # #     normalized by palm size, eliminating 90% of the click flickering.
# # # # # # # #     """
# # # # # # # #     thumb = np.array([hand_lms.landmark[4].x, hand_lms.landmark[4].y])
# # # # # # # #     index = np.array([hand_lms.landmark[8].x, hand_lms.landmark[8].y])
# # # # # # # #     wrist = np.array([hand_lms.landmark[0].x, hand_lms.landmark[0].y])
# # # # # # # #     mcp = np.array([hand_lms.landmark[5].x, hand_lms.landmark[5].y])

# # # # # # # #     pinch_dist = np.linalg.norm(thumb - index)
# # # # # # # #     palm_size = np.linalg.norm(wrist - mcp)
# # # # # # # #     return pinch_dist / palm_size if palm_size > 0 else 1.0

# # # # # # # # def count_open_fingers(hand_lms):
# # # # # # # #     open_count = 0
# # # # # # # #     wrist = np.array([hand_lms.landmark[0].x, hand_lms.landmark[0].y])
# # # # # # # #     tips, pips = [8, 12, 16, 20], [6, 10, 14, 18]

# # # # # # # #     for t, p in zip(tips, pips):
# # # # # # # #         tip = np.array([hand_lms.landmark[t].x, hand_lms.landmark[t].y])
# # # # # # # #         pip = np.array([hand_lms.landmark[p].x, hand_lms.landmark[p].y])
# # # # # # # #         if np.linalg.norm(tip - wrist) > np.linalg.norm(pip - wrist):
# # # # # # # #             open_count += 1
# # # # # # # #     return open_count

# # # # # # # # def main():
# # # # # # # #     cap = cv2.VideoCapture(0)
# # # # # # # #     cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAM_W)
# # # # # # # #     cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAM_H)
# # # # # # # #     cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

# # # # # # # #     hands = mp.solutions.hands.Hands(max_num_hands=1, min_detection_confidence=0.85, min_tracking_confidence=0.85)
    
# # # # # # # #     # STABILITY FIX 2: Tighter 1-Euro Parameters.
# # # # # # # #     # mincutoff=0.05 makes slow movements rock solid. beta=0.005 keeps fast movements snappy.
# # # # # # # #     filter_x = OneEuroFilter(mincutoff=0.05, beta=0.005) 
# # # # # # # #     filter_y = OneEuroFilter(mincutoff=0.05, beta=0.005)
# # # # # # # #     swipe_engine = SwipeDetector(trigger_distance=150)

# # # # # # # #     is_dragging = False
# # # # # # # #     prev_sm_x, prev_sm_y = 0, 0
    
# # # # # # # #     # Click State Machine Variables
# # # # # # # #     pinch_frame_count = 0
# # # # # # # #     PINCH_ON_THRESH = 0.22   # How close fingers must be to START a click
# # # # # # # #     PINCH_OFF_THRESH = 0.30  # How far fingers must open to RELEASE a click (Hysteresis)

# # # # # # # #     print("MARK VI STABILIZED. QUARTZ API ENGAGED.")

# # # # # # # #     while True:
# # # # # # # #         success, frame = cap.read()
# # # # # # # #         if not success: continue

# # # # # # # #         frame = cv2.flip(frame, 1)
# # # # # # # #         cv2.rectangle(frame, (MARGIN, MARGIN), (CAM_W - MARGIN, CAM_H - MARGIN), (50, 50, 50), 1)

# # # # # # # #         result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

# # # # # # # #         if result.multi_hand_landmarks:
# # # # # # # #             hand_lms = result.multi_hand_landmarks[0]
            
# # # # # # # #             idx_x = int(hand_lms.landmark[8].x * CAM_W)
# # # # # # # #             idx_y = int(hand_lms.landmark[8].y * CAM_H)
# # # # # # # #             thb_x = int(hand_lms.landmark[4].x * CAM_W)
# # # # # # # #             thb_y = int(hand_lms.landmark[4].y * CAM_H)
            
# # # # # # # #             # Use Index Finger tip for targeting (more intuitive than midpoint)
# # # # # # # #             target_x, target_y = idx_x, idx_y

# # # # # # # #             fingers_up = count_open_fingers(hand_lms)

# # # # # # # #             # --- MODE 1: DESKTOP SWIPE ---
# # # # # # # #             if fingers_up >= 3:
# # # # # # # #                 status, progress = swipe_engine.process(target_x, is_active=True)
                
# # # # # # # #                 bar_w, bar_start_x = 300, int((CAM_W - 300) / 2)
# # # # # # # #                 cv2.rectangle(frame, (bar_start_x, 40), (bar_start_x + bar_w, 60), (40, 40, 40), -1)
# # # # # # # #                 cv2.rectangle(frame, (bar_start_x, 40), (bar_start_x + int(bar_w * progress), 60), C_WARN, -1)
# # # # # # # #                 cv2.putText(frame, f"SWIPE OVERRIDE: {status}", (bar_start_x, 30), cv2.FONT_HERSHEY_DUPLEX, 0.6, C_WARN, 1)

# # # # # # # #                 if is_dragging:
# # # # # # # #                     mac_mouse.up(prev_sm_x, prev_sm_y)
# # # # # # # #                     is_dragging = False

# # # # # # # #             # --- MODE 2: PRECISION MOUSE ---
# # # # # # # #             else:
# # # # # # # #                 swipe_engine.process(target_x, is_active=False)
                
# # # # # # # #                 # 1. Calculate Pure 2D Pinch
# # # # # # # #                 pinch_ratio = get_pinch_ratio_2d(hand_lms)
                
# # # # # # # #                 # STABILITY FIX 3: Click Hysteresis
# # # # # # # #                 # Requires holding the pinch for 2 consecutive frames to prevent accidental micro-clicks
# # # # # # # #                 if pinch_ratio < PINCH_ON_THRESH:
# # # # # # # #                     pinch_frame_count += 1
# # # # # # # #                 elif pinch_ratio > PINCH_OFF_THRESH:
# # # # # # # #                     pinch_frame_count = 0
                
# # # # # # # #                 is_pinching = pinch_frame_count >= 2

# # # # # # # #                 # 2. Map & Filter
# # # # # # # #                 screen_x = np.interp(target_x, (MARGIN, CAM_W - MARGIN), (0, SCREEN_W))
# # # # # # # #                 screen_y = np.interp(target_y, (MARGIN, CAM_H - MARGIN), (0, SCREEN_H))
# # # # # # # #                 sm_x = filter_x(screen_x)
# # # # # # # #                 sm_y = filter_y(screen_y)

# # # # # # # #                 # STABILITY FIX 4: The Deadzone
# # # # # # # #                 # If the mouse only moved 1 or 2 pixels, ignore it. 
# # # # # # # #                 # This stops the cursor from vibrating when you are holding your hand still.
# # # # # # # #                 if abs(sm_x - prev_sm_x) < 2 and abs(sm_y - prev_sm_y) < 2:
# # # # # # # #                     sm_x, sm_y = prev_sm_x, prev_sm_y

# # # # # # # #                 # 3. Hardware Execution
# # # # # # # #                 if is_pinching:
# # # # # # # #                     if not is_dragging:
# # # # # # # #                         mac_mouse.down(sm_x, sm_y)
# # # # # # # #                         is_dragging = True
# # # # # # # #                     else:
# # # # # # # #                         mac_mouse.drag(sm_x, sm_y)
                        
# # # # # # # #                     cv2.putText(frame, f"PINCH LOCK [{pinch_ratio:.2f}]", (idx_x+20, idx_y), cv2.FONT_HERSHEY_DUPLEX, 0.5, C_WARN, 1)
# # # # # # # #                 else:
# # # # # # # #                     if is_dragging:
# # # # # # # #                         mac_mouse.up(sm_x, sm_y)
# # # # # # # #                         is_dragging = False
# # # # # # # #                     else:
# # # # # # # #                         # Only send move command if the cursor actually needs to move
# # # # # # # #                         if sm_x != prev_sm_x or sm_y != prev_sm_y:
# # # # # # # #                             mac_mouse.move(sm_x, sm_y)
                        
# # # # # # # #                     cv2.putText(frame, f"TRACKING [{pinch_ratio:.2f}]", (idx_x+20, idx_y), cv2.FONT_HERSHEY_DUPLEX, 0.5, C_HUD, 1)

# # # # # # # #                 prev_sm_x, prev_sm_y = sm_x, sm_y
# # # # # # # #                 cv2.circle(frame, (int(target_x), int(target_y)), 6, C_OK, 2)
# # # # # # # #                 cv2.circle(frame, (int(target_x), int(target_y)), 1, C_OK, -1)

# # # # # # # #         cv2.imshow("Mark VI (Stabilized Core)", frame)
# # # # # # # #         if cv2.waitKey(1) & 0xFF == ord('q'): break

# # # # # # # #     cap.release()
# # # # # # # #     cv2.destroyAllWindows()

# # # # # # # # if __name__ == "__main__":
# # # # # # # #     main()







# # # # # # # import cv2
# # # # # # # import numpy as np
# # # # # # # import mediapipe as mp
# # # # # # # import pyautogui
# # # # # # # import mac_mouse  
# # # # # # # from utils import MarkVIIFilter, SwipeDetector

# # # # # # # # --- OPTIMIZED SETTINGS ---
# # # # # # # CAM_W, CAM_H = 640, 480
# # # # # # # SCREEN_W, SCREEN_H = pyautogui.size()
# # # # # # # MARGIN = 60 # Slightly larger margin for better edge reach

# # # # # # # def get_pinch_ratio(hand_lms):
# # # # # # #     # 3D Distance check
# # # # # # #     t = np.array([hand_lms.landmark[4].x, hand_lms.landmark[4].y, hand_lms.landmark[4].z])
# # # # # # #     i = np.array([hand_lms.landmark[8].x, hand_lms.landmark[8].y, hand_lms.landmark[8].z])
# # # # # # #     w = np.array([hand_lms.landmark[0].x, hand_lms.landmark[0].y, hand_lms.landmark[0].z])
# # # # # # #     m = np.array([hand_lms.landmark[5].x, hand_lms.landmark[5].y, hand_lms.landmark[5].z])
# # # # # # #     return np.linalg.norm(t - i) / np.linalg.norm(w - m)

# # # # # # # def main():
# # # # # # #     cap = cv2.VideoCapture(0)
# # # # # # #     cap.set(cv2.CAP_PROP_BUFFERSIZE, 1) # Force latest frame
    
# # # # # # #     # Use the 'Lite' model for faster processing (Less Lag)
# # # # # # #     hands = mp.solutions.hands.Hands(
# # # # # # #         static_image_mode=False,
# # # # # # #         max_num_hands=1,
# # # # # # #         model_complexity=0, # 0 = Lite (Fastest), 1 = Full
# # # # # # #         min_detection_confidence=0.7,
# # # # # # #         min_tracking_confidence=0.7
# # # # # # #     )
    
# # # # # # #     filter_x = MarkVIIFilter()
# # # # # # #     filter_y = MarkVIIFilter()
# # # # # # #     swipe_engine = SwipeDetector()

# # # # # # #     is_dragging = False
# # # # # # #     lock_pos = None # Used for the "Magnetic" click

# # # # # # #     while True:
# # # # # # #         success, frame = cap.read()
# # # # # # #         if not success: continue
# # # # # # #         frame = cv2.flip(frame, 1)
        
# # # # # # #         rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
# # # # # # #         result = hands.process(rgb)

# # # # # # #         if result.multi_hand_landmarks:
# # # # # # #             lms = result.multi_hand_landmarks[0]
            
# # # # # # #             # Use Index MCP (joint) as the stable anchor for movement
# # # # # # #             # and Index Tip for the pinch trigger
# # # # # # #             raw_x = lms.landmark[8].x * CAM_W
# # # # # # #             raw_y = lms.landmark[8].y * CAM_H
            
# # # # # # #             # --- PINCH LOGIC ---
# # # # # # #             ratio = get_pinch_ratio(lms)
            
# # # # # # #             # Thresholds
# # # # # # #             START_PINCH = 0.18
# # # # # # #             STOP_PINCH = 0.28
            
# # # # # # #             # --- CURSOR SMOOTHING ---
# # # # # # #             screen_x = np.interp(raw_x, (MARGIN, CAM_W - MARGIN), (0, SCREEN_W))
# # # # # # #             screen_y = np.interp(raw_y, (MARGIN, CAM_H - MARGIN), (0, SCREEN_H))
            
# # # # # # #             target_x = filter_x(screen_x)
# # # # # # #             target_y = filter_y(screen_y)

# # # # # # #             # --- MAGNETIC CLICK SYSTEM ---
# # # # # # #             # If we are starting to pinch, lock the cursor coordinates
# # # # # # #             if ratio < START_PINCH:
# # # # # # #                 if not is_dragging:
# # # # # # #                     lock_pos = (target_x, target_y)
# # # # # # #                     mac_mouse.down(lock_pos[0], lock_pos[1])
# # # # # # #                     is_dragging = True
# # # # # # #                 else:
# # # # # # #                     # While dragging, move normally
# # # # # # #                     mac_mouse.drag(target_x, target_y)
            
# # # # # # #             elif ratio > STOP_PINCH:
# # # # # # #                 if is_dragging:
# # # # # # #                     mac_mouse.up(target_x, target_y)
# # # # # # #                     is_dragging = False
# # # # # # #                 else:
# # # # # # #                     # Only move if not pinching
# # # # # # #                     mac_mouse.move(target_x, target_y)

# # # # # # #             # HUD Visuals
# # # # # # #             color = (0, 0, 255) if is_dragging else (0, 255, 0)
# # # # # # #             cv2.circle(frame, (int(raw_x), int(raw_y)), 10, color, 2)

# # # # # # #         cv2.imshow("JARVIS MARK VII", frame)
# # # # # # #         if cv2.waitKey(1) & 0xFF == ord('q'): break

# # # # # # #     cap.release()
# # # # # # #     cv2.destroyAllWindows()

# # # # # # # if __name__ == "__main__":
# # # # # # #     main()




# # # # # # #mark 8


# # # # # # import cv2
# # # # # # import numpy as np
# # # # # # import mediapipe as mp
# # # # # # import pyautogui
# # # # # # import mac_mouse  
# # # # # # from utils import MarkVIIFilter, SwipeDetector

# # # # # # # --- OPTIMIZED SETTINGS ---
# # # # # # CAM_W, CAM_H = 640, 480
# # # # # # SCREEN_W, SCREEN_H = pyautogui.size()
# # # # # # MARGIN = 60 

# # # # # # def get_pinch_ratio(hand_lms):
# # # # # #     """Calculates pinch based on 2D palm-normalized distance (No Z-axis jitter)"""
# # # # # #     thumb = np.array([hand_lms.landmark[4].x, hand_lms.landmark[4].y])
# # # # # #     index = np.array([hand_lms.landmark[8].x, hand_lms.landmark[8].y])
# # # # # #     wrist = np.array([hand_lms.landmark[0].x, hand_lms.landmark[0].y])
# # # # # #     mcp = np.array([hand_lms.landmark[5].x, hand_lms.landmark[5].y])
    
# # # # # #     pinch_dist = np.linalg.norm(thumb - index)
# # # # # #     palm_size = np.linalg.norm(wrist - mcp)
# # # # # #     return pinch_dist / palm_size if palm_size > 0 else 1.0

# # # # # # def main():
# # # # # #     cap = cv2.VideoCapture(0)
# # # # # #     cap.set(cv2.CAP_PROP_BUFFERSIZE, 1) 
    
# # # # # #     hands = mp.solutions.hands.Hands(
# # # # # #         static_image_mode=False,
# # # # # #         max_num_hands=1,
# # # # # #         model_complexity=0, 
# # # # # #         min_detection_confidence=0.7,
# # # # # #         min_tracking_confidence=0.7
# # # # # #     )
    
# # # # # #     # Base filters
# # # # # #     filter_x = MarkVIIFilter()
# # # # # #     filter_y = MarkVIIFilter()

# # # # # #     is_dragging = False
    
# # # # # #     # Calibration Thresholds
# # # # # #     PINCH_CLICK = 0.20   # Point of actual click
# # # # # #     PINCH_TENSION = 0.35 # Point where the cursor starts to slow down and "pin"

# # # # # #     print("MARK VIII ONLINE. DECOUPLED PALM TRACKING ACTIVE.")

# # # # # #     while True:
# # # # # #         success, frame = cap.read()
# # # # # #         if not success: continue
# # # # # #         frame = cv2.flip(frame, 1)
        
# # # # # #         cv2.rectangle(frame, (MARGIN, MARGIN), (CAM_W - MARGIN, CAM_H - MARGIN), (40, 40, 40), 1)

# # # # # #         result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

# # # # # #         if result.multi_hand_landmarks:
# # # # # #             lms = result.multi_hand_landmarks[0]
            
# # # # # #             # ---------------------------------------------------------
# # # # # #             # 1. THE ANCHOR: Use the Middle Finger MCP (Center of Palm)
# # # # # #             # This is the most physically stable point on the hand.
# # # # # #             # ---------------------------------------------------------
# # # # # #             anchor_x = lms.landmark[9].x * CAM_W
# # # # # #             anchor_y = lms.landmark[9].y * CAM_H
            
# # # # # #             # Map to screen
# # # # # #             screen_x = np.interp(anchor_x, (MARGIN, CAM_W - MARGIN), (0, SCREEN_W))
# # # # # #             screen_y = np.interp(anchor_y, (MARGIN, CAM_H - MARGIN), (0, SCREEN_H))
            
# # # # # #             # ---------------------------------------------------------
# # # # # #             # 2. THE TRIGGER: Calculate Pinch Intent
# # # # # #             # ---------------------------------------------------------
# # # # # #             ratio = get_pinch_ratio(lms)

# # # # # #             # ---------------------------------------------------------
# # # # # #             # 3. DYNAMIC TENSION: The "Pinning" Effect
# # # # # #             # ---------------------------------------------------------
# # # # # #             if ratio < PINCH_TENSION:
# # # # # #                 # Sniper Mode: Hand is preparing to click. 
# # # # # #                 # Massively increase smoothing to freeze the cursor.
# # # # # #                 filter_x.mincutoff = 0.001 
# # # # # #                 filter_x.beta = 0.0001
# # # # # #                 filter_y.mincutoff = 0.001
# # # # # #                 filter_y.beta = 0.0001
# # # # # #             else:
# # # # # #                 # Fast Mode: Hand is open, moving freely.
# # # # # #                 filter_x.mincutoff = 0.05
# # # # # #                 filter_x.beta = 0.005
# # # # # #                 filter_y.mincutoff = 0.05
# # # # # #                 filter_y.beta = 0.005

# # # # # #             # Apply final physics
# # # # # #             target_x = filter_x(screen_x)
# # # # # #             target_y = filter_y(screen_y)

# # # # # #             # ---------------------------------------------------------
# # # # # #             # 4. HARDWARE EXECUTION
# # # # # #             # ---------------------------------------------------------
# # # # # #             if ratio < PINCH_CLICK:
# # # # # #                 if not is_dragging:
# # # # # #                     mac_mouse.down(target_x, target_y)
# # # # # #                     is_dragging = True
# # # # # #                     cv2.putText(frame, "LOCKED & CLICKED", (20, 40), cv2.FONT_HERSHEY_DUPLEX, 0.7, (0, 0, 255), 2)
# # # # # #                 else:
# # # # # #                     mac_mouse.drag(target_x, target_y)
# # # # # #             else:
# # # # # #                 if is_dragging:
# # # # # #                     mac_mouse.up(target_x, target_y)
# # # # # #                     is_dragging = False
# # # # # #                 else:
# # # # # #                     mac_mouse.move(target_x, target_y)

# # # # # #             # Visual Feedback
# # # # # #             color = (0, 0, 255) if is_dragging else (0, 255, 255) if ratio < PINCH_TENSION else (0, 255, 0)
            
# # # # # #             # Draw anchor point
# # # # # #             cv2.circle(frame, (int(anchor_x), int(anchor_y)), 8, color, -1)
# # # # # #             # Draw connection to pinch fingers just to see it working
# # # # # #             idx_x, idx_y = int(lms.landmark[8].x * CAM_W), int(lms.landmark[8].y * CAM_H)
# # # # # #             thb_x, thb_y = int(lms.landmark[4].x * CAM_W), int(lms.landmark[4].y * CAM_H)
# # # # # #             cv2.line(frame, (int(anchor_x), int(anchor_y)), (idx_x, idx_y), (100,100,100), 1)
# # # # # #             cv2.line(frame, (int(anchor_x), int(anchor_y)), (thb_x, thb_y), (100,100,100), 1)

# # # # # #         cv2.imshow("JARVIS MARK VIII - Palm Anchor", frame)
# # # # # #         if cv2.waitKey(1) & 0xFF == ord('q'): break

# # # # # #     cap.release()
# # # # # #     cv2.destroyAllWindows()

# # # # # # if __name__ == "__main__":
# # # # # #     main()









# # # # # import cv2
# # # # # import numpy as np
# # # # # import mediapipe as mp
# # # # # import pyautogui
# # # # # import mac_mouse  
# # # # # from utils import MarkVIIFilter, SwipeDetector

# # # # # # --- OPTIMIZED SETTINGS ---
# # # # # CAM_W, CAM_H = 640, 480
# # # # # SCREEN_W, SCREEN_H = pyautogui.size()

# # # # # # --- TRACKPAD TUNING ---
# # # # # # Increase this number (e.g., 150) to make the mouse reach the edges with less hand movement.
# # # # # # Decrease this number (e.g., 30) to require large, sweeping arm movements.
# # # # # TRACKPAD_MARGIN = 120 

# # # # # def get_pinch_ratio(hand_lms):
# # # # #     thumb = np.array([hand_lms.landmark[4].x, hand_lms.landmark[4].y])
# # # # #     index = np.array([hand_lms.landmark[8].x, hand_lms.landmark[8].y])
# # # # #     wrist = np.array([hand_lms.landmark[0].x, hand_lms.landmark[0].y])
# # # # #     mcp = np.array([hand_lms.landmark[5].x, hand_lms.landmark[5].y])
    
# # # # #     pinch_dist = np.linalg.norm(thumb - index)
# # # # #     palm_size = np.linalg.norm(wrist - mcp)
# # # # #     return pinch_dist / palm_size if palm_size > 0 else 1.0

# # # # # def main():
# # # # #     cap = cv2.VideoCapture(0)
# # # # #     cap.set(cv2.CAP_PROP_BUFFERSIZE, 1) 
    
# # # # #     hands = mp.solutions.hands.Hands(
# # # # #         static_image_mode=False,
# # # # #         max_num_hands=1,
# # # # #         model_complexity=0, 
# # # # #         min_detection_confidence=0.7,
# # # # #         min_tracking_confidence=0.7
# # # # #     )
    
# # # # #     filter_x = MarkVIIFilter()
# # # # #     filter_y = MarkVIIFilter()

# # # # #     is_dragging = False
    
# # # # #     PINCH_CLICK = 0.20   
# # # # #     PINCH_TENSION = 0.35 

# # # # #     print("MARK VIII.1 ONLINE. SENSITIVITY CALIBRATED.")

# # # # #     while True:
# # # # #         success, frame = cap.read()
# # # # #         if not success: continue
# # # # #         frame = cv2.flip(frame, 1)
        
# # # # #         # Draw the visual trackpad boundary on the HUD
# # # # #         cv2.rectangle(frame, (TRACKPAD_MARGIN, TRACKPAD_MARGIN), 
# # # # #                      (CAM_W - TRACKPAD_MARGIN, CAM_H - TRACKPAD_MARGIN), (100, 100, 100), 2)
# # # # #         cv2.putText(frame, "ACTIVE TRACKPAD ZONE", (TRACKPAD_MARGIN, TRACKPAD_MARGIN - 10), 
# # # # #                     cv2.FONT_HERSHEY_DUPLEX, 0.5, (100, 100, 100), 1)

# # # # #         result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

# # # # #         if result.multi_hand_landmarks:
# # # # #             lms = result.multi_hand_landmarks[0]
            
# # # # #             # The Anchor (Palm)
# # # # #             anchor_x = lms.landmark[9].x * CAM_W
# # # # #             anchor_y = lms.landmark[9].y * CAM_H
            
# # # # #             # Map to screen using the new TRACKPAD_MARGIN
# # # # #             screen_x = np.interp(anchor_x, (TRACKPAD_MARGIN, CAM_W - TRACKPAD_MARGIN), (0, SCREEN_W))
# # # # #             screen_y = np.interp(anchor_y, (TRACKPAD_MARGIN, CAM_H - TRACKPAD_MARGIN), (0, SCREEN_H))
            
# # # # #             # The Trigger
# # # # #             ratio = get_pinch_ratio(lms)

# # # # #             # Dynamic Tension
# # # # #             if ratio < PINCH_TENSION:
# # # # #                 filter_x.mincutoff, filter_x.beta = 0.001, 0.0001
# # # # #                 filter_y.mincutoff, filter_y.beta = 0.001, 0.0001
# # # # #             else:
# # # # #                 filter_x.mincutoff, filter_x.beta = 0.05, 0.005
# # # # #                 filter_y.mincutoff, filter_y.beta = 0.05, 0.005

# # # # #             target_x = filter_x(screen_x)
# # # # #             target_y = filter_y(screen_y)

# # # # #             # Hardware Execution
# # # # #             if ratio < PINCH_CLICK:
# # # # #                 if not is_dragging:
# # # # #                     mac_mouse.down(target_x, target_y)
# # # # #                     is_dragging = True
# # # # #                     cv2.putText(frame, "LOCKED & CLICKED", (20, 40), cv2.FONT_HERSHEY_DUPLEX, 0.7, (0, 0, 255), 2)
# # # # #                 else:
# # # # #                     mac_mouse.drag(target_x, target_y)
# # # # #             else:
# # # # #                 if is_dragging:
# # # # #                     mac_mouse.up(target_x, target_y)
# # # # #                     is_dragging = False
# # # # #                 else:
# # # # #                     mac_mouse.move(target_x, target_y)

# # # # #             # Visual Feedback
# # # # #             color = (0, 0, 255) if is_dragging else (0, 255, 255) if ratio < PINCH_TENSION else (0, 255, 0)
# # # # #             cv2.circle(frame, (int(anchor_x), int(anchor_y)), 8, color, -1)

# # # # #         cv2.imshow("JARVIS MARK VIII.1 - Calibrated", frame)
# # # # #         if cv2.waitKey(1) & 0xFF == ord('q'): break

# # # # #     cap.release()
# # # # #     cv2.destroyAllWindows()

# # # # # if __name__ == "__main__":
# # # # #     main()













# # # # import cv2
# # # # import numpy as np
# # # # import mediapipe as mp
# # # # import pyautogui
# # # # import mac_mouse  
# # # # from utils import MarkVIIFilter, SwipeDetector

# # # # # --- OPTIMIZED SETTINGS ---
# # # # CAM_W, CAM_H = 640, 480
# # # # SCREEN_W, SCREEN_H = pyautogui.size()

# # # # # --- THE FULL SCREEN FIX ---
# # # # # Setting this to 15 leaves just a tiny 15-pixel buffer so MediaPipe 
# # # # # doesn't lose your fingers when you reach the extreme edges.
# # # # # The physical trackpad is now virtually the entire camera lens.
# # # # TRACKPAD_MARGIN = 15 

# # # # def get_pinch_ratio(hand_lms):
# # # #     thumb = np.array([hand_lms.landmark[4].x, hand_lms.landmark[4].y])
# # # #     index = np.array([hand_lms.landmark[8].x, hand_lms.landmark[8].y])
# # # #     wrist = np.array([hand_lms.landmark[0].x, hand_lms.landmark[0].y])
# # # #     mcp = np.array([hand_lms.landmark[5].x, hand_lms.landmark[5].y])
    
# # # #     pinch_dist = np.linalg.norm(thumb - index)
# # # #     palm_size = np.linalg.norm(wrist - mcp)
# # # #     return pinch_dist / palm_size if palm_size > 0 else 1.0

# # # # def main():
# # # #     cap = cv2.VideoCapture(0)
# # # #     cap.set(cv2.CAP_PROP_BUFFERSIZE, 1) 
    
# # # #     hands = mp.solutions.hands.Hands(
# # # #         static_image_mode=False,
# # # #         max_num_hands=1,
# # # #         model_complexity=0, 
# # # #         min_detection_confidence=0.7,
# # # #         min_tracking_confidence=0.7
# # # #     )
    
# # # #     filter_x = MarkVIIFilter()
# # # #     filter_y = MarkVIIFilter()

# # # #     is_dragging = False
    
# # # #     PINCH_CLICK = 0.20   
# # # #     PINCH_TENSION = 0.35 

# # # #     print("MARK VIII.2 ONLINE. FULL CANVAS MAPPING ENGAGED.")

# # # #     while True:
# # # #         success, frame = cap.read()
# # # #         if not success: continue
# # # #         frame = cv2.flip(frame, 1)
        
# # # #         # Draw the massive new boundary (almost at the edges of the window)
# # # #         cv2.rectangle(frame, (TRACKPAD_MARGIN, TRACKPAD_MARGIN), 
# # # #                      (CAM_W - TRACKPAD_MARGIN, CAM_H - TRACKPAD_MARGIN), (100, 100, 100), 1)
# # # #         cv2.putText(frame, "FULL CANVAS ACTIVE", (TRACKPAD_MARGIN + 5, TRACKPAD_MARGIN + 20), 
# # # #                     cv2.FONT_HERSHEY_DUPLEX, 0.5, (100, 100, 100), 1)

# # # #         result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

# # # #         if result.multi_hand_landmarks:
# # # #             lms = result.multi_hand_landmarks[0]
            
# # # #             # The Anchor (Palm)
# # # #             anchor_x = lms.landmark[9].x * CAM_W
# # # #             anchor_y = lms.landmark[9].y * CAM_H
            
# # # #             # Map to screen using the massive camera area
# # # #             screen_x = np.interp(anchor_x, (TRACKPAD_MARGIN, CAM_W - TRACKPAD_MARGIN), (0, SCREEN_W))
# # # #             screen_y = np.interp(anchor_y, (TRACKPAD_MARGIN, CAM_H - TRACKPAD_MARGIN), (0, SCREEN_H))
            
# # # #             # The Trigger
# # # #             ratio = get_pinch_ratio(lms)

# # # #             # Dynamic Tension
# # # #             if ratio < PINCH_TENSION:
# # # #                 filter_x.mincutoff, filter_x.beta = 0.001, 0.0001
# # # #                 filter_y.mincutoff, filter_y.beta = 0.001, 0.0001
# # # #             else:
# # # #                 filter_x.mincutoff, filter_x.beta = 0.05, 0.005
# # # #                 filter_y.mincutoff, filter_y.beta = 0.05, 0.005

# # # #             target_x = filter_x(screen_x)
# # # #             target_y = filter_y(screen_y)

# # # #             # Hardware Execution
# # # #             if ratio < PINCH_CLICK:
# # # #                 if not is_dragging:
# # # #                     mac_mouse.down(target_x, target_y)
# # # #                     is_dragging = True
# # # #                     cv2.putText(frame, "LOCKED & CLICKED", (20, 40), cv2.FONT_HERSHEY_DUPLEX, 0.7, (0, 0, 255), 2)
# # # #                 else:
# # # #                     mac_mouse.drag(target_x, target_y)
# # # #             else:
# # # #                 if is_dragging:
# # # #                     mac_mouse.up(target_x, target_y)
# # # #                     is_dragging = False
# # # #                 else:
# # # #                     mac_mouse.move(target_x, target_y)

# # # #             # Visual Feedback
# # # #             color = (0, 0, 255) if is_dragging else (0, 255, 255) if ratio < PINCH_TENSION else (0, 255, 0)
# # # #             cv2.circle(frame, (int(anchor_x), int(anchor_y)), 8, color, -1)

# # # #         cv2.imshow("JARVIS MARK VIII.2 - Full Canvas", frame)
# # # #         if cv2.waitKey(1) & 0xFF == ord('q'): break

# # # #     cap.release()
# # # #     cv2.destroyAllWindows()

# # # # if __name__ == "__main__":
# # # #     main()




# # # # holograph mark 9
# # # import cv2
# # # import numpy as np
# # # import mediapipe as mp
# # # import pyautogui
# # # import mac_mouse  
# # # from utils import OneEuroFilter, CyberHUD

# # # # --- CORE CONFIG ---
# # # CAM_W, CAM_H = 640, 480
# # # SCREEN_W, SCREEN_H = pyautogui.size()

# # # # Relative Sensitivity (Higher = faster mouse movement for less hand movement)
# # # SENSITIVITY = 2.5 

# # # def get_pinch_ratio(lms):
# # #     thumb = np.array([lms.landmark[4].x, lms.landmark[4].y])
# # #     index = np.array([lms.landmark[8].x, lms.landmark[8].y])
# # #     wrist = np.array([lms.landmark[0].x, lms.landmark[0].y])
# # #     mcp = np.array([lms.landmark[5].x, lms.landmark[5].y])
# # #     return np.linalg.norm(thumb - index) / np.linalg.norm(wrist - mcp)

# # # def count_fingers(lms):
# # #     open_count = 0
# # #     wrist = np.array([lms.landmark[0].x, lms.landmark[0].y])
# # #     for t, p in zip([8, 12, 16, 20], [6, 10, 14, 18]):
# # #         tip = np.array([lms.landmark[t].x, lms.landmark[t].y])
# # #         pip = np.array([lms.landmark[p].x, lms.landmark[p].y])
# # #         if np.linalg.norm(tip - wrist) > np.linalg.norm(pip - wrist):
# # #             open_count += 1
# # #     return open_count

# # # def main():
# # #     cap = cv2.VideoCapture(0)
# # #     cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    
# # #     hands = mp.solutions.hands.Hands(max_num_hands=1, model_complexity=0, min_detection_confidence=0.7)
    
# # #     hud = CyberHUD()
# # #     filter_x = OneEuroFilter()
# # #     filter_y = OneEuroFilter()

# # #     # Relative Tracking Variables
# # #     is_dragging = False
# # #     prev_hand_x, prev_hand_y = None, None
# # #     cursor_x, cursor_y = SCREEN_W / 2, SCREEN_H / 2  # Start in center of screen

# # #     print("MARK IX HOLOGRAPHIC INTERFACE ONLINE.")

# # #     while True:
# # #         success, frame = cap.read()
# # #         if not success: continue
# # #         frame = cv2.flip(frame, 1)
        
# # #         result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        
# # #         sys_state = "SEARCHING"
# # #         hud_x, hud_y = CAM_W/2, CAM_H/2
# # #         tension = 1.0

# # #         if result.multi_hand_landmarks:
# # #             lms = result.multi_hand_landmarks[0]
# # #             fingers_up = count_fingers(lms)
            
# # #             # Anchor point (Palm Center)
# # #             hand_x = lms.landmark[9].x * CAM_W
# # #             hand_y = lms.landmark[9].y * CAM_H
# # #             hud_x, hud_y = hand_x, hand_y
            
# # #             # --- THE CLUTCH (Zero Fingers = Fist) ---
# # #             if fingers_up == 0:
# # #                 sys_state = "CLUTCH (LIFTED)"
# # #                 prev_hand_x, prev_hand_y = None, None # Detach mouse from hand
                
# # #                 # If dragging, don't drop the item, just pause movement
# # #                 if is_dragging:
# # #                     sys_state = "DRAG CLUTCH"
            
# # #             # --- TRACKING MODE ---
# # #             else:
# # #                 tension = get_pinch_ratio(lms)
                
# # #                 # Relative Movement Calculation
# # #                 if prev_hand_x is not None:
# # #                     dx = (hand_x - prev_hand_x) * SENSITIVITY
# # #                     dy = (hand_y - prev_hand_y) * SENSITIVITY
                    
# # #                     # Update virtual cursor position
# # #                     cursor_x += dx
# # #                     cursor_y += dy
                    
# # #                     # Clamp to screen bounds
# # #                     cursor_x = np.clip(cursor_x, 0, SCREEN_W)
# # #                     cursor_y = np.clip(cursor_y, 0, SCREEN_H)
                
# # #                 prev_hand_x, prev_hand_y = hand_x, hand_y

# # #                 # Apply 1-Euro Physics to the virtual cursor
# # #                 if tension < 0.35:  # Sniper Mode (High tension, high friction)
# # #                     filter_x.beta, filter_y.beta = 0.0001, 0.0001
# # #                     sys_state = "TENSION"
# # #                 else:               # Glide Mode (Low friction)
# # #                     filter_x.beta, filter_y.beta = 0.01, 0.01
# # #                     sys_state = "TRACKING"

# # #                 smooth_x = filter_x(cursor_x)
# # #                 smooth_y = filter_y(cursor_y)

# # #                 # Hardware Execution
# # #                 if tension < 0.20:
# # #                     if not is_dragging:
# # #                         mac_mouse.down(smooth_x, smooth_y)
# # #                         is_dragging = True
# # #                     else:
# # #                         mac_mouse.drag(smooth_x, smooth_y)
# # #                     sys_state = "CLICK"
# # #                 else:
# # #                     if is_dragging:
# # #                         mac_mouse.up(smooth_x, smooth_y)
# # #                         is_dragging = False
# # #                     mac_mouse.move(smooth_x, smooth_y)

# # #         # Draw Holographic UI
# # #         frame = hud.draw(frame, sys_state, hud_x, hud_y, tension)
        
# # #         cv2.imshow("Mark IX", frame)
# # #         if cv2.waitKey(1) & 0xFF == ord('q'): break

# # #     cap.release()
# # #     cv2.destroyAllWindows()

# # # if __name__ == "__main__":
# # #     main()





# # import cv2
# # import numpy as np
# # import mediapipe as mp
# # import pyautogui
# # import mac_mouse  # Assumes unchanged mac_mouse.py using Quartz
# # from utils import OneEuroFilter, CyberHUD

# # # --- CORE CONFIG ---
# # CAM_W, CAM_H = 640, 480
# # SCREEN_W, SCREEN_H = pyautogui.size()

# # # Relative Sensitivity - Higher is faster mouse for less hand movement
# # SENSITIVITY = 2.5 

# # def get_pinch_ratio_2d(lms):
# #     thumb = np.array([lms.landmark[4].x, lms.landmark[4].y])
# #     index = np.array([lms.landmark[8].x, lms.landmark[8].y])
# #     wrist = np.array([lms.landmark[0].x, lms.landmark[0].y])
# #     mcp = np.array([lms.landmark[5].x, lms.landmark[5].y])
    
# #     pinch_dist = np.linalg.norm(thumb - index)
# #     palm_size = np.linalg.norm(wrist - mcp)
# #     return pinch_dist / palm_size if palm_size > 0 else 1.0

# # def count_open_fingers_sideways(lms):
# #     open_count = 0
# #     wrist = np.array([lms.landmark[0].x, lms.landmark[0].y])
# #     tips, pips = [8, 12, 16, 20], [6, 10, 14, 18]

# #     for t, p in zip(tips, pips):
# #         tip = np.array([lms.landmark[t].x, lms.landmark[t].y])
# #         pip = np.array([lms.landmark[p].x, lms.landmark[p].y])
# #         if np.linalg.norm(tip - wrist) > np.linalg.norm(pip - wrist):
# #             open_count += 1
# #     return open_count

# # def main():
# #     cap = cv2.VideoCapture(0)
# #     cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    
# #     # Use standard hands, tune complexity/confidence as needed
# #     hands = mp.solutions.hands.Hands(max_num_hands=1, model_complexity=1, min_detection_confidence=0.7)
    
# #     hud = CyberHUD()
# #     # Refine filter parameters for Mark VII smoothness/kinetic feel
# #     filter_x = OneEuroFilter(mincutoff=0.01, beta=0.001) 
# #     filter_y = OneEuroFilter(mincutoff=0.01, beta=0.001)

# #     # Relative Tracking Variables
# #     is_dragging = False
# #     prev_hand_x, prev_hand_y = None, None
# #     cursor_x, cursor_y = SCREEN_W / 2, SCREEN_H / 2  # Initialize cursor position (virtual)

# #     # Click State Machine Variables
# #     pinch_frame_count = 0
# #     PINCH_ON_THRESH = 0.22
# #     PINCH_OFF_THRESH = 0.30
    
# #     # Clutch state variable
# #     clutch_repositioning = False

# #     print("MARK VII ONLINE. HOLOGRAPHIC INTERFACE ONLINE.")

# #     while True:
# #         success, frame = cap.read()
# #         if not success: continue
# #         frame = cv2.flip(frame, 1)
        
# #         result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        
# #         sys_state = "SEARCHING"
# #         hud_x, hud_y = CAM_W/2, CAM_H/2
# #         tension = 1.0

# #         if result.multi_hand_landmarks:
# #             lms = result.multi_hand_landmarks[0]
# #             fingers_up = count_open_fingers_sideways(lms)
            
# #             # 1. Anchor point (Palm Center MCP 9)
# #             hand_x = lms.landmark[9].x * CAM_W
# #             hand_y = lms.landmark[9].y * CAM_H
# #             hud_x, hud_y = hand_x, hand_y
            
# #             # --- THE CLUTCH (Fist gesture) ---
# #             if fingers_up == 0:
# #                 if not clutch_repositioning:
# #                     clutch_repositioning = True
# #                     # If dragging, continue to hold but stop movement? Or just pause? Simple pause here.
# #                     if is_dragging:
# #                          mac_mouse.up(prev_sm_x, prev_sm_y) # Drop for now on clutch as relative tracking will skip huge jumps
# #                          is_dragging = False
# #                     prev_hand_x, prev_hand_y = None, None
# #                 sys_state = "CLUTCH (LIFTED)"
            
# #             # --- NORMAL TRACKING MODE ---
# #             else:
# #                 if clutch_repositioning:
# #                     clutch_repositioning = False
# #                     # Update previous position on clutch release to current to start displacement fresh
# #                     prev_hand_x, prev_hand_y = hand_x, hand_y

# #                 # Calculate Pure 2D Pinch
# #                 tension = get_pinch_ratio_2d(lms)
                
# #                 # Requires holding pinch for 2 consecutive frames for click/drag start
# #                 if tension < PINCH_ON_THRESH:
# #                     pinch_frame_count += 1
# #                 elif tension > PINCH_OFF_THRESH:
# #                     pinch_frame_count = 0
                
# #                 is_pinching = pinch_frame_count >= 2

# #                 # Relative Movement Calculation
# #                 if prev_hand_x is not None:
# #                     # Scale hand displacement by sensitivity
# #                     dx = (hand_x - prev_hand_x) * SENSITIVITY
# #                     dy = (hand_y - prev_hand_y) * SENSITIVITY
                    
# #                     # Update virtual cursor position from displacement
# #                     cursor_x += dx
# #                     cursor_y += dy
                    
# #                     # Clamp to screen bounds
# #                     cursor_x = np.clip(cursor_x, 0, SCREEN_W)
# #                     cursor_y = np.clip(cursor_y, 0, SCREEN_H)
                
# #                 # Apply 1-Euro smooth/kinetic filter to virtual cursor position
# #                 sm_x = filter_x(cursor_x)
# #                 sm_y = filter_y(cursor_y)
                
# #                 # Send smoothed commands directly to Mac Quartz Hardware API
# #                 if is_pinching:
# #                     if not is_dragging:
# #                         mac_mouse.down(sm_x, sm_y)
# #                         is_dragging = True
# #                     else:
# #                         mac_mouse.drag(sm_x, sm_y)
# #                     sys_state = "CLICK"
# #                 else:
# #                     if is_dragging:
# #                         mac_mouse.up(sm_x, sm_y)
# #                         is_dragging = False
# #                     mac_mouse.move(sm_x, sm_y)

# #                 prev_sm_x, prev_sm_y = sm_x, sm_y # Store smoothed for drag/up events
# #                 # Visual state and color update
# #                 sys_state = sys_state if sys_state == "CLICK" else "TENSION" if tension < PINCH_OFF_THRESH else "TRACKING"
                
# #                 # Store current for next relative calculation
# #                 prev_hand_x, prev_hand_y = hand_x, hand_y

# #         # 4. Final step: Draw Holographic Cyber UI
# #         frame = hud.draw(frame, sys_state, hud_x, hud_y, tension)
        
# #         cv2.imshow("JARVIS MARK VII", frame)
# #         if cv2.waitKey(1) & 0xFF == ord('q'): break

# #     cap.release()
# #     cv2.destroyAllWindows()

# # if __name__ == "__main__":
# #     main()




# # mark 9.1 patch 
# import cv2
# import numpy as np
# import mediapipe as mp
# import pyautogui
# import mac_mouse  
# from utils import OneEuroFilter, CyberHUD

# CAM_W, CAM_H = 640, 480
# SCREEN_W, SCREEN_H = pyautogui.size()

# # SENSITIVITY: 3.0 means a small physical hand movement covers the whole screen.
# SENSITIVITY = 3.0 

# def get_pinch_ratio_2d(lms):
#     thumb = np.array([lms.landmark[4].x, lms.landmark[4].y])
#     index = np.array([lms.landmark[8].x, lms.landmark[8].y])
#     wrist = np.array([lms.landmark[0].x, lms.landmark[0].y])
#     mcp = np.array([lms.landmark[5].x, lms.landmark[5].y])
    
#     pinch_dist = np.linalg.norm(thumb - index)
#     palm_size = np.linalg.norm(wrist - mcp)
#     return pinch_dist / palm_size if palm_size > 0 else 1.0

# def count_open_fingers_sideways(lms):
#     open_count = 0
#     wrist = np.array([lms.landmark[0].x, lms.landmark[0].y])
#     tips, pips = [8, 12, 16, 20], [6, 10, 14, 18]

#     for t, p in zip(tips, pips):
#         tip = np.array([lms.landmark[t].x, lms.landmark[t].y])
#         pip = np.array([lms.landmark[p].x, lms.landmark[p].y])
#         if np.linalg.norm(tip - wrist) > np.linalg.norm(pip - wrist):
#             open_count += 1
#     return open_count

# def main():
#     cap = cv2.VideoCapture(0)
#     cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    
#     hands = mp.solutions.hands.Hands(max_num_hands=1, model_complexity=1, min_detection_confidence=0.8)
    
#     hud = CyberHUD()
    
#     # EXTREME STABILITY FILTERS
#     filter_x = OneEuroFilter(mincutoff=0.005, beta=0.002) 
#     filter_y = OneEuroFilter(mincutoff=0.005, beta=0.002)

#     is_dragging = False
#     prev_hand_x, prev_hand_y = None, None
#     cursor_x, cursor_y = SCREEN_W / 2, SCREEN_H / 2 

#     pinch_frame_count = 0
#     PINCH_ON_THRESH = 0.22
#     PINCH_OFF_THRESH = 0.32
    
#     clutch_repositioning = False

#     print("MARK IX.1 ONLINE. INERTIAL DAMPENERS AT MAXIMUM.")

#     while True:
#         success, frame = cap.read()
#         if not success: continue
#         frame = cv2.flip(frame, 1)
        
#         result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        
#         sys_state = "SEARCHING"
#         hud_x, hud_y = CAM_W/2, CAM_H/2
#         tension = 1.0

#         if result.multi_hand_landmarks:
#             lms = result.multi_hand_landmarks[0]
#             fingers_up = count_open_fingers_sideways(lms)
            
#             # Anchor point (Palm Center)
#             hand_x = lms.landmark[9].x * CAM_W
#             hand_y = lms.landmark[9].y * CAM_H
#             hud_x, hud_y = hand_x, hand_y
            
#             # --- THE CLUTCH (Fist) ---
#             if fingers_up <= 1: # Make it easier to trigger the clutch
#                 if not clutch_repositioning:
#                     clutch_repositioning = True
#                     if is_dragging:
#                          mac_mouse.up(prev_sm_x, prev_sm_y) 
#                          is_dragging = False
#                     prev_hand_x, prev_hand_y = None, None
#                 sys_state = "CLUTCH (LIFTED)"
            
#             # --- TRACKING MODE ---
#             else:
#                 if clutch_repositioning:
#                     clutch_repositioning = False
#                     prev_hand_x, prev_hand_y = hand_x, hand_y

#                 tension = get_pinch_ratio_2d(lms)
                
#                 if tension < PINCH_ON_THRESH:
#                     pinch_frame_count += 1
#                 elif tension > PINCH_OFF_THRESH:
#                     pinch_frame_count = 0
                
#                 is_pinching = pinch_frame_count >= 2

#                 if prev_hand_x is not None:
#                     # Deadzone: Ignore micro-movements of the physical hand
#                     raw_dx = hand_x - prev_hand_x
#                     raw_dy = hand_y - prev_hand_y
                    
#                     if abs(raw_dx) > 1 or abs(raw_dy) > 1:
#                         dx = raw_dx * SENSITIVITY
#                         dy = raw_dy * SENSITIVITY
#                         cursor_x += dx
#                         cursor_y += dy
                        
#                         cursor_x = np.clip(cursor_x, 0, SCREEN_W)
#                         cursor_y = np.clip(cursor_y, 0, SCREEN_H)
                
#                 # Dynamic Stability
#                 if tension < PINCH_OFF_THRESH:
#                     # Sniper Mode: Heavy friction when preparing to click
#                     filter_x.mincutoff, filter_x.beta = 0.001, 0.0001
#                     filter_y.mincutoff, filter_y.beta = 0.001, 0.0001
#                 else:
#                     # Normal tracking friction
#                     filter_x.mincutoff, filter_x.beta = 0.005, 0.002
#                     filter_y.mincutoff, filter_y.beta = 0.005, 0.002

#                 sm_x = filter_x(cursor_x)
#                 sm_y = filter_y(cursor_y)
                
#                 if is_pinching:
#                     if not is_dragging:
#                         mac_mouse.down(sm_x, sm_y)
#                         is_dragging = True
#                     else:
#                         mac_mouse.drag(sm_x, sm_y)
#                     sys_state = "CLICK"
#                 else:
#                     if is_dragging:
#                         mac_mouse.up(sm_x, sm_y)
#                         is_dragging = False
#                     mac_mouse.move(sm_x, sm_y)

#                 prev_sm_x, prev_sm_y = sm_x, sm_y 
#                 sys_state = sys_state if sys_state == "CLICK" else "TENSION" if tension < PINCH_OFF_THRESH else "TRACKING"
#                 prev_hand_x, prev_hand_y = hand_x, hand_y

#         # Draw the new Massive HUD
#         frame = hud.draw(frame, sys_state, hud_x, hud_y, tension)
        
#         cv2.imshow("JARVIS MARK IX.1", frame)
#         if cv2.waitKey(1) & 0xFF == ord('q'): break

#     cap.release()
#     cv2.destroyAllWindows()

# if __name__ == "__main__":
#     main()




# mark 9.1 patch with sound 
import cv2
import numpy as np
import mediapipe as mp
import pyautogui
import mac_mouse  
import pygame  # NEW: The Audio Engine
import os
from utils import OneEuroFilter, CyberHUD

CAM_W, CAM_H = 640, 480
SCREEN_W, SCREEN_H = pyautogui.size()
SENSITIVITY = 3.0 

# --- AUDIO SYSTEM INITIALIZATION ---
pygame.mixer.init()
try:
    # Look directly in the current working directory
    current_dir = os.path.dirname(os.path.abspath(__file__))
    charge_path = os.path.join(current_dir, "charge.wav")
    blast_path = os.path.join(current_dir, "blast.wav")
    
    sound_charge = pygame.mixer.Sound(charge_path)
    sound_blast = pygame.mixer.Sound(blast_path)
    
    sound_charge.set_volume(0.4) 
    sound_blast.set_volume(0.7)
    AUDIO_ENABLED = True
    print("MARK X AUDIO SYSTEMS: ONLINE")
except Exception as e:
    AUDIO_ENABLED = False
    print(f"\n[!] CRITICAL AUDIO FAILURE: {e}")
    print("[!] Ensure 'charge.wav' and 'blast.wav' are inside this exact folder.")

def get_pinch_ratio_2d(lms):
    thumb = np.array([lms.landmark[4].x, lms.landmark[4].y])
    index = np.array([lms.landmark[8].x, lms.landmark[8].y])
    wrist = np.array([lms.landmark[0].x, lms.landmark[0].y])
    mcp = np.array([lms.landmark[5].x, lms.landmark[5].y])
    pinch_dist = np.linalg.norm(thumb - index)
    palm_size = np.linalg.norm(wrist - mcp)
    return pinch_dist / palm_size if palm_size > 0 else 1.0

def count_open_fingers_sideways(lms):
    open_count = 0
    wrist = np.array([lms.landmark[0].x, lms.landmark[0].y])
    for t, p in zip([8, 12, 16, 20], [6, 10, 14, 18]):
        tip = np.array([lms.landmark[t].x, lms.landmark[t].y])
        pip = np.array([lms.landmark[p].x, lms.landmark[p].y])
        if np.linalg.norm(tip - wrist) > np.linalg.norm(pip - wrist):
            open_count += 1
    return open_count

def main():
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    
    hands = mp.solutions.hands.Hands(max_num_hands=1, model_complexity=1, min_detection_confidence=0.8)
    hud = CyberHUD()
    
    filter_x = OneEuroFilter(mincutoff=0.005, beta=0.002) 
    filter_y = OneEuroFilter(mincutoff=0.005, beta=0.002)

    is_dragging = False
    prev_hand_x, prev_hand_y = None, None
    cursor_x, cursor_y = SCREEN_W / 2, SCREEN_H / 2 

    pinch_frame_count = 0
    # Increased sensitivity so you don't have to squeeze your fingers as hard
    PINCH_ON_THRESH = 0.45  
    PINCH_OFF_THRESH = 0.55 
    clutch_repositioning = False

    # --- SOUND STATE TRACKERS ---
    was_in_tension = False

    print("MARK X HOLOGRAPHIC CORE ACTIVE.")

    while True:
        success, frame = cap.read()
        if not success: continue
        frame = cv2.flip(frame, 1)
        
        result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        sys_state = "SEARCHING"
        hud_x, hud_y = CAM_W/2, CAM_H/2
        tension = 1.0

        if result.multi_hand_landmarks:
            lms = result.multi_hand_landmarks[0]
            fingers_up = count_open_fingers_sideways(lms)
            
            hand_x = lms.landmark[9].x * CAM_W
            hand_y = lms.landmark[9].y * CAM_H
            hud_x, hud_y = hand_x, hand_y
            
            # --- THE CLUTCH ---
            if fingers_up <= 1: 
                if not clutch_repositioning:
                    clutch_repositioning = True
                    if is_dragging:
                         mac_mouse.up(prev_sm_x, prev_sm_y) 
                         is_dragging = False
                    prev_hand_x, prev_hand_y = None, None
                    was_in_tension = False # Reset sound state
                sys_state = "CLUTCH (LIFTED)"
            
            # --- TRACKING MODE ---
            else:
                if clutch_repositioning:
                    clutch_repositioning = False
                    prev_hand_x, prev_hand_y = hand_x, hand_y

                tension = get_pinch_ratio_2d(lms)
                
                if tension < PINCH_ON_THRESH:
                    pinch_frame_count += 1
                elif tension > PINCH_OFF_THRESH:
                    pinch_frame_count = 0
                
                is_pinching = pinch_frame_count >= 2

                # --- AUDIO TRIGGER LOGIC ---
                is_in_tension = tension < PINCH_OFF_THRESH and not is_pinching
                
                if AUDIO_ENABLED:
                    # Trigger Charge-Up Sound (Only once when entering tension zone)
                    if is_in_tension and not was_in_tension:
                        sound_charge.play()
                    # Stop Charge-Up Sound if we abort the click
                    elif not is_in_tension and was_in_tension and not is_pinching:
                        sound_charge.stop()

                was_in_tension = is_in_tension # Update state for next frame

                # Deadzone & Movement Calculation
                if prev_hand_x is not None:
                    raw_dx = hand_x - prev_hand_x
                    raw_dy = hand_y - prev_hand_y
                    
                    if abs(raw_dx) > 1 or abs(raw_dy) > 1:
                        cursor_x += raw_dx * SENSITIVITY
                        cursor_y += raw_dy * SENSITIVITY
                        cursor_x = np.clip(cursor_x, 0, SCREEN_W)
                        cursor_y = np.clip(cursor_y, 0, SCREEN_H)
                
                # Dynamic Stability
                if tension < PINCH_OFF_THRESH:
                    filter_x.mincutoff, filter_x.beta = 0.001, 0.0001
                    filter_y.mincutoff, filter_y.beta = 0.001, 0.0001
                else:
                    filter_x.mincutoff, filter_x.beta = 0.005, 0.002
                    filter_y.mincutoff, filter_y.beta = 0.005, 0.002

                sm_x = filter_x(cursor_x)
                sm_y = filter_y(cursor_y)
                
                if is_pinching:
                    if not is_dragging:
                        # --- TRIGGER BLAST SOUND ---
                        if AUDIO_ENABLED:
                            sound_charge.stop() # Cut the charge sound instantly
                            sound_blast.play()  # Fire the blast
                        
                        mac_mouse.down(sm_x, sm_y)
                        is_dragging = True
                    else:
                        mac_mouse.drag(sm_x, sm_y)
                    sys_state = "CLICK"
                else:
                    if is_dragging:
                        mac_mouse.up(sm_x, sm_y)
                        is_dragging = False
                    mac_mouse.move(sm_x, sm_y)

                prev_sm_x, prev_sm_y = sm_x, sm_y 
                sys_state = sys_state if sys_state == "CLICK" else "TENSION" if tension < PINCH_OFF_THRESH else "TRACKING"
                prev_hand_x, prev_hand_y = hand_x, hand_y

        frame = hud.draw(frame, sys_state, hud_x, hud_y, tension)
        cv2.imshow("JARVIS MARK X", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()