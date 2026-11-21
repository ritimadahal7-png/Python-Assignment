squares = [n ** 2 for n in range(6)]
evens = [n for n in squares if n % 2 == 0]

lookup = {n: n ** 2 for n in range(4)}
unique = {len(w) for w in ["a", "bb", "cc"]}

print(squares, evens)
print(lookup, unique)