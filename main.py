import argparse
import sys
from analyzer.data_reader import read_csv_files
from analyzer.report_generator import ReportGenerator
from analyzer.reports.student_performance_report import StudentPerformanceReport

def main():
    parser = argparse.ArgumentParser(description="Анализ успеваемости студентов")
    parser.add_argument('--files', nargs='+', required=True, help='Пути к CSV-файлам с данными')
    parser.add_argument('--report', required=True, help='Название отчета (например, student-performance)')

    args = parser.parse_args()

    try:
        # 1. Прочитать данные из файлов
        all_data = read_csv_files(args.files)

        # 2. Создать генератор отчетов
        generator = ReportGenerator(all_data)

        # 3. Сгенерировать и вывести отчет
        if args.report == 'student-performance':
            report = StudentPerformanceReport()
            generator.generate_report(report)
        else:
            print(f"Отчет '{args.report}' не поддерживается.", file=sys.stderr)
            sys.exit(1)

    except FileNotFoundError as e:
        print(f"Ошибка: Файл не найден - {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Произошла ошибка: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()