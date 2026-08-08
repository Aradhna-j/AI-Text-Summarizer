import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: GEMINI_API_KEY not found.")
    exit()

# Create Gemini client
client = genai.Client(api_key=api_key)


def summarize_text(text, summary_type):

    prompt = f"""
You are an AI text summarizer.

Summarize the following text according to the requested format.

Summary Type:
{summary_type}

Rules:
1. Keep all important information.
2. Do not add information that is not present in the original text.
3. Remove unnecessary repetition.
4. Use clear and simple language.
5. Preserve the original meaning.
6. Organize the summary properly.

Text:
{text}
"""

    try:

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        return response.text

    except Exception as error:

        return f"Error while generating summary: {error}"


# ---------------- MAIN PROGRAM ----------------

print("=" * 60)
print("AI-POWERED TEXT SUMMARIZER")
print("=" * 60)

print("\nChoose Summary Type:")
print("1. Short Summary")
print("2. Detailed Summary")
print("3. Bullet Point Summary")

choice = input("\nEnter your choice (1/2/3): ").strip()


if choice == "1":

    summary_type = "Short summary in maximum 4 to 5 sentences."

elif choice == "2":

    summary_type = (
        "Detailed structured summary covering all important points."
    )

elif choice == "3":

    summary_type = "Concise bullet-point summary."

else:

    print("\nInvalid choice. Using Short Summary.")

    summary_type = "Short concise summary."


# MULTILINE INPUT

print("\nPaste your complete text below.")
print("You can paste multiple paragraphs.")
print("\nWhen finished, type END on a new line and press Enter.\n")


lines = []

while True:

    line = input()

    if line.strip().upper() == "END":
        break

    lines.append(line)


text = "\n".join(lines).strip()


# VALIDATION

if not text:

    print("\nError: Text cannot be empty.")

else:

    print("\nGenerating summary...\n")

    summary = summarize_text(
        text,
        summary_type
    )

    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)

    print(summary)

    print("=" * 60)