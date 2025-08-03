# 📱 Luxe Event Management AI Assistant

An **AI-powered Event Management Assistant** that uses **RAG (Retrieval-Augmented Generation)** to answer customer queries about event services.  
The bot connects with **WhatsApp** via **Twilio** so customers can simply send a message and get instant AI responses based on your event details.

---

## 🚀 Features
- **RAG-based AI**: Retrieves answers from your event service documents.
- **PDF Knowledge Base**: Uses `Elite Luxe Events.pdf` as a knowledge source.
- **FAISS Vector DB**: Stores document embeddings for fast semantic search.
- **WhatsApp Integration**: Responds to customer queries via Twilio WhatsApp API.
- **LangChain + OpenAI**: Uses OpenAI for embeddings and response generation.

---

## 🛠 Tech Stack
- **FastAPI** → Backend API for handling WhatsApp webhook
- **Twilio** → WhatsApp message sending/receiving
- **LangChain** → RAG implementation
- **FAISS** → Vector database for semantic search
- **OpenAI** → Embeddings & LLM-based answers
- **Python-dotenv** → Environment variable management

---

## 📦 Setup
1. **Clone & Install**
```bash
git clone https://github.com/yourusername/luxe-event-assistant.git
cd luxe-event-assistant
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt

.env
OPENAI_API_KEY=your_openai_api_key
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_token


Place your Elite Luxe Events.pdf in data/
python preprocess.py

Run Server
uvicorn app:app --reload --port 8000


Connect Twilio
Set webhook in Twilio to: https://your-server-url.com/whatsapp

Send WhatsApp messages to your Twilio number.
🧠 Example
You: "Do you offer wedding catering?"
Bot: "Yes! We offer vegetarian, non-vegetarian, and vegan catering for weddings, parties, and corporate events."