"""
Leadership Quote Generator with AI-powered personalization
"""

import openai
import random
from config import Config

class LeadershipQuoteGenerator:
    def __init__(self):
        self.api_key = Config.OPENAI_API_KEY
        
        # Fallback quotes for variety when AI fails
        self.fallback_quotes = [
            "🌟 'The greatest leader is not necessarily the one who does the greatest things. He is the one that gets the people to do the greatest things.' - Ronald Reagan\n\n💡 Leadership Tip: Focus on empowering others to achieve their potential.",
            "🌟 'A leader is one who knows the way, goes the way, and shows the way.' - John C. Maxwell\n\n💡 Leadership Tip: Lead by example and guide others through your actions.",
            "🌟 'The function of leadership is to produce more leaders, not more followers.' - Ralph Nader\n\n💡 Leadership Tip: Develop others to become leaders themselves.",
            "🌟 'Leadership is not about being in charge. It's about taking care of those in your charge.' - Simon Sinek\n\n💡 Leadership Tip: True leadership is service to others.",
            "🌟 'The best leaders are those most interested in surrounding themselves with assistants and associates smarter than they are.' - John C. Maxwell\n\n💡 Leadership Tip: Build a team of people who complement your strengths.",
            "🌟 'Innovation distinguishes between a leader and a follower.' - Steve Jobs\n\n💡 Leadership Tip: Embrace change and encourage creative thinking.",
            "🌟 'The greatest test of courage on earth is to bear defeat without losing heart.' - Robert Green Ingersoll\n\n💡 Leadership Tip: Resilience in the face of challenges defines great leaders.",
            "🌟 'A good leader takes a little more than his share of the blame, a little less than his share of the credit.' - Arnold H. Glasow\n\n💡 Leadership Tip: Take responsibility for failures and share credit for successes."
        ]
    
    def generate_personalized_quote(self):
        """Generate a personalized leadership quote using AI"""
        try:
            # Use OpenAI API v1.3.0 with proper initialization
            import os
            
            # Temporarily clear any proxy environment variables that might interfere
            proxy_vars = ['HTTP_PROXY', 'HTTPS_PROXY', 'ALL_PROXY', 'http_proxy', 'https_proxy', 'all_proxy']
            original_proxies = {}
            for var in proxy_vars:
                if var in os.environ:
                    original_proxies[var] = os.environ[var]
                    del os.environ[var]
            
            try:
                # Initialize OpenAI client with minimal configuration
                client = openai.OpenAI(api_key=self.api_key)
                
                # Make the API call
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are a leadership coach. Generate inspiring, actionable leadership quotes and advice. Each quote should be unique and different from previous ones."},
                        {"role": "user", "content": "Generate a short, inspiring leadership quote (1-2 sentences) that I can use as daily motivation. Make it practical and actionable. Include the author's name if it's a famous quote, or make it original advice."}
                    ],
                    max_tokens=150,
                    temperature=1.0  # Higher temperature for more variety
                )
                
                quote = response.choices[0].message.content.strip()
                return f"🌟 {quote}\n\n💡 Leadership Tip: Great leaders inspire action through clarity and purpose."
                
            finally:
                # Restore original proxy settings
                for var, value in original_proxies.items():
                    os.environ[var] = value
            
        except Exception as e:
            print(f"⚠️ AI quote generation failed: {e}")
            # Return a random fallback quote for variety
            return random.choice(self.fallback_quotes)