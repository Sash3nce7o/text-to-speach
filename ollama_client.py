"""
Ollama integration for intelligent voice assistant responses
"""

import ollama
import time
from typing import List, Dict, Optional

class OllamaClient:
    def __init__(self, model_name: str = "llama3.2:1b", personality: str = "friendly"):
        """
        Initialize Ollama client with specified model and personality
        
        Args:
            model_name: Name of Ollama model to use
            personality: Personality type for the assistant
        """
        self.model_name = model_name
        self.client = ollama.Client()
        self.conversation_history: List[Dict[str, str]] = []
        self.max_history = 10  # Keep last 10 exchanges for context
        self.personality = personality
        
        # Load personality-specific system prompt
        self.system_prompt = self.get_personality_prompt(personality)
    
    def check_ollama_available(self) -> bool:
        """Check if Ollama is running and accessible"""
        try:
            # Try to list models to test connection
            self.client.list()
            return True
        except Exception as e:
            print(f"Ollama not available: {e}")
            return False
    
    def check_model_available(self) -> bool:
        """Check if the specified model is available"""
        try:
            models = self.client.list()
            model_names = [model['name'].split(':')[0] for model in models['models']]
            return self.model_name.split(':')[0] in model_names
        except Exception:
            return False
    
    def pull_model(self) -> bool:
        """Pull the model if not available"""
        try:
            print(f"Pulling {self.model_name} model... This may take a few minutes.")
            self.client.pull(self.model_name)
            print(f"Successfully pulled {self.model_name}")
            return True
        except Exception as e:
            print(f"Failed to pull model: {e}")
            return False
    
    def generate_response(self, user_input: str) -> Optional[str]:
        """
        Generate intelligent response using Ollama
        
        Args:
            user_input: User's spoken input
            
        Returns:
            Generated response or None if failed
        """
        try:
            # Prepare conversation context
            messages = [{"role": "system", "content": self.system_prompt}]
            
            # Add recent conversation history
            for exchange in self.conversation_history[-self.max_history:]:
                messages.append(exchange)
            
            # Add current user input
            messages.append({"role": "user", "content": user_input})
            
            # Generate response
            response = self.client.chat(
                model=self.model_name,
                messages=messages,
                options={
                    'temperature': 0.7,  # Some creativity but consistent
                    'top_p': 0.9,
                    'max_tokens': 100,   # Keep responses concise for speech
                }
            )
            
            assistant_response = response['message']['content'].strip()
            
            # Add to conversation history
            self.conversation_history.append({"role": "user", "content": user_input})
            self.conversation_history.append({"role": "assistant", "content": assistant_response})
            
            # Keep history manageable
            if len(self.conversation_history) > self.max_history * 2:
                self.conversation_history = self.conversation_history[-self.max_history * 2:]
            
            return assistant_response
            
        except Exception as e:
            print(f"Error generating response: {e}")
            return None
    
    def get_available_models(self) -> List[str]:
        """Get list of available Ollama models"""
        try:
            models = self.client.list()
            return [model['name'] for model in models['models']]
        except Exception:
            return []
    
    def set_model(self, model_name: str) -> bool:
        """Change the model being used"""
        self.model_name = model_name
        return self.check_model_available()
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
    
    def get_model_info(self) -> Dict:
        """Get information about current model"""
        try:
            return self.client.show(self.model_name)
        except Exception:
            return {}
    
    def get_personality_prompt(self, personality: str) -> str:
        """Get system prompt for specific personality"""
        try:
            from personalities import get_personality
            personality_config = get_personality(personality)
            return personality_config.get("system_prompt", self.get_default_prompt())
        except Exception:
            return self.get_default_prompt()
    
    def get_default_prompt(self) -> str:
        """Get default system prompt"""
        return """You are a friendly, helpful voice assistant having a natural conversation. 
        Your responses should be:
        - Conversational and engaging
        - Brief but thoughtful (1-2 sentences typically)
        - Natural and human-like
        - Helpful and supportive
        - Never mention you're an AI or language model
        
        Keep responses concise since they will be spoken aloud. Be warm and engaging in your responses."""
    
    def set_personality(self, personality: str):
        """Change the assistant's personality"""
        self.personality = personality
        self.system_prompt = self.get_personality_prompt(personality)
        # Clear conversation history when personality changes
        self.conversation_history = []


# List of recommended lightweight models for voice assistants
RECOMMENDED_MODELS = [
    "llama3.2:1b",      # Very fast, good for voice
    "llama3.2:3b",      # Good balance of speed and quality
    "phi3:mini",        # Microsoft's small model
    "gemma:2b",         # Google's small model
    "mistral:7b",       # Good quality, still reasonable speed
]

def get_best_available_model() -> str:
    """Find the best available model from recommendations"""
    client = OllamaClient()
    if not client.check_ollama_available():
        return None
    
    available_models = client.get_available_models()
    
    # Find the first recommended model that's available
    for model in RECOMMENDED_MODELS:
        for available in available_models:
            if model in available:
                return available
    
    # If no recommended models found, return first available
    return available_models[0] if available_models else None