from .output import OutputString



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

	def to_string(self, indent="\t", level=0, padding=False):
		if padding:
			prefix = indent * level
			out = OutputString()

			if self.children:
				out(f"{prefix}<{self.name}>")
				for ch in self.children:
					out(ch.to_string(indent=indent, level=level+1, padding=padding))
				out(f"{prefix}</{self.name}>")
			else:
				out(f"{prefix}<{self.name}>{self.content}</{self.name}>")
			return str(out)
		else:
			return str(self)

	def __str__(self):
		if self.children:
			return f"<{self.name}>{''.join(str(c) for c in self)}</{self.name}>"
		else:
			return f"<{self.name}>{self.content}</{self.name}>"


