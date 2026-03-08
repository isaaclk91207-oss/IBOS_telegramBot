from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
# NeonDB အတွက် database connection ကို import လုပ်ပါ
from database.neon import engine 
from sqlalchemy import text
from backend.ai_analysis import generate_ai_report

app = FastAPI()

class DiagnosisRequest(BaseModel):
    telegram_id: int
    responses: dict 

@app.post("/diagnosis/submit")
def submit_diagnosis(data: DiagnosisRequest):
    try:
        # ၁။ AI Analysis ပြုလုပ်ခြင်း
        ai_report = generate_ai_report(data.responses)
        
        # ၂။ NeonDB (PostgreSQL) သို့ သိမ်းဆည်းခြင်း
        # responses နှင့် ai_report တို့ကို JSON string အဖြစ်ပြောင်းလဲပါ
        responses_json = json.dumps(data.responses)
        analysis_json = json.dumps(ai_report)
        
        with engine.connect() as connection:
            query = text("""
                INSERT INTO diagnoses (telegram_id, responses, analysis, status) 
                VALUES (:telegram_id, :responses, :analysis, 'COMPLETED')
            """)
            connection.execute(query, {
                "telegram_id": data.telegram_id, 
                "responses": responses_json, 
                "analysis": analysis_json
            })
            connection.commit()
            
        return {
            "status": "success",
            "report": ai_report
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)