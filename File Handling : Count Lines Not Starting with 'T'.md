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

~~~python
count = 0

with open("story.txt", "r", encoding="utf-8") as file:
    for line in file:
        if not line.startswith("T"):
            count += 1

print("Lines not starting with 'T':", count)
~~~

![Python program screenshot](images/count_lines_not_starting_t_program.png)

## Output

~~~text
Lines not starting with 'T': 2
~~~

![Program output screenshot](images/count_lines_not_starting_t_output.png)

## Sample Input File

The program reads the five sample lines from [story.txt](story.txt). Two lines do not begin with the uppercase letter T.

## Result
The program successfully counts the lines in the file that do not start with the letter T.
