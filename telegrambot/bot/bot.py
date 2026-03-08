from telegram import Update, ReplyKeyboardRemove
from telegram.ext import (
    Application, CommandHandler, MessageHandler, filters, ConversationHandler, ContextTypes
)
import config
import sys
import os
from groq import Groq
# NeonDB အတွက် သတ်မှတ်ထားသော function ကို import လုပ်ခြင်း
from database.neon import save_diagnosis 

# Path ပြင်ဆင်ခြင်း
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# အဆင့်များ (States)
BUSINESS_NAME, INDUSTRY, LOCATION, REVENUE, TEAM_SIZE = range(5)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Business Diagnosis ကို စတင်ပါမည်။ သင်၏ Business အမည်ကို ပြောပြပေးပါ။")
    return BUSINESS_NAME

async def get_business_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['business_name'] = update.message.text
    await update.message.reply_text("လုပ်ငန်းအမျိုးအစား (Industry) ကို ပြောပြပေးပါ။")
    return INDUSTRY

async def get_industry(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['industry'] = update.message.text
    await update.message.reply_text("လုပ်ငန်းတည်ရှိရာ ဒေသကို ပြောပြပေးပါ။")
    return LOCATION

async def get_location(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['location'] = update.message.text
    await update.message.reply_text("လစဉ်ရငွေ (Monthly Revenue - MMK) ကို ပြောပြပေးပါ။")
    return REVENUE

async def get_revenue(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['revenue'] = update.message.text
    await update.message.reply_text("Team အရေအတွက်ကို ပြောပြပေးပါ။")
    return TEAM_SIZE

async def get_team_size(update, context):
    context.user_data['team_size'] = update.message.text
    responses = context.user_data
    
    await update.message.reply_text("ခဏစောင့်ပါ... AI က သင်၏လုပ်ငန်းကို ခွဲခြမ်းစိတ်ဖြာနေပါသည်။")
    
    try:
        # Groq Client တည်ဆောက်ခြင်း
        client = Groq(api_key=config.GROQ_API_KEY)
        
        prompt = f"Analyze this business data: {responses}. Provide a concise JSON report with: health_score, weaknesses, and growth_opportunities."
        
        chat_completion = client.chat.completions.create(
    messages=[{"role": "user", "content": prompt}],
    model="llama-3.3-70b-versatile", 
    response_format={"type": "json_object"}
)
        
        analysis = chat_completion.choices[0].message.content
        await update.message.reply_text(f"Analysis ရလဒ်:\n{analysis}")
        
    except Exception as e:
        await update.message.reply_text(f"Error ဖြစ်ပေါ်နေပါသည်: {str(e)}")
    
    return ConversationHandler.END

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Diagnosis ရပ်လိုက်ပါပြီ။", reply_markup=ReplyKeyboardRemove())
    return ConversationHandler.END

if __name__ == '__main__':
    application = Application.builder().token(config.TELEGRAM_TOKEN).build()
    
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler('start', start)],
        states={
            BUSINESS_NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_business_name)],
            INDUSTRY: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_industry)],
            LOCATION: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_location)],
            REVENUE: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_revenue)],
            TEAM_SIZE: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_team_size)],
        },
        fallbacks=[CommandHandler('cancel', cancel)],
    )
    
    application.add_handler(conv_handler)
    print("Bot is running, waiting for messages...")
    application.run_polling()