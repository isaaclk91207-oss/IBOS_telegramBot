import telegrambot.config as config
import json
import groq

client = groq.groq(api_key=config.GROQ_API_KEY)

async def generate_ai_report(user_responses: dict, update):
    # မေးခွန်း ၂၄ ခု၏ အဖြေများကို Prompt အနေဖြင့် ပေးပို့ခြင်း
    prompt = f"User responses: {json.dumps(user_responses)}"
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "system", "content": "You are a business analysis assistant."},
                  {"role": "user", "content": prompt}]
    )
    analysis = response.choices[0].message.content
    report = json.loads(analysis)
    message = f"🚀 *Business Diagnosis Report*\n\n"
    message += f"📊 *Health Score:* {report['health_score']}\n\n"
    message += "⚠️ *Weaknesses:*\n" + "\n".join([f"- {w}" for w in report['weaknesses']]) + "\n\n"
    message += "✅ *30-Day Action Plan:*\n" + "\n".join([f"1. {step}" for step in report['action_plan']])
    await update.message.reply_text(message, parse_mode="Markdown")
    return analysis