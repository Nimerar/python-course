from text_tools import count_word, count_words
try:
    with open ('message.txt', encoding='utf-8') as f:
        content=f.read()
        counts=count_words(content)
        words=count_word(counts)
        with open("report.txt", "w", encoding="utf-8") as f:
            for word in words[:5]:
                f.write(f"{word}: {counts[word]}\n")
    print(words[:5])
except FileNotFoundError:
    print('message.txt не найден, sry')
