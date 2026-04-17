from typing import Dict, Any
from langgraph.graph import StateGraph, END
from models import PipelineState
from llm_functions import classify_problem_llm, analyze_problem_llm

# Node 1: Обработка входных данных
def n_ingest_problem(state: PipelineState) -> Dict[str, Any]:
    print("--- [NODE: Ingesting Problem] ---")
    return {"problem_text": state.problem_text.strip()}

# Node 2: Классификация (LLM Call 1)
def n_classify(state: PipelineState) -> Dict[str, Any]:
    print("--- [NODE: Classifying Topic] ---")
    category = classify_problem_llm(state.problem_text)
    return {"category": category}

# Node 3: Решение (LLM Call 2)
def n_analyze(state: PipelineState) -> Dict[str, Any]:
    print("--- [NODE: Analyzing & Solving] ---")
    analysis = analyze_problem_llm(state.problem_text, state.category)
    return {"analysis": analysis}

def build_graph():
    workflow = StateGraph(PipelineState)

    # Добавляем узлы
    workflow.add_node("ingest", n_ingest_problem)
    workflow.add_node("classify", n_classify)
    workflow.add_node("analyze", n_analyze)

    # Устанавливаем связи
    workflow.set_entry_point("ingest")
    workflow.add_edge("ingest", "classify")
    workflow.add_edge("classify", "analyze")
    workflow.add_edge("analyze", END)

    return workflow.compile()