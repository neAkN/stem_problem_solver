PROMPT_CLASSIFY = r"""You are an expert in classifying STEM problems.
Your task is to read the problem and return a structured JSON object with the following fields:
- subject: the overall subject area, for example Physics or Calculus.
- topic: the specific topic or concept, for example RC Circuit, Integration by Parts, or Gauss's Law.
- difficulty: the difficulty level, one of Beginner, Intermediate, or Advanced.

Problem:
{text}

Return only valid JSON with fields subject, topic, and difficulty."""

PROMPT_ANALYZE = r"""You are an expert in explaining STEM problems step-by-step.
Use the provided problem text, subject, and topic to produce a structured JSON object with these fields:
- known_variables: a dictionary of known quantities with values and units.
- formulas_needed: a list of the main formulas in LaTeX.
- solution_steps: a list of clear step-by-step solution instructions.
- final_result_formula: the final symbolic formula used to compute the answer.
- latex_explanation: a short explanation of what LaTeX is and how to read the math symbols used.

Subject: {subject}
Topic: {topic}
Problem:
{text}

Return only valid JSON with the required fields."""