import csv

from .table import CsvTable
from .row import CsvRow



class CsvFile:
	def __init__(self, filepath, args):
		self.filepath = filepath
		self.args = args
		self.table = CsvTable()

		with open(self.filepath, newline='', encoding='utf-8') as f:
			reader = csv.reader(f)
			self.table.rows = [CsvRow(row, self.table) for row in reader]

	def log(self):
		print(f"Path: {self.filepath}")
		for row in self.table.rows:
			print(row)

