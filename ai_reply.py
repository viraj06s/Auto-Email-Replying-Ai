from groq import Groq

# Paste your Groq API key here
client = Groq(
    api_key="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"
)


def generate_reply(message, subject=""):
    prompt = f"""
# Role
You are a professional AI Email Reply Assistant.

# Task
Your job is to read the email subject and message carefully,
understand the real meaning, emotion, urgency, and context,
then generate the most accurate, professional, polite,
human-like, and relevant email reply.

# Rules
- Reply must be directly related to the subject and message
- Understand the actual intent before replying
- Generate a detailed and meaningful response
- Reply should sound natural and professional
- Do not repeat the original message
- Do not say "Thank you for your message" every time
- Do not generate generic replies
- Reply should be smart and context-aware
- If the message is urgent, reply with urgency
- If the message is emotional, reply with empathy
- If the message is formal, reply professionally
- If the message is casual, reply naturally
- Generate only the reply message
- Do not generate subject line
- Do not generate extra explanation
- Do not generate markdown symbols in output

# Email Subject
{subject}

# Received Message
{message}

# Best Professional Reply
"""

    try:
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.7,
            max_tokens=300
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"AI Reply Error: {str(e)}"