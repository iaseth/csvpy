


class OutputString:
	def __init__(self):
		self.text = ""

	@property
	def filetext(self):
		return self.text + "\n"

	def clear(self):
		self.text = ""

	def log(self):
		print(self.text)

	def write_to_file(self, filepath: str):
		with open(filepath, "w") as f:
			f.write(self.filetext)

	def append_to_file(self, filepath: str):
		with open(filepath, "a") as f:
			f.write(self.filetext)

	def __call__(self, more_text):
		if self.text:
			self.text += "\n" + more_text
		else:
			self.text = more_text

	def __str__(self):
		return self.text


