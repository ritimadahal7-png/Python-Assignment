# Create a list of English and Nepali characters
ch = ["A", "क", "न"]

# Loop through each character in the list
for char in ch:

    # Convert the character into UTF-8 bytes
    data = char.encode("utf-8")

    # Print character, encoded bytes, and byte length
    print(char, "->", data, "->", len(data))