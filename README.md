🎓 University Chatbot

An AI-powered chatbot to enhance university support services by answering student FAQs, detecting sentiment (mood) in messages, and escalating sensitive cases when needed. Built with Flask, Python (spaCy/NLTK), VADER/TextBlob, and SQLite.

📌 What this project does

Provides quick answers to common queries (admissions, fees, timetable, tech issues)

Detects sentiment (positive/neutral/negative) and adapts tone

Escalates to a human or shows wellbeing info if distress is detected

Stores minimal chat logs and feedback (SQLite) for evaluation

Simple web UI with login/register + chat page

🛠 Tech Stack

Backend: Python 3.12, Flask

NLP: spaCy / NLTK (preprocessing), VADER & TextBlob (sentiment)

Storage: SQLite (chatbot.db) and JSON (data/faq.json)

Frontend: HTML templates (Flask templates/)

📂 Project Structure
UniversityChatbot/
│── app.py                  # Flask app (routes: login/register/chat)
│── chatbot_logic.py        # Intent & response selection, context handling
│── sentiment_engine.py     # VADER/TextBlob sentiment helpers
│── database.py             # SQLite init + save_interaction(), etc.
│── data/faq.json           # FAQ knowledge base
│── templates/
│   ├── login.html
│   ├── register.html
│   └── chatbot.html
│── test_db_create.py       # Optional DB setup test
│── .gitignore              # Keeps repo clean (no .venv, __pycache__, DB, etc.)

⚙️ Setup (local)

Clone

git clone https://github.com/subhashbhaaratha/chatbot-project.git
cd chatbot-project


Create & activate venv (macOS/Linux)

python3 -m venv .venv
source .venv/bin/activate


(Windows) .\.venv\Scripts\activate

Install dependencies

pip install flask textblob vaderSentiment spacy nltk


(Optional): download language resources if your code uses them:

python -m textblob.download_corpora
python -m spacy download en_core_web_sm


Run

python app.py


Open http://127.0.0.1:5000/

▶ How to use

Register or log in

Ask questions (e.g., “How do I apply?”, “When are fee deadlines?”)

The bot uses data/faq.json, plus basic intent logic, to reply

Sentiment is detected each turn (VADER/TextBlob); high-negative triggers supportive responses or escalation text

Submit feedback at the end (stored in SQLite)

🔐 Privacy & Ethics (summary)

Stores minimal session data for evaluation (no PII unless explicitly provided)

Local SQLite only; no cloud export by default

Complies with data minimization; see ethics documentation (participant info & consent)

✅ Roadmap

Improve intent detection (ML-based)

Add named-entity extraction for better slot filling

Admin dashboard (analytics, FAQs editor)

Human-in-the-loop escalation workflow

🧑‍🎓 Author

Subhash Bhaaratha — Coventry University
