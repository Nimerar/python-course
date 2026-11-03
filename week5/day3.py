try:
    with open("message.txt", encoding="utf-8") as f:
        content = f.read()
except FileNotFoundError:
    print("Файл nofile.txt не найден")
print("Программа дошла до конца")
