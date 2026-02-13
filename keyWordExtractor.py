import os
import tkinter as tk
from tkinter import filedialog
from openai import OpenAI

# ---------------- Load OpenAI Key from File ----------------
key_file = "D:\\personal\\openAi\\Resources\\DevelopmentKey.txt"  # Path to your key file
if not os.path.exists(key_file):
    raise FileNotFoundError(f"API key file not found: {key_file}")

with open(key_file, "r") as f:
    api_key = f.read().strip()

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY") or api_key
)


def select_text_file():
    root = tk.Tk()
    root.withdraw()  # Hide main window
    file_path = filedialog.askopenfilename(
        title="Select a text file",
        filetypes=[("Text Files", "*.txt")]
    )
    return file_path

def extract_keywords(text, num_keywords=10):
    prompt = f"""
Extract {num_keywords} important  maximum of 10 keywords from the text below.
Return ONLY a comma-separated list.
No explanations.

TEXT:
{text}
"""

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You extract high-quality keywords."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content

def main():
    file_path = select_text_file()

    if not file_path:
        print("❌ No file selected.")
        return

    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    print("\n⏳ Extracting keywords using OpenAI...\n")

    keywords = extract_keywords(text, num_keywords=15)

    print("🔑 Extracted Keywords:\n")
    for i, word in enumerate(keywords.split(","), start=1):
        print(f"{i}. {word.strip()}")

if __name__ == "__main__":
    main()
