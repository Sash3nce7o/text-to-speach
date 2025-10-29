import pyttsx3

class TextToSpeech:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.voices = self.engine.getProperty('voices')
        
    def list_voices(self):
        """List available voices"""
        print("Available voices:")
        for i, voice in enumerate(self.voices):
            print(f"{i}: {voice.name} ({voice.lang})")
    
    def set_voice(self, voice_index):
        """Set voice by index"""
        if 0 <= voice_index < len(self.voices):
            self.engine.setProperty('voice', self.voices[voice_index].id)
            print(f"Voice set to: {self.voices[voice_index].name}")
        else:
            print("Invalid voice index")
    
    def set_rate(self, rate):
        """Set speech rate (words per minute)"""
        self.engine.setProperty('rate', rate)
        print(f"Speech rate set to: {rate}")
    
    def set_volume(self, volume):
        """Set volume (0.0 to 1.0)"""
        self.engine.setProperty('volume', max(0.0, min(1.0, volume)))
        print(f"Volume set to: {volume}")
    
    def speak(self, text):
        """Convert text to speech"""
        print(f"Speaking: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def save_to_file(self, text, filename):
        """Save speech to audio file"""
        print(f"Saving speech to {filename}")
        self.engine.save_to_file(text, filename)
        self.engine.runAndWait()

def main():
    tts = TextToSpeech()
    
    print("=== Text-to-Speech Application ===")
    tts.list_voices()
    
    while True:
        print("\nOptions:")
        print("1. Enter text to speak")
        print("2. Change voice")
        print("3. Change speech rate")
        print("4. Change volume")
        print("5. Save speech to file")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            text = input("Enter text to speak: ")
            tts.speak(text)
        elif choice == '2':
            tts.list_voices()
            try:
                voice_index = int(input("Enter voice index: "))
                tts.set_voice(voice_index)
            except ValueError:
                print("Invalid input")
        elif choice == '3':
            try:
                rate = int(input("Enter speech rate (default 200): "))
                tts.set_rate(rate)
            except ValueError:
                print("Invalid input")
        elif choice == '4':
            try:
                volume = float(input("Enter volume (0.0-1.0): "))
                tts.set_volume(volume)
            except ValueError:
                print("Invalid input")
        elif choice == '5':
            text = input("Enter text to save: ")
            filename = input("Enter filename (e.g., output.mp3): ")
            tts.save_to_file(text, filename)
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
