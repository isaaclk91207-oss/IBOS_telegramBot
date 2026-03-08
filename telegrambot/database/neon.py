from sqlalchemy import create_engine, text
import config

# Engine တည်ဆောက်ခြင်း
engine = create_engine(config.DATABASE_URL)

def save_diagnosis(user_id, responses):
    """Database ထဲသို့ Data သိမ်းဆည်းရန် function"""
    # json import လုပ်ရန်မမေ့ပါနှင့်
    import json
    
    with engine.connect() as connection:
        # SQL Query ရေးသားခြင်း
        query = text("""
            INSERT INTO diagnoses (telegram_id, responses) 
            VALUES (:telegram_id, :responses)
        """)
        connection.execute(query, {
            "telegram_id": str(user_id), 
            "responses": json.dumps(responses)
        })
        connection.commit()