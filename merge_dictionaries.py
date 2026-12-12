def merge(dict1, dict2):
    merged_dict = {**dict1, **dict2}
    return merged_dict

dict1 = {"a": 10, "b": 20, "c": 30}
dict2 = {"c": 40, "d": 50}

result = merge(dict1, dict2)
print("Merged dictionary:", result)
