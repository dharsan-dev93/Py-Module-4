# Exception Handling in Python: Avoiding Index Errors

## 🎯 Aim
To handle an IndexError when trying to access an element outside the available range of a list.

## 🧠 Algorithm
1. Define a list named list1.
2. Use a try block to access an index outside the list range.
3. Catch the IndexError using an except block.
4. Display a custom message.

## 🧾 Program

~~~python
list1 = [10, 20, 30, 40, 50]

try:
    print("Element:", list1[5])
except IndexError:
    print("You're out of list range")
~~~

![Python program screenshot](images/handle_index_error_program.png)

## Output

~~~text
You're out of list range
~~~

![Program output screenshot](images/handle_index_error_output.png)

## Result
The program successfully handles the IndexError and displays a custom message instead of stopping with an error.
