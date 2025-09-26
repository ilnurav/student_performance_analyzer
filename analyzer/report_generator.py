from abc import ABC, abstractmethod
from typing import List, Dict, Any
from tabulate import tabulate

class Report(ABC):
    """Абстрактный класс для отчетов."""
    @abstractmethod
    def generate(self, data: List[Dict[str, Any]]) -> str:
        """Генерирует строковое представление отчета."""
        pass

class ReportGenerator:
    """Класс, отвечающий за генерацию отчетов."""
    def __init__(self, data: List[Dict[str, Any]]):
        self._data = data

    def generate_report(self, report: Report):
        """Генерирует и выводит отчет."""
        report_content = report.generate(self._data)
        print(report_content)