x = "global"

def outer():
    x = "enclosing"

    def inner():
        return x

    return inner()

x = outer()
print(x)     