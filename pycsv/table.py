import csv

from .row import CsvRow



class CsvTable:
	def __init__(self):
		self.rows = []
		self.header = None
		self.widths = []
		self.data = []

	def from_csv_file(self, filepath):
		with open(filepath, newline='', encoding='utf-8') as f:
			reader = csv.reader(f)
			self.rows = [CsvRow(row, self) for row in reader]

		for row in self.rows:
			if row:
				if not self.header:
					self.header = row
				else:
					self.data.append(row)

		self.widths = [
			max(len(row[i]) for row in self.rows if row)
			for i in range(self.n_cols)
		]

	@property
	def n_cols(self):
		return len(self.header)

	def __iter__(self):
		for row in self.data:
			yield row

	def to_dict(self):
		jo = [row.to_dict() for row in self]
		return jo


