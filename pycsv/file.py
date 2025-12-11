from .table import CsvTable



class CsvFile:
	def __init__(self, filepath, args):
		self.filepath = filepath
		self.args = args
		self.table = CsvTable()

	def log(self):
		print(f"Path: {self.filepath}")


