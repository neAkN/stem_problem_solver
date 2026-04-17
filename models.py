from typing import List, Dict, Optional
from pydantic import BaseModel, Field

# --- Модели для Structured Outputs ---

class ProblemCategory(BaseModel):
    """Классификация задачи"""
    subject: str = Field(description="Предмет: Physics или Calculus")
    topic: str = Field(description="Конкретная тема, например: RC Circuit, Integration by Parts, Gauss's Law")
    difficulty: str = Field(description="Уровень сложности: Beginner, Intermediate, Advanced")

class ProblemAnalysis(BaseModel):
    """Детальный разбор задачи"""
    known_variables: Dict[str, str] = Field(description="Словарь известных величин с их значениями и единицами измерения")
    formulas_needed: List[str] = Field(description="Список основных формул в формате LaTeX")
    solution_steps: List[str] = Field(description="Пошаговый алгоритм решения задачи")
    final_result_formula: str = Field(description="Итоговая формула для нахождения ответа")

class ProblemAnalysis(BaseModel):
    """Детальный разбор задачи"""
    known_variables: Dict[str, str] = Field(description="Словарь известных величин")
    formulas_needed: List[str] = Field(description="Список основных формул в формате LaTeX")
    solution_steps: List[str] = Field(description="Пошаговый алгоритм решения")
    final_result_formula: str = Field(description="Итоговая формула")
    # НОВОЕ ПОЛЕ:
    latex_explanation: str = Field(description="Пояснение того, что такое LaTeX, и расшифровка использованных символов для пользователя")

# --- Состояние Графа ---

class PipelineState(BaseModel):
    """Состояние нашего агента"""
    problem_text: str = ""
    category: Optional[ProblemCategory] = None
    analysis: Optional[ProblemAnalysis] = None
    final_output: str = ""