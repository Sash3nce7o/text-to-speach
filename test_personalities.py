#!/usr/bin/env python3
"""
Test script to demonstrate AI personality system
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from personalities import get_personality, list_personalities, get_personality_menu

def test_personalities():
    """Test all personality configurations"""
    print("=== AI Personality System Test ===\n")
    
    print("Available Personalities:")
    for personality_name in list_personalities():
        personality = get_personality(personality_name)
        print(f"\n🎭 {personality_name.upper()}: {personality['name']}")
        print(f"📝 System Prompt: {personality['system_prompt'][:100]}...")
        print(f"💬 Example Responses:")
        for i, response in enumerate(personality['example_responses'][:2], 1):
            print(f"   {i}. {response}")
    
    print("\n" + "="*60)
    print("🎯 How to Use Personalities:")
    print("1. Run the voice assistant: ./venv/bin/python combined_app.py")
    print("2. Select '5. Personality Settings' from the main menu")
    print("3. Choose your preferred personality")
    print("4. Start Chat Mode to experience the personality!")
    
    print("\n🧠 Personality Effects:")
    print("✅ Changes how the AI responds to you")
    print("✅ Affects conversation style and tone")
    print("✅ Works with both Ollama and fallback responses")
    print("✅ Can be changed anytime")
    
    print("\n🎪 Personality Examples:")
    print("• Friendly: Warm, casual, like talking to a friend")
    print("• Professional: Polite, efficient, like an executive assistant")
    print("• Enthusiastic: High-energy, motivational, like a cheerleader")
    print("• Wise: Calm, thoughtful, like a gentle mentor")
    print("• Playful: Fun, humorous, like a witty friend")
    print("• Technical: Precise, educational, like an expert")
    print("• Minimal: Direct, concise, like an efficient tool")
    
    print("\n" + "="*60)
    print("🚀 Try it out! Each personality creates a unique conversation experience!")

if __name__ == "__main__":
    test_personalities()