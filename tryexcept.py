def safe_int(text):
    try:
        return int(text)
    except ValueError:
        return None
    finally:
        print("checked",repr(text))
print(safe_int("42"))
print(safe_int("abc"))