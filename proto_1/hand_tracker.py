import cv2
import mediapipe as mp

# Initialize globally to prevent overhead per frame
mp_hands = mp.solutions.hands
hands_module = mp_hands.Hands(
    max_num_hands=1, # Strict constraint: 1 hand only
    min_detection_confidence=0.75,
    min_tracking_confidence=0.75
)
mp_draw = mp.solutions.drawing_utils
TIP_IDS = [4, 8, 12, 16, 20] # Thumb, Index, Middle, Ring, Pinky

def hand_tracking(frame):
    """Processes the frame, draws landmarks, and returns coordinate list."""
    img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands_module.process(img_rgb)

    lms_list = []
    if results.multi_hand_landmarks:
        hand_lms = results.multi_hand_landmarks[0]
        # Draw landmarks and connections
        mp_draw.draw_landmarks(frame, hand_lms, mp_hands.HAND_CONNECTIONS)

        h, w, _ = frame.shape
        for id, lm in enumerate(hand_lms.landmark):
            cx, cy = int(lm.x * w), int(lm.y * h)
            lms_list.append([id, cx, cy])

    return lms_list, frame

def finger_state_detection(lms_list):
    """
    Determines which fingers are up. 
    Returns a list of 5 integers (1 = up, 0 = down).
    """
    fingers = []
    if len(lms_list) == 0:
        return fingers

    # Thumb: Check x-coordinates relative to inner joint 
    # (Works reliably assuming the hand is facing the camera)
    if lms_list[TIP_IDS[0]][1] > lms_list[TIP_IDS[0] - 1][1]:
        fingers.append(1)
    else:
        fingers.append(0)

    # Index, Middle, Ring, Pinky: Check if tip y is higher than pip y
    for id in range(1, 5):
        if lms_list[TIP_IDS[id]][2] < lms_list[TIP_IDS[id] - 2][2]:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers