# Assignment 9

file = open("sample.txt", "w")

file.write("Hello, Welcome to Python Programming.")
file.write("\nThis is Assignment 9.")

file.close()

file = open("sample.txt", "r")

content = file.read()

print("File Contents:")

print(content)

file.close()
