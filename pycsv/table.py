import csv
import json

from .row import CsvRow
from .output import OutputString



class CsvTable:
	def __init__(self, args, filepath=None):
		self.filepath = filepath
		self.args = args
		self.out = OutputString()

		self.rows = []
		self.header = None
		self.data = []
		self.widths = []

		if self.filepath:
			self.from_csv_file(self.filepath)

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


	def log(self):
		print(f"Path: {self.filepath}")
		for row in self.rows:
			print(row)

	def to_csv(self, padding=False):
		self.out.clear()
		for row in self.rows:
			self.out(row.to_csv(padding=padding))
		return self.out

	def to_html(self, padding=False):
		self.out.clear()
		self.out("<table>")
		self.out(self.header.to_html(tag="th", padding=padding))
		for row in self.data:
			self.out(row.to_html(padding=padding))
		self.out("</table>")
		return self.out

	def to_json(self, padding=False):
		self.out.clear()
		self.out(json.dumps(self.to_dict()))
		return self.out

	def to_markdown(self, padding=False):
		self.out.clear()
		for row in self.rows:
			self.out(row.to_markdown(padding=padding))
		return self.out


	@property
	def n_cols(self):
		return len(self.header)

	def __iter__(self):
		for row in self.data:
			yield row

	def to_dict(self):
		jo = [row.to_dict() for row in self]
		return jo


