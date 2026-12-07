def mean(values):
    """Return the average of a list."""
    return sum(values) / len(values)

result = mean([70, 80, 90])

print(result)
print(mean.__doc__)
