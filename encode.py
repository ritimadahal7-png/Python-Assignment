
with open("nepali.txt", "w", encoding="utf-8") as file:

    file.write("नमस्ते Nepal\n")

with open("nepali.txt", "r", encoding="utf-8") as file:

    print(file.read())

with open("nepali.txt", "r", encoding="latin-1") as file:
    print(file.read())
try:
    with open("nepali.txt", "r", encoding="cp1252") as file:

       
        print(file.read())

except UnicodeDecodeError as e:
    print("UnicodeDecodeError:", e.reason)