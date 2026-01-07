import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rag import answer_question

app = FastAPI()

class Query(BaseModel):
    question: str

@app.post("/ask")
def ask_question(query: Query):
    try:
        return {"answer": answer_question(query.question)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
