with open("report.txt", "w", encoding="utf-8") as f:
    f.write("мама: 2\n")
    f.write("сашку: 3\n")
with open("report.txt",  encoding="utf-8") as d:
    result=d.read()
print(result)

counts = {"мама": 2, "сашку": 3}
print(counts['папу'])
