#!/usr/bin/env python3
"""
Minimal OpenAI API Console Chat
Created by Sergie Code
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

class OpenAIChat:
    def __init__(self):
        # Get API key
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            print("❌ Error: OPENAI_API_KEY not found in .env file")
            exit(1)
        
        # Configure and initialize
        self.client = OpenAI(api_key=api_key)
        self.conversation_history = []
        print("🤖 OpenAI Chat ready!")
    
    def send_message(self, message):
        try:
            # Add user message to conversation history
            self.conversation_history.append({"role": "user", "content": message})
            
            # Make API call
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=self.conversation_history,
                max_tokens=1000,
                temperature=0.7
            )
            
            # Get the assistant's response
            assistant_response = response.choices[0].message.content
            
            # Add assistant response to conversation history
            self.conversation_history.append({"role": "assistant", "content": assistant_response})
            
            return assistant_response
        except Exception as e:
            if "rate_limit" in str(e).lower():
                return "⏳ Rate limit exceeded. Please wait and try again."
            return f"❌ Error: {str(e)}"
    
    def run(self):
        print("� Start chatting! Type 'quit' to exit.\n")
        
        while True:
            try:
                user_input = input("👤 You: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("👋 Goodbye!")
                    break
                
                if not user_input:
                    continue
                
                print("🤖 OpenAI:", self.send_message(user_input))
                print()
                
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break

if __name__ == "__main__":
    bot = OpenAIChat()
    bot.run()
