square = lambda n:n*n
nums=[1,2,3,4]
print(list(map(square,nums)))
print(list(filter(lambda n:n% 2, nums)))
words =["pear","fig","banana"]
print(sorted(words,key=len))