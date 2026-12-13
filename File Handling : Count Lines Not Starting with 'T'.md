# File Handling in Python: Count Lines Not Starting with 'T'

## 🎯 Aim
To count the number of lines in story.txt that do not start with the uppercase letter T.

## 🧠 Algorithm
1. Open story.txt in read mode.
2. Initialize a counter to zero.
3. Read each line and check whether it does not start with T.
4. Increase the counter for each matching line.
5. Print the final count.

## 🧾 Program

with open("story.txt", "r") as f: count = 0 for line in f: if not line.startswith("T"): count += 1

print(count)
## Output
<img width="1322" height="650" alt="20" src="https://github.com/user-attachments/assets/1dc53045-d293-4758-b4ef-e6b8b3413c1b" />

## Result
The program successfully counts the lines in the file that do not start with the letter T.
