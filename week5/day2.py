
def clean_text (text,min_len=1):
    text2=[]
    text1=text.lower()
    text1=text1.replace(',','').replace('.','')
    for i in text1.split():
        if len(i)>=min_len:
            text2.append(i)
    return text2

def count_word(counts):
    count=sorted (counts, key= lambda x: counts[x], reverse=True)
    return count

def count_words(text):
    text=clean_text(text)
    count={}
    for word in text:
        count[word]=count.get(word,0)+1
    return count

with open("message.txt", encoding="utf-8") as f:
    content = f.read()

counts = count_words(content)
words =count_word(counts)

with open("report.txt", "w", encoding="utf-8") as f:
    for word in words:
        f.write(f"{word}: {counts[word]}\n")

with open('report.txt', encoding='utf-8') as f:
    content=f.read()
    print(content)
