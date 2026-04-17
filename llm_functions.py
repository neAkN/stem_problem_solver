import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langsmith import traceable
from models import ProblemCategory, ProblemAnalysis

load_dotenv()

# Инициализируем Gemini Pro
llm = ChatGoogleGenerativeAI(model="gemini-flash-latest", google_api_key=os.getenv("GOOGLE_API_KEY"))

@traceable(name="classify_problem")
def classify_problem_llm(text: str) -> ProblemCategory:
    from prompts import PROMPT_CLASSIFY
    # Используем .with_structured_output для принудительного формата Pydantic
    structured_llm = llm.with_structured_output(ProblemCategory)
    return structured_llm.invoke(PROMPT_CLASSIFY.format(text=text))

@traceable(name="analyze_problem")
def analyze_problem_llm(text: str, category: ProblemCategory) -> ProblemAnalysis:
    from prompts import PROMPT_ANALYZE
    structured_llm = llm.with_structured_output(ProblemAnalysis)
    return structured_llm.invoke(PROMPT_ANALYZE.format(
        text=text, 
        subject=category.subject, 
        topic=category.topic
    ))