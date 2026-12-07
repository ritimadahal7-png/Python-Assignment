# Open notes.txt in read mode
with open("notes.txt", "r") as file:

    # Read the first 6 characters
    print(file.read(6 ))

    # Show the current file position
    print(file.tell())

    # Move the file position back to the beginning
    file.seek(0)

    # Read the first line and remove extra whitespace
    print(file.readline().strip())