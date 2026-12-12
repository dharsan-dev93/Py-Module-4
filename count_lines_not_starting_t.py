count = 0

with open("story.txt", "r", encoding="utf-8") as file:
    for line in file:
        if not line.startswith("T"):
            count += 1

print("Lines not starting with 'T':", count)
