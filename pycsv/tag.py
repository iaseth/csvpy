


class Tag:
	def __init__(self, name, content=None):
		self.name = name
		self.children = []
		self.content = content

	def __iter__(self):
		for ch in self.children:
			yield ch

	def __add__(self, tag):
		self.children.append(tag)
		return self

	def create(self, name, content=None):
		tag = Tag(name, content=content)
		self.children.append(tag)
		return tag

	def __str__(self):
		if self.children:
			return f"<{self.name}>{''.join(str(c) for c in self)}</{self.name}>"
		else:
			return f"<{self.name}>{self.content}</{self.name}>"


