def clean_text (text,min_len=1):
    if min_len<=0:
        raise ValueError('min_len должен быть не меньше 1')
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


def longest_words(counts):
    if len(counts) <= 0:
        raise ValueError('список слов пустой')
    return max(counts, key=lambda x: len(x))
try:
    print(longest_words([]))
except ValueError as e:
    print(e)
