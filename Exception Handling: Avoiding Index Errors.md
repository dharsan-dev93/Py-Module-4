# Exception Handling in Python: Avoiding Index Errors

## 🎯 Aim
To handle an IndexError when trying to access an element outside the available range of a list.

## 🧠 Algorithm
1. Define a list named list1.
2. Use a try block to access an index outside the list range.
3. Catch the IndexError using an except block.
4. Display a custom message.

## 🧾 Program
list1 = [10, 20, 30]

try: print(list1[5]) except IndexError: print("You're out of list range")
## Output
<img width="538" height="187" alt="19" src="https://github.com/user-attachments/assets/59789328-01a9-4b79-aab6-e808ef4c0fbe" />

## Result
The program successfully handles the IndexError and displays a custom message instead of stopping with an error.
