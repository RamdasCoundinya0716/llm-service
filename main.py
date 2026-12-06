from pydantic import BaseModel, Field
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message" : "Hello! Getting started with FastAPI, trying to build an LLM Service App"}


@app.get("/health")
async def health():
    return {"status" : "ok"}

class Question(BaseModel):
    question: str = Field(
        description="The question you want answered",
        examples=["What is an API?"],
    )

@app.post("/ask")
async def ask(payload: Question):
    return {"answer": "an api is a way two programs share data", "your question": payload.question}