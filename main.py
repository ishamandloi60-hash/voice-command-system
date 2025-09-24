from audio_listener import listen_audio, test_microphone
from speech_to_text import convert_speech_to_text
from intent_classifier import classify_intent
from actions import perform_action

def main():
    print("Voice Command Recognition System Started...")
    print("Testing microphone...")
    if not test_microphone():
        print("Microphone test failed. Please check your microphone settings and try again.")
        return
    print("Microphone test passed. Starting voice recognition...")
    while True:
        print("Listening for audio...")
        audio = listen_audio()
        if audio:
            print("Audio captured, converting to text...")
            text = convert_speech_to_text(audio)
            if text:
                print(f"Text: {text}")
                print("Classifying intent...")
                intent = classify_intent(text)
                print(f"Intent: {intent}")
                print("Performing action...")
                perform_action(intent)
            else:
                print("No text recognized.")
        else:
            print("No audio captured.")

if __name__ == "__main__":
    main()
