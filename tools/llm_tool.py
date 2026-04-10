from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

# Get API key
api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)


def call_llm(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a senior software debugging expert."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content