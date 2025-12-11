


class CsvRow:
	def __init__(self, cols, table):
		self.cols = [c.strip() for c in cols]
		self.table = table

	def __repr__(self):
		return str(self.cols)


