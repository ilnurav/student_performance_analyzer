import pytest
from analyzer.report_generator import ReportGenerator, Report
from unittest.mock import Mock

class MockReport(Report):
    def generate(self, data):
        return "Mock Report Content"

def test_generate_report():
    """Тестирует вызов метода generate отчета."""
    data = [{"student_name": "Test", "grade": 5}]
    generator = ReportGenerator(data)
    mock_report = MockReport()

    # Перехватываем вывод print
    import io
    from contextlib import redirect_stdout
    f = io.StringIO()
    with redirect_stdout(f):
        generator.generate_report(mock_report)

    output = f.getvalue().strip()
    assert output == "Mock Report Content"