import os
from openai import OpenAI
from prompts import SUMMARY_PROMPT, ACTION_ITEMS_PROMPT

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_notes(transcript: str):
    summary_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": SUMMARY_PROMPT.format(text=transcript)}],
        temperature=0.3,
    )

    actions_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": ACTION_ITEMS_PROMPT.format(text=transcript)}],
        temperature=0.3,
    )

    return (
        summary_response.choices[0].message.content.strip(),
        actions_response.choices[0].message.content.strip(),
    )

if __name__ == "__main__":
    with open("sample_transcript.txt", "r", encoding="utf-8") as f:
        transcript = f.read()

    summary, actions = generate_notes(transcript)

    print("\n📋 Meeting Summary:\n")
    print(summary)

    print("\n✅ Action Items:\n")
    print(actions)
