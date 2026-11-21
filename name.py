def get_name():
    name = input("Enter your name: ")
    return name

def print_name(name):
    print("hello:", name)

name = get_name()
print_name(name)