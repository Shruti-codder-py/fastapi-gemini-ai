import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from pymongo import MongoClient
from google import genai
from google.genai import types

# 1. Load your secret .env file safely
load_dotenv()

app = FastAPI()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 2. Connect to local MongoDB Compass
mongo_client = MongoClient("mongodb://localhost:27017/")
db = mongo_client["ai_portfolio_db"]
chat_collection = db["chat_history"]

# 3. Pydantic Input Forms (Defined once cleanly)
class QuestionRequest(BaseModel):
    question: str

class UserForm(BaseModel):
    name: str

class ClientForm(BaseModel):
    name: str
    number: int

# 4. Web Routes
@app.get("/", response_class=HTMLResponse)
def homepage():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <title>AI Developer Dashboard</title>
    </head>
    <body style="font-family: sans-serif; text-align: center; margin-top: 50px; background-color: #f4f6f7;">
        <h1 style="color: #2c3e50;">Welcome to your Live AI Core Interface!</h1>
        <p style="color: #7f8c8d;">Backend Engine Server Status: Active and Secure.</p>
        <hr style="width: 50%; margin: 20px auto;">
        <p>Go to <a href="/test" style="color: #3498db; text-decoration: none; font-weight: bold;">/test</a> to verify the system.</p>
    </body>
    </html>
    """

@app.get("/test")
def test_data():
    return {"status": "FastAPI is working perfectly!"}

@app.get("/ask/{user_prompt}")
def ask_ai(user_prompt: str):
    try:
        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents=user_prompt
        )
        return {"question": user_prompt, "ai_answer": response.text}
    except Exception as e:
        return {"error_details": str(e)}

@app.get("/models")
def list_available_models():
    return [m.name for m in client.models.list()]

@app.post("/ask-coach")
def ask_coach_post(request: QuestionRequest):
    try:
        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents=request.question,
            config=types.GenerateContentConfig(
                system_instruction="You are a friendly senior Python backend interviewer. Answer in 3 short bullet points.",
                temperature=0.3
            )
        )
        return {"question": request.question, "coach_reply": response.text}
    except Exception as e:
        return {"error_details": str(e)}

@app.post("/greet")
def greet_user(user: UserForm):
    return {"status": "Success", "message": "Welcome, " + user.name}

@app.post("/calculate")
def calculate_tax(client_data: ClientForm):
    return {
        "status": "success",
        "message": "welcome, " + client_data.name,
        "tax": "have %, " + str(client_data.number)
    }

@app.post("/save-chat")
def save_chat_to_db(request: QuestionRequest):
    try:
        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents=request.question
        )
        chat_record = {
            "question": request.question,
            "ai_answer": response.text
        }
        chat_collection.insert_one(chat_record)
        return {"status": "Saved to MongoDB!", "question": request.question, "ai_answer": response.text}
    except Exception as e:
        return {"error_details": str(e)}

@app.get("/history")
def get_chat_history():
    saved_chats = list(chat_collection.find({}, {"_id": 0}))
    return {"total_chats": len(saved_chats), "chats": saved_chats}

@app.delete("/history")
def clear_chat_history():
    chat_collection.delete_many({})
    return {"status": "All saved chats deleted from MongoDB!"}
