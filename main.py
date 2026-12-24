
import os
from dotenv import load_dotenv
from groq import Groq, APIError

# Load environment variables from .env
load_dotenv()

# Get API key securely
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

# Initialize Groq client
client = Groq(api_key=api_key)

# Choose an available Groq model
MODEL = "openai/gpt-oss-20b"

def ask_ai(prompt):
    """Send a prompt to the AI model and return its response."""
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content

    except APIError as error:
        print(f"Groq API error: {error}")
    except Exception as error:
        print(f"Unexpected error: {error}")

    return None


if __name__ == "__main__":
    print("=" * 45)
    print("       MY FIRST LLM APPLICATION")
    print("=" * 45)

    prompt = input("\nEnter your prompt: ")

    if prompt.strip():
        print("\nAI is thinking...\n")

        answer = ask_ai(prompt)

        if answer:
            print("AI RESPONSE:")
            print("-" * 45)
            print(answer)
            print("-" * 45)
    else:
        print("Please enter a valid prompt.")
