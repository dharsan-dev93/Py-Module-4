## Dictionary Operations in Python: Merging Two Dictionaries

## 🎯 Aim
To merge two dictionaries using the dictionary unpacking operator **.

## 🧠 Algorithm
1. Define two dictionaries, dict1 and dict2.
2. Define a function merge() to combine both dictionaries.
3. Use {**dict1, **dict2} to merge the key-value pairs.
4. Print the merged dictionary. If a key is repeated, the value from the second dictionary is used.

## 🧾 Program

~~~python
def merge(dict1, dict2):
    merged_dict = {**dict1, **dict2}
    return merged_dict

dict1 = {"a": 10, "b": 20, "c": 30}
dict2 = {"c": 40, "d": 50}

result = merge(dict1, dict2)
print("Merged dictionary:", result)
~~~

![Python program screenshot](images/merge_dictionaries_program.png)

## Output

~~~text
Merged dictionary: {'a': 10, 'b': 20, 'c': 40, 'd': 50}
~~~

![Program output screenshot](images/merge_dictionaries_output.png)

## Result
The program successfully merges two dictionaries. The second dictionary overwrites the value of a duplicate key.
