x = 0

while True:
    x+= 1

    if not (x % 15 or x % 25):
        break

print(x, " is divisiable by both 15 and 25")