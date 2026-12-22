# Write a program to detect double space in a string.

string = input("Enter a string: ")

checking = string.find("  ")

if(checking != -1):
    print("Double space found!")

else:
    print("Double space not found!")
