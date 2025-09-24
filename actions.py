import webbrowser
import pyautogui
import time
import os
import cv2
import numpy as np
import mss

# Screen recording function
def record_screen(duration=10, filename="screen_recording.mp4"):
    """
    Record full screen for `duration` seconds and save to filename
    """
    with mss.mss() as sct:
        monitor = sct.monitors[1]  # Primary monitor
        width = monitor["width"]
        height = monitor["height"]

        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        out = cv2.VideoWriter(filename, fourcc, 20.0, (width, height))

        print(f"🎥 Recording screen for {duration} seconds...")
        start_time = time.time()
        while True:
            img = np.array(sct.grab(monitor))
            frame = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
            out.write(frame)
            if time.time() - start_time > duration:
                break

        out.release()
    print(f"🎥 Screen recording saved as {filename}")

# Main action performer
def perform_action(intent):
    if intent == "Turn on the light":
        print("✅ Light turned on (simulation)")
    elif intent == "Play music":
        print("🎵 Playing music (simulation)")
    elif intent == "Open browser":
        webbrowser.open("https://www.google.com")
        print("🌐 Browser opened")
    elif intent == "Shutdown system":
        os.system("shutdown /s /t 5")
        print("💻 System shutdown initiated")
    elif intent == "Open Xbox Game Bar":
        pyautogui.hotkey('win', 'g')
        print("🎮 Xbox Game Bar opened")
    elif intent == "Record Screen":
        # Call screen recording
        record_screen(duration=10, filename="my_screen_record.mp4")
    else:
        print("❌ Unknown command")
