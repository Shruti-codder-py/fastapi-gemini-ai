
My FastAPI + Gemini AI & MongoDB Project

I made this backend project to practice building real APIs with Python. It takes a user's question, gets an answer from Google's Gemini AI, and saves the chat in MongoDB so the history stays stored.

What I Used

• Python and FastAPI
• Google Gemini AI (gemini-3.1-flash-lite)
• MongoDB (pymongo)
• Pydantic and python-dotenv (to check inputs and hide my API key)

What It Does

• /ask-coach - Acts like a Python interviewer and answers questions in 3 short points.
• /save-chat - Sends a question to Gemini AI and saves both the question and reply in MongoDB.
• /history - Shows all the old questions and answers saved in the database.

How to Run It

1. Install the libraries: pip install -r requirements.txt
2. Put your own GEMINI_API_KEY inside a .env file.
3. Start the server: python -m uvicorn main:app --reload
4. Open http://localhost:8000/docs in your browser to test it.
