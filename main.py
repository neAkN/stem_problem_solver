import os
import json
from models import PipelineState
from graph import build_graph

def main():
    # 1. Инициализация графа
    app = build_graph()
    
    # 2. Чтение задачи из файла problems.txt
    file_input = "problems.txt"
    
    if not os.path.exists(file_input):
        # Если файла нет, создадим его с примером, чтобы программа не падала
        print(f"Файл {file_input} не найден. Создаю пример...")
        example_text = "A circuit has a resistor R = 100 Ohms and a capacitor C = 220 microFarads connected in series with a 12V DC battery. Find the time constant."
        with open(file_input, "w", encoding="utf-8") as f:
            f.write(example_text)
        problem_text = example_text
    else:
        with open(file_input, "r", encoding="utf-8") as f:
            problem_text = f.read()
    
    if not problem_text.strip():
        print("Файл problems.txt пуст. Напишите в нем задачу!")
        return

    print(f"--- Чтение задачи из {file_input} ---")

    # 3. Запуск ИИ-пайплайна
    initial_state = PipelineState(problem_text=problem_text)
    result = app.invoke(initial_state)

    # 4. Подготовка данных для JSON (превращаем Pydantic модели в словари)
    output_data = {
        "input_problem": problem_text.strip(),
        "classification": result["category"].model_dump() if result["category"] else {},
        "solution_details": result["analysis"].model_dump() if result["analysis"] else {}
    }

    # ... (внутри функции main после result = app.invoke(initial_state))

    # 4. Подготовка данных для JSON
    output_data = {
        "input_problem": problem_text.strip(),
        "classification": result["category"].model_dump() if result["category"] else {},
        "solution_details": result["analysis"].model_dump() if result["analysis"] else {}
    }

    # 5. Сохранение в JSON
    with open("stem_solution.json", "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=4, ensure_ascii=False)

    # 6. Красивый вывод пояснения в консоль
    print("\n" + "="*50)
    print("КАК ЧИТАТЬ ФОРМУЛЫ (Гайд по LaTeX):")
    print(result['analysis'].latex_explanation)
    print("="*50)
        
    # Краткий вывод в консоль для проверки
    print(f"Предмет: {output_data['classification'].get('subject')}")
    print(f"Тема: {output_data['classification'].get('topic')}")
    print(f"Формула ответа: {output_data['solution_details'].get('final_result_formula')}")

if __name__ == "__main__":
    main()