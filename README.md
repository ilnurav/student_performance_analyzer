# Student Performance Analyzer

Этот скрипт анализирует успеваемость студентов на основе данных из CSV-файлов и генерирует отчеты.

## Установка

1.  Клонируйте репозиторий:
    ```bash
    git clone https://github.com/ilnurav/student_performance_analyzer.git
    cd student_performance_analyzer
    ```
2.  Создайте виртуальное окружение (рекомендуется):
    ```bash
    python -m venv venv
    source venv/bin/activate  # На Windows: venv\Scripts\activate
    ```
3.  Установите зависимости:
    ```bash
    pip install -r requirements.txt
    ```

## Пример запуска

```bash
python main.py --files students1.csv students2.csv --report student-performance
