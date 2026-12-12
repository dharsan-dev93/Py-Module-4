list1 = [10, 20, 30, 40, 50]

try:
    print("Element:", list1[5])
except IndexError:
    print("You're out of list range")
