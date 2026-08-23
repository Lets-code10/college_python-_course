a = {1,2,3,4}
b = {5,6,7,8}

zip(a,b)
for i in zip(a,b):
    print(i)

list(zip(a,b))

# to unzip this 

z= zip(a,b)

c,d = zip(*z)
print(c,d)

list(c) == a
list(d) == b
