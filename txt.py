# file= open ("notes.txt","w")
# file.write("python is fun\n")
# # file.close()

# file = open("notes.txt", "w")

# file.write("I am learning files\n")

# lines = ["lines A\n", "line B\n"]

# file.writelines(lines)

# file.close()

# Read the complete notes.txt file
file = open("notes.txt", "r")
print(file.read())
file.close()

# Read only the first line of nots.txt
file = open("notes.txt", "r")
print(file.readline())
file.close()


with open("notes.txt", "r") as file:
    content = file.read()
    print(content)
