import csv
import json

from .output import OutputString
from .row import CsvRow
from .tag import Tag



class CsvTable:
	def __init__(self, args, filepath=None):
		self.args = args
		self.filepath = filepath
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

		if self.args.clean:
			self.rows = [r for r in self.rows if r]

		if self.args.limit:
			self.rows = self.rows[:self.args.limit]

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

	def to_csv(self, padding=None):
		if padding is None:
			padding = self.args.padding

		self.out.clear()
		for row in self.rows:
			self.out(row.to_csv(padding=padding))
		return self.out

	def to_json(self, padding=None):
		if padding is None:
			padding = self.args.padding

		indent = "\t" if padding else None
		self.out.clear()
		self.out(json.dumps(self.to_dict(), indent=indent))
		return self.out

	def to_markdown(self, padding=None):
		if padding is None:
			padding = self.args.padding

		self.out.clear()
		for row in self.rows:
			self.out(row.to_markdown(padding=padding))
		return self.out


	def to_html_tag(self):
		table_tag = Tag("table")
		thead = table_tag.create("thead")
		thead += self.header.to_html_tag(tag="th")

		tbody = table_tag.create("tbody")
		for row in self:
			tbody += row.to_html_tag()
		return table_tag

	def to_html(self, padding=None):
		if padding is None:
			padding = self.args.padding

		table_tag = self.to_html_tag()
		self.out(table_tag.to_string(padding=padding))
		return self.out


	def to_xml_tag(self):
		table_tag = Tag("data")
		for row in self:
			table_tag += row.to_xml_tag()
		return table_tag

	def to_xml(self, padding=None):
		if padding is None:
			padding = self.args.padding

		table_tag = self.to_xml_tag()
		self.out(table_tag.to_string(padding=padding))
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


