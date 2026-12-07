import os
if os.path.exists("notes.txt"):
    print("Size:",os.path.getsize("notes.txt"),"bytes")
else:
    print("notes.txt not found")