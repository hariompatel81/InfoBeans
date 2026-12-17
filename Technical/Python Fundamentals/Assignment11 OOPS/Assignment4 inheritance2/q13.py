'''
13. File Export System
Problem Statement

Application exports files in multiple formats.

Create:

abstract class Exporter

Child:

PDFExporter
ExcelExporter
CSVExporter
'''
from abc import ABC, abstractmethod

class Exporter(ABC):
  @abstractmethod
  def export(self):
    pass

class PDFExporter(Exporter):
  def export(self):
    print("PDF export...")

class ExcelExporter(Exporter):
  def export(self):
    print("Excel export...")

class CSVExporter(Exporter):
  def export(self):
    print("CSV export...")

pdf = PDFExporter()
pdf.export()

excel = ExcelExporter()
excel.export()

csv = CSVExporter()
csv.export()
