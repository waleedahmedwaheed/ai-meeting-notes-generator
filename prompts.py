SUMMARY_PROMPT = """
You are a professional meeting assistant.
Summarize the following meeting transcript clearly and concisely.

Transcript:
{text}
"""

ACTION_ITEMS_PROMPT = """
Extract clear action items from the meeting transcript.
Include:
- Task
- Owner (if mentioned)
- Deadline (if mentioned)

Transcript:
{text}
"""
