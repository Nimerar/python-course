
from text_tools import count_words, count_word
with open("message.txt", encoding="utf-8") as f:
    content=f.read()
counts=count_words(content)
words=count_word(counts)
print(words)
