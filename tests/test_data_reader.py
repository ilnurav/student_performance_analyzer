import pytest
import tempfile
import os
from analyzer.data_reader import read_csv_files

@pytest.fixture
def sample_csv_files():
    """Создает временные CSV-файлы для тестирования в кодировке utf-8."""
    content1 = """student_name,subject,teacher_name,date,grade
Семенова Елена,Английский язык,Ковалева Анна,2023-10-10,5
Титов Владислав,География,Орлов Сергей,2023-10-12,4
"""

    content2 = """student_name,subject,teacher_name,date,grade
Власова Алина,Биология,Ткаченко Наталья,2023-10-15,5
Семенова Елена,Математика,Петров Иван,2023-10-18,4
"""

    # Создаем временные файлы в бинарном режиме
    with tempfile.NamedTemporaryFile(mode='wb', delete=False, suffix='.csv') as f1:
        f1.write(content1.encode('utf-8'))
        temp_file1 = f1.name

    with tempfile.NamedTemporaryFile(mode='wb', delete=False, suffix='.csv') as f2:
        f2.write(content2.encode('utf-8'))
        temp_file2 = f2.name

    yield [temp_file1, temp_file2]

    os.unlink(temp_file1)
    os.unlink(temp_file2)

def test_read_csv_files(sample_csv_files):
    """Тестирует чтение и объединение данных из нескольких CSV-файлов."""
    file_paths = sample_csv_files
    data = read_csv_files(file_paths)

    expected_data = [
        {'student_name': 'Семенова Елена', 'subject': 'Английский язык', 'teacher_name': 'Ковалева Анна', 'date': '2023-10-10', 'grade': 5},
        {'student_name': 'Титов Владислав', 'subject': 'География', 'teacher_name': 'Орлов Сергей', 'date': '2023-10-12', 'grade': 4},
        {'student_name': 'Власова Алина', 'subject': 'Биология', 'teacher_name': 'Ткаченко Наталья', 'date': '2023-10-15', 'grade': 5},
        {'student_name': 'Семенова Елена', 'subject': 'Математика', 'teacher_name': 'Петров Иван', 'date': '2023-10-18', 'grade': 4}
    ]

    assert data == expected_data

def test_read_csv_files_single():
    """Тестирует чтение из одного CSV-файла."""
    content = """student_name,subject,teacher_name,date,grade
Иванов Иван,Физика,Смирнова Ольга,2023-09-01,3
"""
    # Создаем временный файл в бинарном режиме
    with tempfile.NamedTemporaryFile(mode='wb', delete=False, suffix='.csv') as f:
        f.write(content.encode('utf-8'))
        temp_file = f.name

    try:
        data = read_csv_files([temp_file])
        expected_data = [
            {'student_name': 'Иванов Иван', 'subject': 'Физика', 'teacher_name': 'Смирнова Ольга', 'date': '2023-09-01', 'grade': 3}
        ]
        assert data == expected_data
    finally:
        os.unlink(temp_file)

def test_read_csv_files_empty():
    """Тестирует чтение из пустого CSV-файла."""
    content = "student_name,subject,teacher_name,date,grade\n"
    # Создаем временный файл в бинарном режиме
    with tempfile.NamedTemporaryFile(mode='wb', delete=False, suffix='.csv') as f:
        f.write(content.encode('utf-8'))
        temp_file = f.name

    try:
        data = read_csv_files([temp_file])
        expected_data = []
        assert data == expected_data
    finally:
        os.unlink(temp_file)
