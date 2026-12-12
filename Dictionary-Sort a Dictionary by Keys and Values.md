# Dictionary - Sort a Dictionary by Keys and Values

## 🎯 Aim
To sort a dictionary alphabetically by its keys and in ascending order by its values.

## 🧠 Algorithm
1. Define a dictionary with key-value pairs.
2. Use sorted(dictionary.items()) to sort by keys.
3. Use sorted(dictionary.items(), key=lambda item: item[1]) to sort by values.
4. Convert both sorted results back into dictionaries and display them.

## 🧪 Program

~~~python
dictionary = {"banana": 3, "apple": 5, "cherry": 1, "dates": 4}

sorted_by_keys = dict(sorted(dictionary.items()))
sorted_by_values = dict(sorted(dictionary.items(), key=lambda item: item[1]))

print("Original dictionary:", dictionary)
print("Sorted by keys:", sorted_by_keys)
print("Sorted by values:", sorted_by_values)
~~~

![Python program screenshot](images/sort_dictionary_program.png)

## Sample Output

~~~text
Original dictionary: {'banana': 3, 'apple': 5, 'cherry': 1, 'dates': 4}
Sorted by keys: {'apple': 5, 'banana': 3, 'cherry': 1, 'dates': 4}
Sorted by values: {'cherry': 1, 'banana': 3, 'dates': 4, 'apple': 5}
~~~

![Program output screenshot](images/sort_dictionary_output.png)

## Result
The program successfully sorts the dictionary alphabetically by keys and in ascending order by values.
