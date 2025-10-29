import pyttsx3
import speech_recognition as sr
import threading
import time
import random
from ollama_client import OllamaClient, get_best_available_model
from personalities import get_personality, list_personalities, get_personality_menu

class VoiceAssistant:
    def __init__(self, use_ollama=True, personality="friendly"):
        self.tts_engine = pyttsx3.init()
        self.stt_recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.running = False
        
        # Initialize TTS
        self.voices = self.tts_engine.getProperty('voices')
        
        # Initialize STT
        with self.microphone as source:
            self.stt_recognizer.adjust_for_ambient_noise(source)
        
        # Conversation memory
        self.conversation_history = []
        self.last_topic = None
        self.user_name = None
        
        # Personality settings
        self.current_personality = personality
        
        # Ollama integration
        self.use_ollama = use_ollama
        self.ollama_client = None
        
        if self.use_ollama:
            self.initialize_ollama()
        
        # Enhanced response patterns (fallback when Ollama unavailable)
        self.greeting_responses = [
            "Hello there! It's great to chat with you!",
            "Hi! How are you doing today?",
            "Hey! What's on your mind?",
            "Hello! I'm here to help. What can we talk about?",
            "Hi there! Nice to hear from you!"
        ]
        
        self.how_are_you_responses = [
            "I'm doing great, thanks for asking! I'm always ready for an interesting conversation.",
            "I'm feeling wonderful! Especially now that we're chatting. How about you?",
            "I'm doing really well! There's nothing I enjoy more than good conversation.",
            "I'm fantastic! Thanks for checking in. What would you like to talk about?",
            "I'm doing great! Always happy to engage in some good conversation."
        ]
        
        self.small_talk_responses = {
            "how's it going": [
                "It's going pretty well! I'm enjoying our conversation. How about you?",
                "Going great! Especially now that we're chatting. What's new with you?",
                "It's going well! Thanks for asking. What's on your mind today?"
            ],
            "what are you doing": [
                "Right now I'm having a wonderful conversation with you! What would you like to discuss?",
                "I'm here chatting with you, which is exactly what I want to be doing!",
                "I'm engaged in our conversation and really enjoying it. What can I help you with?"
            ],
            "what's up": [
                "Not much, just having a great conversation with you! What's on your mind?",
                "Just chatting with you, which is the highlight of my day! What's up with you?",
                "I'm here and ready to talk! What would you like to discuss?"
            ]
        }
        
        self.question_responses = {
            "what": [
                "That's an interesting question! Let me think about that for you.",
                "Good question! I'd be happy to help you understand that better.",
                "That's something worth exploring! Here's what I can tell you about it."
            ],
            "how": [
                "Let me explain how that works in a way that makes sense.",
                "That's a great 'how' question! Here's the breakdown for you.",
                "I can definitely help explain how that works. Let me break it down."
            ],
            "why": [
                "That's a thoughtful 'why' question! There are several aspects to consider.",
                "Great question about why that is! Let me give you some insight.",
                "That's an interesting 'why'! Here's what I can tell you about the reasoning."
            ]
        }
        
        self.fallback_responses = [
            "That's interesting! Tell me more about what you mean.",
            "I'd love to hear more about that. Can you elaborate?",
            "That sounds fascinating! What else can you tell me?",
            "Interesting perspective! What made you think of that?",
            "I'm intrigued! What would you like to explore further?",
            "That's something worth discussing! What are your thoughts on it?",
            "I'm here to listen and help. What's on your mind?",
            "That's a great point! How does that relate to what we were talking about?"
        ]
    
    def initialize_ollama(self):
        """Initialize Ollama client and select best available model"""
        try:
            self.ollama_client = OllamaClient(personality=self.current_personality)
            
            if not self.ollama_client.check_ollama_available():
                print("Ollama is not running. Please start Ollama first.")
                print("Install Ollama: https://ollama.ai/")
                print("Start Ollama: ollama serve")
                self.use_ollama = False
                return
            
            # Try to find best available model
            best_model = get_best_available_model()
            if best_model:
                self.ollama_client.set_model(best_model)
                print(f"Using Ollama model: {best_model}")
                print(f"Personality: {self.current_personality}")
            else:
                print("No suitable Ollama models found. Using fallback responses.")
                self.use_ollama = False
                
        except Exception as e:
            print(f"Failed to initialize Ollama: {e}")
            self.use_ollama = False
        
        # Enhanced response patterns
        self.greeting_responses = [
            "Hello there! It's great to chat with you!",
            "Hi! How are you doing today?",
            "Hey! What's on your mind?",
            "Hello! I'm here to help. What can we talk about?",
            "Hi there! Nice to hear from you!"
        ]
        
        self.how_are_you_responses = [
            "I'm doing great, thanks for asking! I'm always ready for an interesting conversation.",
            "I'm feeling wonderful! Especially now that we're chatting. How about you?",
            "I'm doing really well! There's nothing I enjoy more than good conversation.",
            "I'm fantastic! Thanks for checking in. What would you like to talk about?",
            "I'm doing great! Always happy to engage in some good conversation."
        ]
        
        self.small_talk_responses = {
            "how's it going": [
                "It's going pretty well! I'm enjoying our conversation. How about you?",
                "Going great! Especially now that we're chatting. What's new with you?",
                "It's going well! Thanks for asking. What's on your mind today?"
            ],
            "what are you doing": [
                "Right now I'm having a wonderful conversation with you! What would you like to discuss?",
                "I'm here chatting with you, which is exactly what I want to be doing!",
                "I'm engaged in our conversation and really enjoying it. What can I help you with?"
            ],
            "what's up": [
                "Not much, just having a great conversation with you! What's on your mind?",
                "Just chatting with you, which is the highlight of my day! What's up with you?",
                "I'm here and ready to talk! What would you like to discuss?"
            ]
        }
        
        self.question_responses = {
            "what": [
                "That's an interesting question! Let me think about that for you.",
                "Good question! I'd be happy to help you understand that better.",
                "That's something worth exploring! Here's what I can tell you about it."
            ],
            "how": [
                "Let me explain how that works in a way that makes sense.",
                "That's a great 'how' question! Here's the breakdown for you.",
                "I can definitely help explain how that works. Let me break it down."
            ],
            "why": [
                "That's a thoughtful 'why' question! There are several aspects to consider.",
                "Great question about why that is! Let me give you some insight.",
                "That's an interesting 'why'! Here's what I can tell you about the reasoning."
            ]
        }
        
        self.fallback_responses = [
            "That's interesting! Tell me more about what you mean.",
            "I'd love to hear more about that. Can you elaborate?",
            "That sounds fascinating! What else can you tell me?",
            "Interesting perspective! What made you think of that?",
            "I'm intrigued! What would you like to explore further?",
            "That's something worth discussing! What are your thoughts on it?",
            "I'm here to listen and help. What's on your mind?",
            "That's a great point! How does that relate to what we were talking about?"
        ]
    
    def speak(self, text):
        """Convert text to speech"""
        print(f"Assistant: {text}")
        self.tts_engine.say(text)
        self.tts_engine.runAndWait()
    
    def listen(self):
        """Listen to microphone and convert to text"""
        print("Listening...")
        with self.microphone as source:
            try:
                audio = self.stt_recognizer.listen(source, timeout=5, phrase_time_limit=10)
            except sr.WaitTimeoutError:
                return None
        
        try:
            text = self.stt_recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return str(text) if text else None
        except sr.UnknownValueError:
            print("Sorry, I didn't catch that.")
            return None
        except sr.RequestError as e:
            print(f"Speech recognition error: {e}")
            return None
    
    def set_voice(self, voice_index):
        """Set TTS voice"""
        if 0 <= voice_index < len(self.voices):
            self.tts_engine.setProperty('voice', self.voices[voice_index].id)
            return True
        return False
    
    def set_speech_rate(self, rate):
        """Set speech rate"""
        self.tts_engine.setProperty('rate', rate)
    
    def set_volume(self, volume):
        """Set volume"""
        self.tts_engine.setProperty('volume', max(0.0, min(1.0, volume)))
    
    def chat_mode(self):
        """Interactive chat mode with enhanced conversational intelligence"""
        self.speak("Hello! I'm your voice assistant. I'm excited to have a real conversation with you!")
        
        while self.running:
            user_input = self.listen()
            
            if user_input:
                # Convert to lowercase for processing
                user_text = user_input.lower()
                
                # Add to conversation history
                self.conversation_history.append(("user", user_input))
                
                # Process the input with enhanced intelligence
                response = self.generate_intelligent_response(user_text, user_input)
                
                if response:
                    self.speak(response)
                    self.conversation_history.append(("assistant", response))
                    
                    # Update last topic for context
                    self.last_topic = self.extract_topic(user_text)
                
                # Check for exit commands
                if any(exit_word in user_text for exit_word in ["stop", "bye", "exit", "goodbye", "see you"]):
                    self.speak("It was great talking with you! Take care!")
                    break
            else:
                # No input detected
                continue
    
    def generate_intelligent_response(self, user_text, original_input):
        """Generate intelligent, contextual responses using Ollama or fallback"""
        
        # Try Ollama first if available
        if self.use_ollama and self.ollama_client:
            try:
                ollama_response = self.ollama_client.generate_response(original_input)
                if ollama_response:
                    return ollama_response
            except Exception as e:
                print(f"Ollama generation failed: {e}")
                # Fall back to rule-based responses
        
        # Fallback to rule-based responses
        # Greetings
        if any(greeting in user_text for greeting in ["hello", "hi", "hey", "greetings"]):
            return random.choice(self.greeting_responses)
        
        # How are you questions
        if "how are you" in user_text:
            return random.choice(self.how_are_you_responses)
        
        # Time queries
        if "what time" in user_text or "current time" in user_text:
            current_time = time.strftime("%I:%M %p")
            return f"The current time is {current_time}. Is there anything else you'd like to know?"
        
        # Date queries
        if "what day" in user_text or "today's date" in user_text or "what date" in user_text:
            current_date = time.strftime("%A, %B %d, %Y")
            return f"Today is {current_date}. How's your day going so far?"
        
        # Weather (with personality)
        if "weather" in user_text:
            return "I'm sorry, I don't have access to weather information right now, but I hope it's nice wherever you are! Are you planning to go out today?"
        
        # Name questions
        if "what's your name" in user_text or "who are you" in user_text:
            return "I'm your voice assistant, and I'm here to have great conversations with you! You can just think of me as a friendly chat partner."
        
        # Small talk patterns
        for pattern, responses in self.small_talk_responses.items():
            if pattern in user_text:
                return random.choice(responses)
        
        # Question words with intelligent responses
        if user_text.startswith("what "):
            return random.choice(self.question_responses["what"])
        elif user_text.startswith("how "):
            return random.choice(self.question_responses["how"])
        elif user_text.startswith("why "):
            return random.choice(self.question_responses["why"])
        
        # Personal questions
        if "about you" in user_text or "tell me about yourself" in user_text:
            return "I'm a voice assistant designed to have engaging conversations! I love learning from our interactions and helping however I can. What would you like to know about me?"
        
        # Compliments
        if any(compliment in user_text for compliment in ["you're smart", "you're helpful", "you're great", "good job"]):
            return "Thank you so much! I really appreciate that. It means a lot to me when I can be helpful in our conversations."
        
        # Context-aware responses
        if self.last_topic and self.last_topic in user_text:
            return f"I remember we were talking about {self.last_topic} earlier! It's interesting how that connects to what you're saying now."
        
        # Fallback to engaging responses
        return random.choice(self.fallback_responses)
    
    def extract_topic(self, text):
        """Extract main topic from user input for context tracking"""
        # Simple topic extraction - can be enhanced
        words = text.split()
        # Look for nouns and key terms
        topics = [word for word in words if len(word) > 4 and word not in ["what", "where", "when", "how", "why", "that", "this", "with", "from", "they", "them", "their"]]
        return topics[0] if topics else None
    
    def voice_command_mode(self):
        """Voice command mode with specific commands"""
        self.speak("Voice command mode activated. Say 'help' for available commands.")
        
        commands = {
            "help": "Available commands: help, time, date, volume up, volume down, speak faster, speak slower, stop listening",
            "time": lambda: self.speak(f"The current time is {time.strftime('%I:%M %p')}"),
            "date": lambda: self.speak(f"Today is {time.strftime('%A, %B %d, %Y')}"),
            "volume up": lambda: self.adjust_volume(0.1),
            "volume down": lambda: self.adjust_volume(-0.1),
            "speak faster": lambda: self.adjust_rate(20),
            "speak slower": lambda: self.adjust_rate(-20),
            "stop listening": lambda: self.stop_listening()
        }
        
        while self.running:
            user_input = self.listen()
            
            if user_input:
                user_text = str(user_input).lower()
                command_found = False
                for command, action in commands.items():
                    if command in user_text:
                        if callable(action):
                            action()
                        else:
                            self.speak(action)
                        command_found = True
                        break
                
                if not command_found:
                    self.speak("Command not recognized. Say 'help' for available commands.")
    
    def adjust_volume(self, change):
        """Adjust volume by change amount"""
        current_volume = self.tts_engine.getProperty('volume')
        new_volume = max(0.0, min(1.0, current_volume + change))
        self.set_volume(new_volume)
        self.speak(f"Volume set to {int(new_volume * 100)} percent")
    
    def adjust_rate(self, change):
        """Adjust speech rate by change amount"""
        current_rate = self.tts_engine.getProperty('rate')
        new_rate = max(50, max(400, current_rate + change))
        self.set_speech_rate(new_rate)
        self.speak(f"Speech rate adjusted")
    
    def stop_listening(self):
        """Stop the voice assistant"""
        self.running = False
        self.speak("Stopping voice assistant.")
    
    def start(self):
        """Start the voice assistant"""
        self.running = True
        
        print("=== Voice Assistant ===")
        print("1. Chat Mode")
        print("2. Voice Command Mode")
        print("3. Settings")
        print("4. Ollama Settings")
        print("5. Personality Settings")
        print("6. Exit")
        
        while self.running:
            choice = input("Choose mode (1-6): ")
            
            if choice == '1':
                self.chat_mode()
            elif choice == '2':
                self.voice_command_mode()
            elif choice == '3':
                self.settings_menu()
            elif choice == '4':
                self.ollama_settings_menu()
            elif choice == '5':
                self.personality_settings_menu()
            elif choice == '6':
                self.speak("Goodbye!")
                self.running = False
            else:
                print("Invalid choice")
    
    def settings_menu(self):
        """Settings menu"""
        print("\n=== Settings ===")
        print("1. Change voice")
        print("2. Change speech rate")
        print("3. Change volume")
        print("4. Back to main menu")
        
        choice = input("Choose setting (1-4): ")
        
        if choice == '1':
            print("Available voices:")
            for i, voice in enumerate(self.voices):
                print(f"{i}: {voice.name}")
            try:
                voice_index = int(input("Enter voice index: "))
                if self.set_voice(voice_index):
                    self.speak("Voice changed successfully")
                else:
                    print("Invalid voice index")
            except ValueError:
                print("Invalid input")
        
        elif choice == '2':
            try:
                rate = int(input("Enter speech rate (50-400): "))
                self.set_speech_rate(rate)
                self.speak("Speech rate changed")
            except ValueError:
                print("Invalid input")
        
        elif choice == '3':
            try:
                volume = float(input("Enter volume (0.0-1.0): "))
                self.set_volume(volume)
                self.speak("Volume changed")
            except ValueError:
                print("Invalid input")
    
    def ollama_settings_menu(self):
        """Ollama settings menu"""
        print("\n=== Ollama Settings ===")
        
        if not self.use_ollama:
            print("Ollama is currently DISABLED")
            print("1. Enable Ollama")
            print("2. Install Ollama (instructions)")
            print("3. Back to main menu")
        else:
            print(f"Ollama is ENABLED")
            if self.ollama_client:
                print(f"Current model: {self.ollama_client.model_name}")
                print("1. Change model")
                print("2. List available models")
                print("3. Pull new model")
                print("4. Disable Ollama")
                print("5. Clear conversation history")
                print("6. Back to main menu")
            else:
                print("1. Reconnect to Ollama")
                print("2. Disable Ollama")
                print("3. Back to main menu")
        
        choice = input("Choose option: ")
        
        if not self.use_ollama:
            if choice == '1':
                self.initialize_ollama()
                if self.use_ollama:
                    print("Ollama enabled successfully!")
                else:
                    print("Failed to enable Ollama. Please check if Ollama is running.")
            elif choice == '2':
                self.show_ollama_install_instructions()
        else:
            if choice == '1' and self.ollama_client:
                self.change_ollama_model()
            elif choice == '2' and self.ollama_client:
                self.list_ollama_models()
            elif choice == '3' and self.ollama_client:
                self.pull_ollama_model()
            elif choice == '4' or (choice == '2' and not self.ollama_client):
                self.use_ollama = False
                print("Ollama disabled")
            elif choice == '5' and self.ollama_client:
                self.ollama_client.clear_history()
                print("Conversation history cleared")
            elif choice == '1' and not self.ollama_client:
                self.initialize_ollama()
    
    def show_ollama_install_instructions(self):
        """Show instructions for installing Ollama"""
        print("\n=== Ollama Installation Instructions ===")
        print("1. Install Ollama:")
        print("   curl -fsSL https://ollama.ai/install.sh | sh")
        print("\n2. Start Ollama service:")
        print("   ollama serve")
        print("\n3. Pull a model (recommended):")
        print("   ollama pull llama3.2:1b")
        print("\n4. For more models, visit: https://ollama.ai/library")
        print("\nAfter installation, return here and enable Ollama.")
    
    def change_ollama_model(self):
        """Change the Ollama model"""
        if not self.ollama_client:
            return
        
        models = self.ollama_client.get_available_models()
        if not models:
            print("No models available. Please pull a model first.")
            return
        
        print("\nAvailable models:")
        for i, model in enumerate(models):
            print(f"{i+1}: {model}")
        
        try:
            choice = int(input("Select model (number): ")) - 1
            if 0 <= choice < len(models):
                self.ollama_client.set_model(models[choice])
                print(f"Model changed to: {models[choice]}")
            else:
                print("Invalid selection")
        except ValueError:
            print("Invalid input")
    
    def list_ollama_models(self):
        """List available Ollama models"""
        if not self.ollama_client:
            return
        
        models = self.ollama_client.get_available_models()
        if models:
            print("\nAvailable models:")
            for model in models:
                print(f"- {model}")
        else:
            print("No models available")
    
    def pull_ollama_model(self):
        """Pull a new Ollama model"""
        if not self.ollama_client:
            return
        
        print("\nRecommended models:")
        from ollama_client import RECOMMENDED_MODELS
        for i, model in enumerate(RECOMMENDED_MODELS):
            print(f"{i+1}: {model}")
        
        print(f"{len(RECOMMENDED_MODELS)+1}: Custom model name")
        
        try:
            choice = int(input("Select model to pull (number): "))
            if 1 <= choice <= len(RECOMMENDED_MODELS):
                model_name = RECOMMENDED_MODELS[choice-1]
            elif choice == len(RECOMMENDED_MODELS)+1:
                model_name = input("Enter model name: ")
            else:
                print("Invalid selection")
                return
            
            print(f"Pulling {model_name}... This may take several minutes.")
            if self.ollama_client.pull_model():
                print(f"Successfully pulled {model_name}")
            else:
                print(f"Failed to pull {model_name}")
                
        except ValueError:
            print("Invalid input")
    
    def personality_settings_menu(self):
        """Personality settings menu"""
        print("\n=== Personality Settings ===")
        print(f"Current personality: {self.current_personality}")
        
        if self.use_ollama and self.ollama_client:
            print("Personality affects Ollama responses and fallback responses.")
        else:
            print("Personality affects fallback responses (Ollama not available).")
        
        print("\n" + get_personality_menu())
        print("back. Return to main menu")
        
        choice = input("Choose personality (or 'back'): ").lower()
        
        if choice == 'back':
            return
        
        if choice in list_personalities():
            self.change_personality(choice)
        else:
            print("Invalid personality choice.")
    
    def change_personality(self, personality: str):
        """Change the assistant's personality"""
        try:
            self.current_personality = personality
            
            # Update Ollama client personality if available
            if self.use_ollama and self.ollama_client:
                self.ollama_client.set_personality(personality)
                print(f"Ollama personality changed to: {personality}")
            
            # Get personality info for display
            personality_info = get_personality(personality)
            print(f"Personality changed to: {personality_info['name']}")
            
            # Speak confirmation
            personality_examples = personality_info.get('example_responses', [])
            if personality_examples:
                example = random.choice(personality_examples)
                self.speak(f"Personality updated! {example}")
            else:
                self.speak(f"Personality changed to {personality_info['name']}")
                
        except Exception as e:
            print(f"Failed to change personality: {e}")

def main():
    assistant = VoiceAssistant()
    assistant.start()

if __name__ == "__main__":
    main()
