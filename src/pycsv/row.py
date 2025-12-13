from .tag import Tag



class CsvRow:
	def __init__(self, cols, table):
		self.cols = [c.strip() for c in cols]
		self.table = table

	def index(self, stuff):
		return self.cols.index(stuff)

	def to_csv(self, pretty=False):
		if pretty:
			return ", ".join([col.rjust(w) for col, w in zip(self.cols, self.table.widths)])
		else:
			return ",".join(self.cols)

	def to_dict(self):
		args = self.table.args
		jo = {}
		for header, col in zip(self.table.header, self.cols):
			if args.bool and header in args.bool:
				jo[header] = bool(col)
			elif args.int and header in args.int:
				jo[header] = int(col)
			elif args.float and header in args.float:
				jo[header] = float(col)
			else:
				jo[header] = col
		return jo

	def to_html_tag(self, tag="td"):
		tr = Tag("tr")
		for col in self:
			tr.create(tag, col)
		return tr

	def to_xml_tag(self, tag="row"):
		row_tag = Tag(tag)
		for header, col in zip(self.table.header, self):
			row_tag.create(header, col)
		return row_tag

	def to_markdown(self, pretty=False):
		if pretty:
			middle = " | ".join([col.rjust(w) for col, w in zip(self.cols, self.table.widths)])
		else:
			middle = " | ".join(self.cols)
		return f"| {middle} |"

	def __getitem__(self, i: int):
		return self.cols[i]

	def __setitem__(self, i: int, value):
		self.cols[i] = value

	def __iter__(self):
		for col in self.cols:
			yield col

	def __bool__(self):
		return True if self.cols else False

	def __len__(self):
		return len(self.cols)

	def __repr__(self):
		return str(self.cols)


