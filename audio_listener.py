import speech_recognition as sr

def listen_audio():
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=1)  # Shorter noise adjustment
            try:
                audio = recognizer.listen(source, timeout=10, phrase_time_limit=10)  # Increased timeout and phrase limit
                print("Audio captured successfully.")
                return audio
            except sr.WaitTimeoutError:
                print("No voice detected within timeout.")
                return None
            except sr.UnknownValueError:
                print("Audio captured but not recognized.")
                return None
    except Exception as e:
        print(f"Error accessing microphone: {e}")
        print("Please check if your microphone is connected and not being used by another application.")
        return None

def test_microphone():
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Testing microphone...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source, timeout=5)
            print("Microphone test successful - audio captured.")
            return True
    except Exception as e:
        print(f"Microphone test failed: {e}")
        return False
