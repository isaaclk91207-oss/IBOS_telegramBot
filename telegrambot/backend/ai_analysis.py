import os 
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
def generate_ai_report(responses):
    prompt = f"""
You are a business consultant.

Analyze this business data and generate a diagnosis report.

Business data:
{responses}

Return:

1. Business Health Score (0-100)
2. Top 3 Weaknesses
3. Growth Opportunities
4. Priority Actions
"""

    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a professional business consultant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    return completion.choices[0].message.content