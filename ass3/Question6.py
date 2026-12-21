import sys
x = input("Enter a Value:")
print("Data type:" ,type(x))
print("Memory Address:", id(x))
print("Size in bytes:",sys.getsizeof(x))