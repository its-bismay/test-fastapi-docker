import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import AsyncOpenAI
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = AsyncOpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")  # Optional for OpenAI
)


class UserQuery(BaseModel):
    query: str

@app.get("/")
async def home():
    return {
        "message": "Server is up and running!"
    }


@app.post("/ask-ai")
async def ask_ai(data: UserQuery):
    try:
        response = await client.chat.completions.create(
            model="north-mini-code:free",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant."
                },
                {
                    "role": "user",
                    "content": data.query
                }
            ],
            temperature=0.7,
        )

        return {
            "success": True,
            "response": response.choices[0].message.content
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )