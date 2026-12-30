import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GENAI_API_KEY" ))
print("===Notes Summarizer ===")
user_notes = input("Paste your notes and press Enter:\n> ")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=f"Summarize the following notes into 3 bullet points :\n\n{user_notes}",
)

print("\n--- Summary ---")
print(response.text)