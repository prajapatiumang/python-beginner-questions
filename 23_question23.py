from functools import reduce
l = [1, 12312, 2345, 45, 645, 233, 674]

def biggest(a, b):
    if(a > b):
        return a
    return b

print(reduce(biggest, l))
