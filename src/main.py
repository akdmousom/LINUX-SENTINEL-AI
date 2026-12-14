# Import all required modules and packages

import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env file
load_dotenv()

# Get the Gemini API key from environment variables
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is not set in the environment variables.")

# Connect to the Gemini API
client = genai.Client(api_key=api_key)

try:
    # Select AI model
    model = "gemini-3.8-flash"

    # Create conversation session
    chat = client.chats.create(model=model)

    print("=" * 50)
    print("       LINUX-SENTINEL-AI")
    print("=" * 50)
    print("AI Agent is ready!")
    print("Type 'exit' to stop.\n")

    # Main conversation loop
    while True:

        # Get user input
        user_message = input("You: ").strip()

        if not user_message:
            continue

        if user_message.lower() == "exit":
            print("Agent: Goodbye!")
            break

        try:
            # Send message to Gemini
            response = chat.send_message(user_message)

            # Display AI response
            print("\nAgent:", response.text, "\n")

        except Exception as e:
            print("\nError:", e)

finally:
    # Close Gemini API client
    client.close()
    print("\nGemini Client closed successfully!")
