# analyzer/data_reader.py
import csv
from typing import List, Dict, Any

def read_csv_files(file_paths: List[str]) -> List[Dict[str, Any]]:
    """
    Читает данные из нескольких CSV-файлов и объединяет их в один список словарей.
    Предполагается, что все файлы имеют одинаковую структуру.
    Пытается открыть файлы в кодировке utf-8, а затем в системной кодировке.
    """
    all_data = []
    import locale
    encodings_to_try = ['utf-8', 'utf-8-sig', locale.getpreferredencoding(), 'cp1251']

    for file_path in file_paths:
        data_read = False
        for encoding in encodings_to_try:
            try:
                with open(file_path, mode='r', encoding=encoding) as csvfile:
                    reader = csv.DictReader(csvfile)
                    # Преобразуем строку оценки в число для последующей обработки
                    for row in reader:
                        # Проверка на валидность данных (предполагается, что данные валидны по условию)
                        row['grade'] = int(row['grade'])
                        all_data.append(row)
                data_read = True
                break # Успешно прочитали, выходим из цикла по кодировкам
            except UnicodeDecodeError:
                continue # Пробуем следующую кодировку
            except Exception as e:
                # Любая другая ошибка при открытии/чтении с этой кодировкой
                print(f"Ошибка при чтении {file_path} с кодировкой {encoding}: {e}")
                continue

        if not data_read:
            # Если ни одна кодировка не сработала
            raise ValueError(f"Не удалось прочитать файл {file_path} ни с одной из предполагаемых кодировок: {encodings_to_try}")

    return all_data