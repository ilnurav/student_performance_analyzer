from analyzer.report_generator import Report
from typing import List, Dict, Any
from collections import defaultdict
from tabulate import tabulate

class StudentPerformanceReport(Report):
    """Отчет об успеваемости студентов."""
    def generate(self, data: List[Dict[str, Any]]) -> str:
        """Вычисляет среднюю оценку для каждого студента и возвращает отсортированную таблицу."""
        student_grades = defaultdict(list)

        for row in data:
            student_name = row['student_name']
            grade = row['grade']
            student_grades[student_name].append(grade)

        # Вычисляем среднюю оценку
        report_data = []
        for name, grades in student_grades.items():
            avg_grade = sum(grades) / len(grades)
            report_data.append({'Student': name, 'Average Grade': round(avg_grade, 2)})

        # Сортируем по средней оценке (по убыванию)
        sorted_report_data = sorted(report_data, key=lambda x: x['Average Grade'], reverse=True)

        # Используем tabulate для форматирования таблицы
        # Определяем заголовки
        headers = ["Student", "Average Grade"]
        # Подготовим строки для tabulate
        rows = [[row['Student'], row['Average Grade']] for row in sorted_report_data]
        return tabulate(rows, headers=headers, tablefmt="grid") # <-- Теперь tabulate определена
