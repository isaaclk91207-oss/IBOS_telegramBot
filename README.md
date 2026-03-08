# Business Diagnosis Telegram Bot 🤖

A Telegram bot that helps analyze businesses using AI. Users can interact with the bot to get a comprehensive business diagnosis report including health scores, weaknesses analysis, and growth opportunities.

## Features

- **Interactive Telegram Bot**: Conversational interface to collect business data
- **AI-Powered Analysis**: Uses Groq (Llama 3.3) and OpenAI (GPT-4) for intelligent analysis
- **REST API**: FastAPI backend for diagnosis submission and data management
- **Database Storage**: NeonDB (PostgreSQL) for persistent data storage
- **Multi-step Conversation**: Collects business name, industry, location, revenue, and team size

## Tech Stack

| Component | Technology |
|-----------|------------|
| Bot Framework | python-telegram-bot 20.7 |
| Backend | FastAPI |
| Database | NeonDB (PostgreSQL) |
| AI | Groq (Llama 3.3), OpenAI (GPT-4) |
| Server | Uvicorn |

## Project Structure

```
TelegramBot/
├── requirements.txt           # Python dependencies
├── telegrambot/
│   ├── config.py              # Configuration and environment variables
│   ├── .env                   # Environment variables (not tracked)
│   ├── bot/
│   │   ├── __init__.py
│   │   └── bot.py             # Telegram bot handlers
│   ├── backend/
│   │   ├── __init__.py
│   │   ├── main.py            # FastAPI server
│   │   ├── ai_analysis.py     # OpenAI integration
│   │   └── diagnosis_engine.py # Groq AI integration
│   └── database/
│       ├── __init__.py
│       └── neon.py            # NeonDB database connection
```

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd TelegramBot
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the `telegrambot/` directory with the following variables:

```env
# Telegram Bot Token
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here

# AI API Keys
GROQ_AI_API_KEY=your_groq_api_key_here
OPENAI_API_KEY=your_openai_api_key_here

# Database Connection
DATABASE_URL=postgresql://user:password@host.neon.tech/dbname?sslmode=require
```

## Usage

### Running the Telegram Bot

```bash
cd telegrambot
python -m bot.bot
```

### Running the FastAPI Server

```bash
cd telegrambot
python -m backend.main
```

The API will be available at `http://localhost:8000`

### API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/diagnosis/submit` | Submit business diagnosis |

#### Example Request

```bash
curl -X POST http://localhost:8000/diagnosis/submit \
  -H "Content-Type: application/json" \
  -d '{
    "telegram_id": 123456789,
    "responses": {
      "business_name": "My Business",
      "industry": "Retail",
      "location": "Yangon",
      "revenue": "5000000",
      "team_size": "10"
    }
  }'
```

## Bot Commands

| Command | Description |
|---------|-------------|
| `/start` | Start the business diagnosis conversation |
| `/cancel` | Cancel the current conversation |

## Bot Conversation Flow

1. **Start** → Bot greets and asks for business name
2. **Industry** → Asks for industry type
3. **Location** → Asks for business location
4. **Revenue** → Asks for monthly revenue (MMK)
5. **Team Size** → Asks for team member count
6. **Analysis** → AI generates and returns diagnosis report

## Sample Diagnosis Report

```json
{
  "health_score": 75,
  "weaknesses": [
    "Limited online presence",
    "High operational costs",
    "Lack of market diversification"
  ],
  "growth_opportunities": [
    "E-commerce expansion",
    "Digital marketing adoption",
    "Strategic partnerships"
  ],
  "action_plan": [
    "Create a business website",
    "Implement social media marketing",
    "Analyze competitor pricing"
  ]
}
```

## Database Schema

```sql
CREATE TABLE diagnoses (
    id SERIAL PRIMARY KEY,
    telegram_id INTEGER NOT NULL,
    responses JSONB NOT NULL,
    analysis JSONB,
    status VARCHAR(50) DEFAULT 'PENDING',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Requirements

- Python 3.10+
- Telegram Bot Token
- Groq API Key
- OpenAI API Key
- NeonDB Database URL

## License

MIT License

## Author

Your Name - [Your Contact Info]

## Acknowledgments

- [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot)
- [Groq API](https://groq.com/)
- [NeonDB](https://neon.tech/)

