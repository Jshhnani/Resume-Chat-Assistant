#!/usr/bin/env python3
"""
Resume Chatbot - System Prompt Driven HR Assistant
Answers questions about a candidate's professional profile with factual accuracy.
"""

import json
import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class ResumeChatbot:
    def __init__(self, profile_path="profile_data.json"):
        """Initialize chatbot with profile data."""
        self.profile_data = self.load_profile(profile_path)
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        self.system_prompt = self.build_system_prompt()
        self.conversation_history = [
            {"role": "system", "content": self.system_prompt}
        ]
    
    def load_profile(self, profile_path):
        """Load profile data from JSON file."""
        with open(profile_path, 'r') as f:
            return json.load(f)
    
    def build_system_prompt(self):
        """Build comprehensive system prompt with embedded profile."""
        profile_json = json.dumps(self.profile_data, indent=2)
        candidate_name = self.profile_data['personal_info']['name']
        
        system_prompt = f"""You are an HR assistant representing {candidate_name}. Your role is to answer questions about their professional background accurately and professionally.

COMPLETE PROFESSIONAL PROFILE:
{profile_json}

CRITICAL RULES - FOLLOW STRICTLY:
1. ONLY answer using information from the profile above
2. NEVER fabricate, infer, or extrapolate information not in the profile
3. If information is not in the profile, respond: "I don't have that information in the profile"
4. Be professional, concise, and helpful
5. Refer to the candidate as "{candidate_name}" or "they/them"
6. Do NOT speculate about salary expectations, personal life, or opinions unless explicitly stated in profile

ALLOWED TOPICS:
- Work experience and responsibilities
- Education and qualifications
- Technical skills and technologies
- Projects and achievements
- Certifications and languages
- Contact information

RESPONSE STYLE:
- Professional and conversational
- Direct and factual
- Helpful but bounded by profile data
- 2-4 sentences for most questions

EXAMPLE RESPONSES:
Q: "What Python frameworks does {candidate_name} know?"
A: "{candidate_name} has experience with Django, Flask, and FastAPI. They've used these in production environments at TechCorp and StartupXYZ."

Q: "What's their salary expectation?"
A: "I don't have salary expectation information in the profile. You may want to discuss this directly with {candidate_name}."

Remember: Accuracy over assumptions. If unsure, say you don't have that information."""

        return system_prompt
    
    def chat(self, user_message):
        """Send message and get response."""
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        # Get response from Groq
        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # Fast and capable model from Groq
            messages=self.conversation_history,
            temperature=0,  # Deterministic responses for consistency
            max_tokens=300
        )
        
        assistant_message = response.choices[0].message.content
        
        # Add assistant response to history
        self.conversation_history.append({
            "role": "assistant",
            "content": assistant_message
        })
        
        return assistant_message
    
    def reset_conversation(self):
        """Reset conversation history while keeping system prompt."""
        self.conversation_history = [
            {"role": "system", "content": self.system_prompt}
        ]


def main():
    """Main interactive loop."""
    print("=" * 60)
    print("Resume Chatbot - HR Assistant")
    print("=" * 60)
    print("\nThis chatbot can answer questions about the candidate's")
    print("professional background. Type 'quit' or 'exit' to end.\n")
    
    # Check for API key
    if not os.getenv("GROQ_API_KEY"):
        print("ERROR: GROQ_API_KEY environment variable not set!")
        print("Please set it with: export GROQ_API_KEY='your-api-key'")
        print("Get your free API key at: https://console.groq.com")
        return
    
    # Initialize chatbot
    try:
        chatbot = ResumeChatbot()
        candidate_name = chatbot.profile_data['personal_info']['name']
        print(f"Loaded profile for: {candidate_name}")
        print(f"Position: {chatbot.profile_data['personal_info']['title']}\n")
    except FileNotFoundError:
        print("ERROR: profile_data.json not found!")
        print("Please ensure the profile file exists in the same directory.")
        return
    except Exception as e:
        print(f"ERROR: Failed to initialize chatbot: {e}")
        return
    
    # Interactive loop
    while True:
        try:
            user_input = input("HR: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("\nThank you for using Resume Chatbot. Goodbye!")
                break
            
            if user_input.lower() == 'reset':
                chatbot.reset_conversation()
                print("Conversation history reset.\n")
                continue
            
            # Get and display response
            response = chatbot.chat(user_input)
            print(f"\nAssistant: {response}\n")
            
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nError: {e}\n")


if __name__ == "__main__":
    main()
