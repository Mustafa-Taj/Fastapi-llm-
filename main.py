import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel

# 2. FastAPI app create karein
app = FastAPI()

# 0. .env file ko load karein
load_dotenv()

# 1. Yahan apni asli OpenAI API Key daalein

# os.environ["GROQ_API_KEY"]
# # 2. LLM Model initialize karein
# llm = ChatGroq(model="llama-3.3-70b-versatile")

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)


# 4. Request body define karein
class Question(BaseModel):
    question: str

# 5. Home Route
@app.get("/")
def home():
    return {"message": "Groq LLM API is Running"}

# 6. Ask Route
@app.post("/ask")
def ask_llm(data: Question):
    response = llm.invoke(data.question)

    return {
        "question": data.question,
        "answer": response.content
    }

















#====================This is Try Session Code here==================    

# 3. Model ko call karein
######question ="Sindh ka capital kya hai?"

######response = llm.invoke(question)

# 4. Jawab print karein
####print("Jawab:")
####print(response.content)



