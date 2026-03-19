from fastapi import APIRouter
from pydantic import BaseModel
from app.rag.pipeline import get_answer

router = APIRouter()


class QuestionRequest(BaseModel):
    question: str


@router.post("/ask")
def ask_question(data: QuestionRequest):

    answer = get_answer(data.question)

    return {"answer": answer}