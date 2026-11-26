class TextStats:
    def __init__(self, text):
        self.text = text
        self.words = text.split()
        self.word_count = len(self.words)

a = TextStats("мама мыла раму")
b = TextStats("кот спит")
c = TextStats("")

print(a.words)
print(b.word_count)
print(c.word_count)
