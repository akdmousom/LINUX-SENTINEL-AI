
# Import required modules and packages

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import get_ram_usage

# Load environment variables
load_dotenv()

# Get Gemini API Key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is not set!")

# Connect to Gemini
client = genai.Client(api_key=api_key)

try:
    # Select AI model
    model = "gemini-3.8-flash"

    # Register Python tools with Gemini
    chat = client.chats.create(
        model=model,
        config=types.GenerateContentConfig(
            tools=[get_ram_usage],
            system_instruction="""
            You are LINUX-SENTINEL-AI, a Linux system monitoring assistant.

            You have access to a Python tool named get_ram_usage.

            When the user asks about:
            - RAM usage
            - Total system memory
            - Available memory
            - Memory utilization percentage

            You MUST use the get_ram_usage tool to retrieve
            actual system memory information.

            Never invent system memory statistics.
            Explain the results clearly.
            """
        )
    )

    print("=" * 50)
    print("       LINUX-SENTINEL-AI")
    print("=" * 50)
    print("AI Agent is ready!")
    print("Available Tool: RAM Monitoring")
    print("Type 'exit' to stop.\n")

    # Main conversation loop
    while True:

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
    # Close Gemini client
    client.close()
    print("\nGemini Client closed successfully!")
