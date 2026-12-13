## Dictionary Operations in Python: Merging Two Dictionaries

## 🎯 Aim
To merge two dictionaries using the dictionary unpacking operator **.

## 🧠 Algorithm
1. Define two dictionaries, dict1 and dict2.
2. Define a function merge() to combine both dictionaries.
3. Use {**dict1, **dict2} to merge the key-value pairs.
4. Print the merged dictionary. If a key is repeated, the value from the second dictionary is used.

## 🧾 Program

dict1 = {"a": 1, "b": 2} dict2 = {"b": 3, "c": 4}

def merge(): return {**dict1, **dict2}

print(merge())
## Output

## Result
The program successfully merges two dictionaries. The second dictionary overwrites the value of a duplicate key.
