import speech_recognition as sr
import time

class SpeechToText:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = None
        
    def list_microphones(self):
        """List available microphones"""
        mic_list = sr.Microphone.list_microphone_names()
        print("Available microphones:")
        for i, mic_name in enumerate(mic_list):
            print(f"{i}: {mic_name}")
        return mic_list
    
    def set_microphone(self, mic_index=None):
        """Set microphone by index (None for default)"""
        try:
            self.microphone = sr.Microphone(device_index=mic_index)
            print(f"Microphone set to: {sr.Microphone.list_microphone_names()[mic_index] if mic_index is not None else 'Default'}")
        except Exception as e:
            print(f"Error setting microphone: {e}")
            self.microphone = sr.Microphone()
    
    def adjust_for_ambient_noise(self, duration=1):
        """Adjust recognizer for ambient noise"""
        if not self.microphone:
            self.set_microphone()
        
        print("Adjusting for ambient noise...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=duration)
        print("Noise adjustment complete")
    
    def recognize_speech_google(self, language="en-US"):
        """Recognize speech using Google Speech Recognition"""
        if not self.microphone:
            self.set_microphone()
        
        print("Listening... Speak now!")
        with self.microphone as source:
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
            except sr.WaitTimeoutError:
                print("Listening timeout - no speech detected")
                return None
        
        try:
            print("Recognizing speech...")
            text = self.recognizer.recognize_google(audio, language=language)
            print(f"Recognized: {text}")
            return text
        except sr.UnknownValueError:
            print("Could not understand audio")
            return None
        except sr.RequestError as e:
            print(f"Google Speech Recognition error: {e}")
            return None
    
    def recognize_speech_sphinx(self, language="en-US"):
        """Recognize speech using CMU Sphinx (offline)"""
        if not self.microphone:
            self.set_microphone()
        
        print("Listening... Speak now!")
        with self.microphone as source:
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
            except sr.WaitTimeoutError:
                print("Listening timeout - no speech detected")
                return None
        
        try:
            print("Recognizing speech with Sphinx...")
            text = self.recognizer.recognize_sphinx(audio, language=language)
            print(f"Recognized: {text}")
            return text
        except sr.UnknownValueError:
            print("Could not understand audio")
            return None
        except sr.RequestError as e:
            print(f"Sphinx error: {e}")
            return None
    
    def recognize_from_file(self, file_path, engine="google"):
        """Recognize speech from audio file"""
        with sr.AudioFile(file_path) as source:
            audio = self.recognizer.record(source)
        
        try:
            if engine == "google":
                text = self.recognizer.recognize_google(audio)
            elif engine == "sphinx":
                text = self.recognizer.recognize_sphinx(audio)
            else:
                print("Unsupported engine")
                return None
            
            print(f"Recognized from file: {text}")
            return text
        except Exception as e:
            print(f"Error recognizing from file: {e}")
            return None

def main():
    stt = SpeechToText()
    
    print("=== Speech-to-Text Application ===")
    stt.list_microphones()
    stt.adjust_for_ambient_noise()
    
    while True:
        print("\nOptions:")
        print("1. Listen and recognize (Google)")
        print("2. Listen and recognize (Sphinx - offline)")
        print("3. Change microphone")
        print("4. Adjust for ambient noise")
        print("5. Recognize from audio file")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            text = stt.recognize_speech_google()
            if text:
                print(f"Final result: {text}")
        elif choice == '2':
            text = stt.recognize_speech_sphinx()
            if text:
                print(f"Final result: {text}")
        elif choice == '3':
            stt.list_microphones()
            try:
                mic_index = int(input("Enter microphone index (or -1 for default): "))
                if mic_index == -1:
                    stt.set_microphone(None)
                else:
                    stt.set_microphone(mic_index)
            except ValueError:
                print("Invalid input")
        elif choice == '4':
            try:
                duration = float(input("Enter duration in seconds (default 1): "))
                stt.adjust_for_ambient_noise(duration)
            except ValueError:
                print("Invalid input")
        elif choice == '5':
            file_path = input("Enter audio file path: ")
            engine = input("Enter engine (google/sphinx, default google): ").lower() or "google"
            stt.recognize_from_file(file_path, engine)
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
