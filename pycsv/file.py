import json

from .table import CsvTable



class CsvFile:
	def __init__(self, filepath, args):
		self.filepath = filepath
		self.args = args
		self.table = CsvTable()
		self.table.from_csv_file(self.filepath)

	def log(self):
		print(f"Path: {self.filepath}")
		for row in self.table.rows:
			print(row)

	def output_csv(self, padding=False):
		for row in self.table.rows:
			print(row.to_csv(padding=True))

	def output_json(self):
		print(json.dumps(self.table.to_dict()))

