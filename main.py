import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GENAI_API_KEY" ))

MODES = {
    "1": {
        "name":"Bullet summary",
        "instruction": "You are an academic study assistant. Summarize the user's notes into 3-5 clear,concise bullet points. Stick strictly to facts in the notes.",
        "temperature":0.2,
    },
    "2": {
        "name":"Explain like I'm 5 (ELI5)",
        "instruction":"You are a friendly tutor.Explain the user's notes in very simple,everyday language uaing a short real-world analogy. Avoid heavy jargon.",
        "temperature": 0.7,
        },
        "3" :{
            "name":"Quiz me",
            "instruction": "You are an examiner. Based on the user's notes, create 3 short-answer practice questions to tset understanding.List the answers seperately at the bottom.",
            "temperature" : 0.4,
        },
        }
print("===Notes Summarizer ===")
print("Choose a mode:")
for key,mode in MODES.items():
    print(f" {key}. {mode['name']}")

choice = input("Enter 1,2 or 3: ").strip()

if choice not in MODES:
    print("Invalid choice. Defaulting to Bullet summary.")
    choice = "1"

selected_mode = MODES[choice]

print("\nPaste your notes below (you can paste multiple lines).")
print("When finished,type END on a new line and press ENTER :")


lines =[]
while True:
    line = input()
    if line.strip().upper() == "END":
        break
    lines.append(line)

user_notes = "\n".join(lines)

if not user_notes.strip():
    print("No notes entered. Exiting.")
    exit()

print(f"\nGenerating '{selected_mode['name']}'...")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=user_notes,
    config=types.GenerateContentConfig(
        system_instruction = selected_mode["instruction"],
        temperature=selected_mode["temperature"],
    ),   
)
print(f"\n---{selected_mode['name']}---")
print(response.text)
