# Dictionary - Sort a Dictionary by Keys and Values

## 🎯 Aim
To sort a dictionary alphabetically by its keys and in ascending order by its values.

## 🧠 Algorithm
1. Define a dictionary with key-value pairs.
2. Use sorted(dictionary.items()) to sort by keys.
3. Use sorted(dictionary.items(), key=lambda item: item[1]) to sort by values.
4. Convert both sorted results back into dictionaries and display them.

## 🧪 Program

d = {"c": 3, "a": 1, "b": 2}

sorted_by_keys = dict(sorted(d.items())) sorted_by_values = dict(sorted(d.items(), key=lambda item: item[1]))

print(d) print(sorted_by_keys) print(sorted_by_values)
## Sample Output
<img width="783" height="287" alt="18" src="https://github.com/user-attachments/assets/3753d4cd-7101-43b4-baa2-fc7c58c953e8" />

## Result
The program successfully sorts the dictionary alphabetically by keys and in ascending order by values.
