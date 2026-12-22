# . Write a program to fill in a letter template given below with name and date.
# letter = '''
# Dear <|Name|>,
# You are selected!
# <|Date|>
# '''


name = input("Enter your name: ")
date = input ("Enter the date who want to show on purpose: ")

letter = f'''
Dear <|{name}|>,
You are selected!
<|{date}|>
'''
print(letter)