from analyzer.reports.student_performance_report import StudentPerformanceReport

def test_student_performance_report():
    """Тестирует генерацию отчета об успеваемости."""
    data = [
        {'student_name': 'Семенова Елена', 'subject': 'Английский язык', 'teacher_name': 'Ковалева Анна', 'date': '2023-10-10', 'grade': 5},
        {'student_name': 'Титов Владислав', 'subject': 'География', 'teacher_name': 'Орлов Сергей', 'date': '2023-10-12', 'grade': 4},
        {'student_name': 'Власова Алина', 'subject': 'Биология', 'teacher_name': 'Ткаченко Наталья', 'date': '2023-10-15', 'grade': 5},
        {'student_name': 'Семенова Елена', 'subject': 'Математика', 'teacher_name': 'Петров Иван', 'date': '2023-10-18', 'grade': 4}, # Среднее 4.5
        {'student_name': 'Новый Студент', 'subject': 'Химия', 'teacher_name': 'Морозов Алексей', 'date': '2023-10-20', 'grade': 2}, # Среднее 2.0
    ]

    report = StudentPerformanceReport()
    result = report.generate(data)

    assert "Семенова Елена" in result
    assert "Власова Алина" in result
    assert "Титов Владислав" in result
    assert "4.5" in result
    assert "4" in result
    assert "5" in result
    assert "2" in result
    assert "Новый Студент" in result

    lines = result.split('\n')
    student_lines = [line for line in lines if "Власова Алина" in line or "Семенова Елена" in line or "Титов Владислав" in line or "Новый Студент" in line]

    assert result.index("Власова Алина") < result.index("Титов Владислав")
    assert result.index("Власова Алина") < result.index("Семенова Елена") < result.index("Титов Владислав")
    assert result.index("Власова Алина") < result.index("Новый Студент")
    assert result.index("Семенова Елена") < result.index("Новый Студент")
    assert result.index("Титов Владислав") < result.index("Новый Студент")