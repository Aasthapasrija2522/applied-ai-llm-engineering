import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Retrieve API key and model name
api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv("GEMINI_MODEL")

if not api_key or not model_name:
    raise ValueError("API key or model name is missing")

# Create Gemini client
client = genai.Client(api_key=api_key)


def generate_response(prompt):

    response = client.models.generate_content(
        model=model_name,
        contents=prompt
    )

    return response.text



if __name__ == "__main__":

    from prompts import generate_prompt

    question = "What is JWT authentication?"
    technique = "Role-based"

    prompt = generate_prompt(question, technique)

    print("Generated Prompt:")
    print(prompt)

    response = generate_response(prompt)

    print("\nGemini Response:")
    print(response)